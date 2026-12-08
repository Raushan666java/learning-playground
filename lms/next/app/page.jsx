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
      <header>
        <a href="#home" className="brand">
          Journey <b>Learning Studio</b>
        </a>
        <nav>
          <a href="#home">Dashboard</a>
          <a href="#catalog">Library</a>
          <a href="#reviews">Reviews</a>
        </nav>
      </header>
      <main id="app" aria-live="polite">
        Loading library…
      </main>
    </>
  );
}
