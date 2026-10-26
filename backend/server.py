from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

import os
import logging
import secrets
from datetime import datetime, timezone, timedelta
from typing import Optional, Annotated, Literal

import bcrypt
import jwt
from bson import ObjectId
from fastapi import FastAPI, APIRouter, HTTPException, Request, Response, Depends
from motor.motor_asyncio import AsyncIOMotorClient
from pydantic import BaseModel, Field, BeforeValidator, ConfigDict, EmailStr
from starlette.middleware.cors import CORSMiddleware

client = AsyncIOMotorClient(os.environ['MONGO_URL'])
db = client[os.environ['DB_NAME']]
app = FastAPI()
api = APIRouter(prefix="/api")
JWT_ALGORITHM = "HS256"

PyObjectId = Annotated[str, BeforeValidator(lambda v: str(v) if isinstance(v, ObjectId) else v)]


class BaseDocument(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: Optional[PyObjectId] = Field(default=None, alias="_id")

    def to_mongo(self):
        d = self.model_dump(by_alias=True, exclude={"id"})
        return d

    @classmethod
    def from_mongo(cls, doc):
        return cls.model_validate(doc)


PACKAGES = {
    "strike-lane": {"name": "Strike Lane", "desc": "1 hour boutique bowling lane (up to 6 players)", "price": 1499.0, "unit": "per lane"},
    "zoop-pass": {"name": "Zoop Pass", "desc": "Unlimited arcade + 2 VR rides + 1 bowling game", "price": 999.0, "unit": "per person"},
    "vr-blast": {"name": "VR Blast", "desc": "3 VR experiences + 300 bonus game credits", "price": 799.0, "unit": "per person"},
    "party-mega": {"name": "Party Mega", "desc": "Birthday bash: bowling, arcade card, food platter & cake table", "price": 1799.0, "unit": "per person"},
}
RECHARGE = {500: 0, 1000: 100, 2000: 300, 5000: 1000}
SLOTS = ["11:00", "13:00", "15:00", "17:00", "19:00", "21:00", "23:00"]


class Enquiry(BaseDocument):
    kind: Literal["birthday", "corporate", "franchise", "general"]
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=7, max_length=20)
    email: Optional[EmailStr] = None
    city: Optional[str] = Field(default=None, max_length=60)
    guests: Optional[int] = Field(default=None, ge=1, le=2000)
    event_date: Optional[str] = None
    message: Optional[str] = Field(default=None, max_length=1500)
    status: str = "new"
    created_at: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


class BookingIn(BaseModel):
    kind: Literal["package", "recharge"]
    package_id: Optional[str] = None
    recharge_amount: Optional[int] = None
    card_number: Optional[str] = Field(default=None, max_length=20)
    location: str = Field(min_length=2, max_length=60)
    date: Optional[str] = None
    slot: Optional[str] = None
    guests: int = Field(default=1, ge=1, le=60)
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=7, max_length=20)
    email: EmailStr


class Booking(BaseDocument):
    code: str
    kind: str
    title: str
    location: str
    date: Optional[str] = None
    slot: Optional[str] = None
    guests: int
    name: str
    phone: str
    email: str
    card_number: Optional[str] = None
    bonus: float = 0.0
    total: float
    payment_status: str = "pending"
    payment_mode: str = "pay_at_venue"
    status: str = "confirmed"
    created_at: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


class LoginIn(BaseModel):
    email: EmailStr
    password: str


class StatusIn(BaseModel):
    status: str = Field(min_length=2, max_length=30)


def hash_password(p): return bcrypt.hashpw(p.encode(), bcrypt.gensalt()).decode()
def verify_password(p, h): return bcrypt.checkpw(p.encode(), h.encode())


def make_token(uid, email, kind, delta):
    return jwt.encode({"sub": uid, "email": email, "type": kind, "exp": datetime.now(timezone.utc) + delta},
                      os.environ["JWT_SECRET"], algorithm=JWT_ALGORITHM)


def set_auth_cookies(response: Response, uid, email):
    response.set_cookie("access_token", make_token(uid, email, "access", timedelta(hours=8)), httponly=True, secure=True, samesite="none", max_age=28800, path="/")
    response.set_cookie("refresh_token", make_token(uid, email, "refresh", timedelta(days=7)), httponly=True, secure=True, samesite="none", max_age=604800, path="/")


