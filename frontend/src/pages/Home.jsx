import { useState } from "react";
import { SmoothScroll } from "@/components/site/SmoothScroll";
import { Header } from "@/components/site/Header";
import { Hero } from "@/components/site/Hero";
import { Marquee } from "@/components/site/Marquee";
import { Zones } from "@/components/site/Zones";
import { Events } from "@/components/site/Events";
import { Packages, usePackages } from "@/components/site/Packages";
import { Recharge } from "@/components/site/Recharge";
import { Dining } from "@/components/site/Dining";
import { Locations } from "@/components/site/Locations";
import { Enquiry } from "@/components/site/Enquiry";
import { Footer } from "@/components/site/Footer";

export default function Home() {
  const data = usePackages();
  const [kind, setKind] = useState("birthday");
  return (
    <main data-testid="home-page">
      <SmoothScroll />
      <Header />
      <Hero />
      <Marquee />
      <Zones />
      <Events onPick={setKind} />
      <Packages data={data} />
      <Recharge options={data.recharge} />
      <Dining />
      <Locations />
      <Enquiry kind={kind} setKind={setKind} />
      <Footer />
    </main>
  );
}
