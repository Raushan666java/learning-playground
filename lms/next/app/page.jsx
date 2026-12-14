"use client";
import { useEffect } from "react";
export default function Studio() {
  useEffect(() => {
    const script = document.createElement("script");
    script.type = "module";
    script.src = "/lms/studio.js";
    document.body.appendChild(script);
    return () => script.remove();
  }, []);
  return (
    <>
      <header className="site-header">
  <a href="#home" className="brand"><span className="brand-icon" aria-hidden="true">J</span>Journey <b>Studio</b></a>
  <nav aria-label="Main navigation">
    <a href="#home">Today</a><a href="#interviews">Interviews</a><a href="#catalog">Library</a><a href="#reviews">Reviews</a><a href="#paths">Paths</a>
  </nav>
  <a className="header-account" href="#account">Account</a>
</header>
      <main id="app" aria-live="polite">
        Loading library…
      </main>
    </>
  );
}
