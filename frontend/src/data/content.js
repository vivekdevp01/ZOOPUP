export const NAV = [
  { id: "zones", label: "Zones" },
  { id: "parties", label: "Parties" },
  { id: "book", label: "Packages" },
  { to: "/menu", label: "Menu" },
  { to: "/gallery", label: "Gallery" },
  { id: "locations", label: "Locations" },
];

const Z = "/img/zones";
export const ZONES = [
  { key: "bowling", tag: "01 / Bowling", title: "Bowling Alley", img: `${Z}/bowling.jpg`, span: "md:col-span-7 md:row-span-2", copy: "Glow-lit ten-pin lanes, auto scoring and a soundtrack that hits as hard as your strike." },
  { key: "arcade", tag: "02 / Arcade", title: "Arcade Games", img: `${Z}/arcade.jpg`, span: "md:col-span-5", copy: "Racers, shooters, rhythm and retro classics on one swipe card." },
  { key: "vr", tag: "03 / VR", title: "VR Games", img: `${Z}/vr.jpg`, span: "md:col-span-5", copy: "Step into other worlds — every move tracked, every jump real." },
  { key: "bumper", tag: "04 / Ride", title: "Bumper Cars", img: `${Z}/bumper.jpg`, span: "md:col-span-4", copy: "Buckle up, floor it and bump your best friend off course." },
  { key: "lasertag", tag: "05 / Battle", title: "Laser Tag", img: `${Z}/lasertag.jpg`, span: "md:col-span-4", copy: "Team up, gear up and light up the arena." },
  { key: "horror", tag: "06 / Fear", title: "Horror House", img: `${Z}/horror.jpg`, span: "md:col-span-4", copy: "Dark corridors, sudden screams. Enter if you dare." },
  { key: "softplay", tag: "07 / Kids", title: "Soft Play Area", img: `${Z}/softplay.jpg`, span: "md:col-span-5", copy: "Ball pits, slides and padded climbs for little explorers." },
  { key: "trampoline", tag: "08 / Jump", title: "Trampoline Park", img: `${Z}/trampoline.jpg`, span: "md:col-span-7 md:row-span-2", copy: "Bounce, flip and fly — wall-to-wall trampolines for every age." },
  { key: "gokart", tag: "09 / Race", title: "Go-Karting", img: `${Z}/gokart.jpg`, span: "md:col-span-5", copy: "Helmets on. Lights out. Chase the fastest lap." },
  { key: "mirror", tag: "10 / Maze", title: "Mirror Maze", img: `${Z}/mirror.jpg`, span: "md:col-span-4", copy: "Infinite reflections, one way out. Can you find it?" },
  { key: "cricket", tag: "11 / Sim", title: "Cricket Simulator", img: `${Z}/cricket.jpg`, span: "md:col-span-4", copy: "Face real bowling on a stadium-size screen and smash it for six." },
  { key: "football", tag: "12 / Sim", title: "Football Simulator", img: `${Z}/football.jpg`, span: "md:col-span-4", copy: "Take the penalty, beat the keeper, hear the crowd roar." },
  { key: "golf", tag: "13 / Sim", title: "Golf Simulator", img: `${Z}/golf.jpg`, span: "md:col-span-4", copy: "Tee off on world-famous courses without leaving the city." },
  { key: "dining", tag: "14 / Eat", title: "Dining & Bar", img: `${Z}/dining.jpg`, span: "md:col-span-4", copy: "Pizzas, platters and mocktails to fuel the next round." },
  { key: "party", tag: "15 / Celebrate", title: "Party Area", img: `${Z}/party.jpg`, span: "md:col-span-4", copy: "Decorated party zones for birthdays and celebrations." },
];

export const MARQUEE = ["Bowling", "Arcade", "VR Games", "Bumper Cars", "Laser Tag", "Horror House", "Soft Play", "Trampoline", "Go-Karting", "Mirror Maze", "Cricket Sim", "Football Sim", "Golf Sim", "Dining", "Parties"];

export const EVENTS = [
  { kind: "birthday", title: "Birthday Bashes", img: `${Z}/party.jpg`, copy: "Lanes, game cards, cake table and a party host — for kids, teens and grown-ups who refuse to grow up." },
  { kind: "corporate", title: "Corporate Nights", img: `${Z}/golf.jpg`, copy: "Team offsites, tournaments and celebrations with private zones and curated food & drinks." },
  { kind: "general", title: "Squad Hangouts", img: `${Z}/lasertag.jpg`, copy: "College gangs, date nights, stag & hen — show up, book a lane, run the leaderboard." },
];

export const LOCATIONS = [
  { id: "loc-1", city: "Guangzhou, China", name: "ZoopUp China", address: "No.15-3, 3rd floor, Kengtou Village West Line, Nancun Town, Panyu District, Guangzhou City, Guangdong Province, China-511440", phone: "+86-13073214908", email: "ceo@zoopup.in", hours: "[Opening hours]" },
  { id: "loc-2", city: "Jalandhar, Punjab", name: "ZoopUp Jalandhar", address: "3rd floor, Above Zudio Showroom, Namdev Chowk, Jalandhar, Punjab-144001", phone: "9152-66-1100", email: "ceo@zoopup.in", hours: "[Opening hours]" },
  { id: "loc-3", city: "[City 3]", name: "ZoopUp [Centre Name 3]", address: "[Full address — to be added]", phone: "[Phone number]", hours: "[Opening hours]" },
];

export const DISHES = ["Loaded nachos & sliders", "Wood-fired pizzas", "Signature mocktails & cocktails", "Sharing platters for the squad"];