async def current_admin(request: Request):
    token = request.cookies.get("access_token")
    auth = request.headers.get("Authorization", "")
    if not token and auth.startswith("Bearer "):
        token = auth[7:]
    if not token:
        raise HTTPException(401, "Not authenticated")
    try:
        payload = jwt.decode(token, os.environ["JWT_SECRET"], algorithms=[JWT_ALGORITHM])
    except jwt.ExpiredSignatureError:
        raise HTTPException(401, "Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(401, "Invalid token")
    if payload.get("type") != "access":
        raise HTTPException(401, "Invalid token type")
    user = await db.users.find_one({"_id": ObjectId(payload["sub"])})
    if not user or user.get("role") != "admin":
        raise HTTPException(403, "Forbidden")
    return {"id": str(user["_id"]), "email": user["email"], "name": user.get("name"), "role": user["role"]}


@api.get("/")
async def root():
    return {"message": "ZoopUp API"}


@api.get("/packages")
async def get_packages():
    return {"packages": [{"id": k, **v} for k, v in PACKAGES.items()],
            "recharge": [{"amount": a, "bonus": b} for a, b in RECHARGE.items()], "slots": SLOTS}


@api.post("/enquiries")
async def create_enquiry(e: Enquiry):
    e.id = None
    res = await db.enquiries.insert_one(e.to_mongo())
    return {"ok": True, "id": str(res.inserted_id)}


@api.post("/bookings")
async def create_booking(b: BookingIn):
    if b.kind == "package":
        pkg = PACKAGES.get(b.package_id or "")
        if not pkg:
            raise HTTPException(400, "Invalid package")
        if not b.date or b.slot not in SLOTS:
            raise HTTPException(400, "Date and slot are required")
        title, bonus = pkg["name"], 0.0
        total = pkg["price"] if pkg["unit"] == "per lane" else pkg["price"] * b.guests
    else:
        if b.recharge_amount not in RECHARGE:
            raise HTTPException(400, "Invalid recharge amount")
        title, bonus, total = "Game Card Recharge", float(RECHARGE[b.recharge_amount]), float(b.recharge_amount)
    booking = Booking(code="ZU-" + secrets.token_hex(3).upper(), kind=b.kind, title=title, location=b.location,
                      date=b.date, slot=b.slot, guests=b.guests, name=b.name, phone=b.phone, email=b.email,
                      card_number=b.card_number, bonus=bonus, total=float(total))
    await db.bookings.insert_one(booking.to_mongo())
    return booking.model_dump(exclude={"id", "phone", "email"})


@api.get("/bookings/{code}")
async def get_booking(code: str):
    doc = await db.bookings.find_one({"code": code})
    if not doc:
        raise HTTPException(404, "Booking not found")
    return Booking.from_mongo(doc).model_dump(exclude={"id", "phone", "email"})


@api.post("/auth/login")
async def login(body: LoginIn, request: Request, response: Response):
    email = body.email.lower()
    ident = f"{request.client.host if request.client else 'x'}:{email}"
    att = await db.login_attempts.find_one({"identifier": ident})
    if att and att.get("count", 0) >= 5 and att.get("locked_until", "") > datetime.now(timezone.utc).isoformat():
        raise HTTPException(429, "Too many attempts. Try again in 15 minutes.")
    user = await db.users.find_one({"email": email})
    if not user or not verify_password(body.password, user["password_hash"]):
        cnt = (att.get("count", 0) if att else 0) + 1
        await db.login_attempts.update_one({"identifier": ident}, {"$set": {"count": cnt, "locked_until": (datetime.now(timezone.utc) + timedelta(minutes=15)).isoformat()}}, upsert=True)
        raise HTTPException(401, "Invalid email or password")
    await db.login_attempts.delete_one({"identifier": ident})
    set_auth_cookies(response, str(user["_id"]), email)
    return {"id": str(user["_id"]), "email": email, "name": user.get("name"), "role": user["role"]}


@api.post("/auth/logout")
async def logout(response: Response):
    response.delete_cookie("access_token", path="/", secure=True, samesite="none")
    response.delete_cookie("refresh_token", path="/", secure=True, samesite="none")
    return {"ok": True}


@api.get("/auth/me")
async def me(admin=Depends(current_admin)):
    return admin


@api.post("/auth/refresh")
async def refresh(request: Request, response: Response):
    token = request.cookies.get("refresh_token")
    if not token:
        raise HTTPException(401, "No refresh token")
    try:
        payload = jwt.decode(token, os.environ["JWT_SECRET"], algorithms=[JWT_ALGORITHM])
    except jwt.InvalidTokenError:
        raise HTTPException(401, "Invalid refresh token")
    if payload.get("type") != "refresh":
        raise HTTPException(401, "Invalid token type")
    user = await db.users.find_one({"_id": ObjectId(payload["sub"])})
    if not user:
        raise HTTPException(401, "User not found")
    set_auth_cookies(response, str(user["_id"]), user["email"])
    return {"ok": True}


@api.get("/admin/enquiries")
async def admin_enquiries(admin=Depends(current_admin)):
    docs = await db.enquiries.find().sort("created_at", -1).to_list(500)
    return [Enquiry.from_mongo(d).model_dump() for d in docs]


@api.get("/admin/bookings")
async def admin_bookings(admin=Depends(current_admin)):
    docs = await db.bookings.find().sort("created_at", -1).to_list(500)
    return [Booking.from_mongo(d).model_dump() for d in docs]


@api.patch("/admin/{collection}/{item_id}")
async def admin_update(collection: Literal["enquiries", "bookings"], item_id: str, body: StatusIn, admin=Depends(current_admin)):
    field = "payment_status" if collection == "bookings" else "status"
    res = await db[collection].update_one({"_id": ObjectId(item_id)}, {"$set": {field: body.status}})
    if not res.matched_count:
        raise HTTPException(404, "Not found")
    return {"ok": True}


app.include_router(api)
app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=[os.environ["FRONTEND_URL"], "http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)
logging.basicConfig(level=logging.INFO)


@app.on_event("startup")
async def startup():
    await db.users.create_index("email", unique=True)
    await db.login_attempts.create_index("identifier")
    await db.bookings.create_index("code", unique=True)
    email, pw = os.environ["ADMIN_EMAIL"].lower(), os.environ["ADMIN_PASSWORD"]
    existing = await db.users.find_one({"email": email})
    if not existing:
        await db.users.insert_one({"email": email, "password_hash": hash_password(pw), "name": "ZoopUp Admin", "role": "admin", "created_at": datetime.now(timezone.utc).isoformat()})
    elif not verify_password(pw, existing["password_hash"]):
        await db.users.update_one({"email": email}, {"$set": {"password_hash": hash_password(pw)}})


@app.on_event("shutdown")
async def shutdown():
    client.close()
