# ZoopUp — PRD

## Original problem statement
"mujhe ek achhi website bana ke do jo www.gamepalacio.com se bhi better ho, hamare brand ka naam ZoopUp hai or hamare domain ka naam www.zoopup.in hai. hum log Game Palacio ke competitors hain aur hamari sabhi games ki catagory bhi same Game Palacio jaisi hai. aapke reference ke liye mai ZoopUp ka logo bhi attach kar raha hu, agar jarurat padi toh aap logo bhi enhance kar sakte ho."

User choices: brand showcase + zones info + booking/enquiry form + online ticket booking with payment. Other questions skipped (defaults: English, placeholder locations, logo cleaned).

## Architecture
- React (CRA/craco) + framer-motion + lenis; FastAPI + MongoDB.
- Routes: `/` landing, `/booking/success?code=`, `/admin` (JWT cookie auth, seeded admin).
- API: GET /api/packages, POST /api/bookings, GET /api/bookings/{code}, POST /api/enquiries, /api/auth/*, /api/admin/*.

## Personas
Families/kids birthdays, college groups, corporate HR planners, franchise prospects, ZoopUp staff (admin).

## Core requirements
Dark neon brand site, Game Palacio categories (Bowling, Arcade/Gaming, VR, Redemption, Gift Games, Exclusive Activities, Dining & Bar, Events), online booking, game card recharge, enquiries, admin.

## Implemented (2026-10-26)
- Kinetic hero (masked line reveal, 3D tilt, spotlight, parallax, rotating badge), slow marquee, 6-zone bento, events, packages + booking engine, recharge card, dining, locations, enquiry form, footer.
- Logo background removed (transparent PNG), SVG favicon.
- Bookings saved with code, pay-at-venue (no online payment yet — Stripe sandbox not available for India).
- Admin dashboard: bookings/enquiries, mark paid/contacted.

## Update (2026-10-26)
- Zones expanded to 15: Bowling, Arcade, VR, Bumper Cars, Laser Tag, Horror House, Soft Play, Trampoline Park, Go-Karting, Mirror Maze, Cricket/Football/Golf Simulators, Dining & Bar, Party Area.
- 15 AI-generated photos (customers playing) in /public/img/zones, used in hero, bento, events, dining.
- Added after Game Palacio comparison: 15 zone detail pages (/zones/:key), /menu (sample, prices placeholder), /gallery (filters + lightbox), floating Book/Recharge/Contact dock (WhatsApp when number set in data/zoneDetails.js), cross-page nav, footer zone links. Cricket image regenerated without brand logos.

## Backlog
- P0: Online payment via Razorpay (needs user keys); real locations, phone, email, socials; real package prices.
- P1: Email/WhatsApp confirmation, food & drinks menu pages per location, gallery.
- P2: Hindi language toggle, blog/SEO pages, offers banner.
