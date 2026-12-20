"use client";
/* eslint-disable @next/next/no-html-link-for-pages -- Document navigation preserves the static CSP. */
import { useEffect, useRef, useState } from "react";
import { Menu, X, ArrowUpRight } from "lucide-react";
import Image from "next/image";

export function Header() {
  const [open, setOpen] = useState(false);
  const toggle = useRef<HTMLButtonElement>(null);
  const menu = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (!open) return;
    function close(event: KeyboardEvent) {
      if (event.key === "Escape") {
        setOpen(false);
        toggle.current?.focus();
      }
    }
    function outside(event: PointerEvent) {
      if (!menu.current?.contains(event.target as Node)) setOpen(false);
    }
    document.addEventListener("keydown", close);
    document.addEventListener("pointerdown", outside);
    return () => {
      document.removeEventListener("keydown", close);
      document.removeEventListener("pointerdown", outside);
    };
  }, [open]);

  return <>
    <a className="skip" href="#main">Skip to content</a>
    <header className="header wrap">
      <a href="/" className="brand" aria-label="FoodGuard home">
        <Image className="brand-symbol" src="/logo.svg" width={27} height={27} alt="" aria-hidden="true" />
        <span>foodguard.</span>
      </a>
      <div className="navigation-right">
        <nav className="desktop-navigation" aria-label="Main navigation">
          <a href="/">Explore food</a>
          <a href="/architecture/">Behind the AI</a>
        </nav>
        <div className="menu-container" ref={menu}>
          <button ref={toggle} className="menu-toggle" aria-expanded={open} aria-controls="navigation-menu" aria-label={open ? "Close menu" : "Open menu"} onClick={() => setOpen(!open)}>
            {open ? <X size={22} /> : <Menu size={22} />}
          </button>
          {open && <nav id="navigation-menu" className="navigation-menu" aria-label="More navigation">
            <a href="/" onClick={() => setOpen(false)}>Explore food</a>
            <a href="/architecture/" onClick={() => setOpen(false)}>Behind the AI</a>
            <a href="https://github.com/Priya-raja/foodguard-ai" target="_blank" rel="noreferrer" onClick={() => setOpen(false)}>GitHub repository <ArrowUpRight size={14} /></a>
          </nav>}
        </div>
      </div>
    </header>
  </>;
}

export function Footer() {
  return <footer className="footer wrap">
    <p>Illustrative food photography and synthetic product data. Not suitable for real-world food safety decisions.</p>
    <div className="footer-bottom">
      <span className="powered"><span className="ms-mark" aria-hidden="true"><i /><i /><i /><i /></span>Powered by Microsoft Foundry</span>
      <nav aria-label="Footer navigation">
        <a href="/architecture/">Behind the AI</a>
        <a href="https://github.com/Priya-raja/foodguard-ai" target="_blank" rel="noreferrer">GitHub repository <ArrowUpRight size={14} /></a>
      </nav>
    </div>
  </footer>;
}
