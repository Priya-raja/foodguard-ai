/* eslint-disable @next/next/no-html-link-for-pages -- Full-document navigation supports static CSP connect-src none. */
import { ShieldCheck, ArrowUpRight } from "lucide-react";
export function Header() {
  return (
    <>
      <a className="skip" href="#main">
        Skip to content
      </a>
      <div className="disclaimer">
        <strong>Synthetic data only</strong>
        <span>Not suitable for real-world food safety decisions.</span>
      </div>
      <header className="header wrap">
        <a href="/" className="brand" aria-label="FoodGuard home">
          <ShieldCheck size={29} />
          <span>
            FoodGuard<span className="brand-dot">.</span>
          </span>
        </a>
        <nav aria-label="Main navigation">
          <a href="/">Explore</a>
          <a href="/architecture/">Architecture</a>
          <a href="/evaluation/">Evaluation</a>
        </nav>
        <span className="mode">
          <i />
          Interactive demo
        </span>
      </header>
    </>
  );
}
export function Footer() {
  return (
    <footer className="wrap footer">
      <div className="brand">
        <ShieldCheck size={21} />
        FoodGuard.
      </div>
      <p>
        An engineering portfolio by Priya.
        <br />
        Six fictional products. Real engineering questions.
      </p>
      <a href="https://github.com/Priya-raja" target="_blank" rel="noreferrer">
        Meet the engineer <ArrowUpRight size={15} />
      </a>
      <span className="powered">
        <span className="ms-mark">
          <i />
          <i />
          <i />
          <i />
        </span>{" "}
        Powered by Microsoft Foundry <small>Private live architecture</small>
      </span>
    </footer>
  );
}
