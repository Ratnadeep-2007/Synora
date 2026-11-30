"use client";

import { useEffect, useRef, useState } from "react";
import { ArrowDown, ArrowUpRight, Pause, Play } from "lucide-react";

/** Local media, with a poster for reduced motion, data saving and playback failures. */
export function CinematicMedia({ scroll = false }: { scroll?: boolean }) {
  const container = useRef<HTMLDivElement>(null);
  const video = useRef<HTMLVideoElement>(null);
  const [paused, setPaused] = useState(false);

  useEffect(() => {
    const el = video.current;
    const host = container.current;
    if (!el || !host) return;
    const preference = matchMedia("(prefers-reduced-motion: reduce)");
    const connection = (navigator as Navigator & { connection?: { saveData?: boolean } }).connection;
    let frame = 0;
    let visible = false;
    const update = () => {
      frame = 0;
      if (paused || preference.matches || connection?.saveData || document.hidden || !visible) {
        el.pause();
        return;
      }
      if (scroll) {
        el.pause();
        const rect = host.getBoundingClientRect();
        const progress = Math.max(0, Math.min(1, (innerHeight - rect.top) / (innerHeight + rect.height)));
        host.style.setProperty("--story-progress", String(progress));
        const target = progress * Math.max(0, el.duration - 0.05);
        if (Number.isFinite(target) && !el.seeking && Math.abs(el.currentTime - target) > 0.035) el.currentTime = target;
      } else {
        void el.play().catch(() => { /* The poster remains when autoplay is unavailable. */ });
      }
    };
    const schedule = () => { if (!frame) frame = requestAnimationFrame(update); };
    const observer = new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; schedule(); });
    observer.observe(host);
    if (!preference.matches && !connection?.saveData && !el.getAttribute("src")) { el.src = "/media/synora-flow.mp4"; el.load(); }
    const preferencesChanged = () => {
      if (!preference.matches && !connection?.saveData && !el.getAttribute("src")) { el.src = "/media/synora-flow.mp4"; el.load(); }
      schedule();
    };
    el.addEventListener("loadedmetadata", schedule);
    el.addEventListener("seeked", schedule);
    if (scroll) window.addEventListener("scroll", schedule, { passive: true });
    window.addEventListener("resize", schedule);
    document.addEventListener("visibilitychange", schedule);
    preference.addEventListener("change", preferencesChanged);
    return () => {
      cancelAnimationFrame(frame);
      observer.disconnect();
      el.pause();
      el.removeEventListener("loadedmetadata", schedule);
      el.removeEventListener("seeked", schedule);
      window.removeEventListener("scroll", schedule);
      window.removeEventListener("resize", schedule);
      document.removeEventListener("visibilitychange", schedule);
      preference.removeEventListener("change", preferencesChanged);
    };
  }, [paused, scroll]);

  return (
    <div ref={container} className={scroll ? "cinematic-media cinematic-media--scroll" : "cinematic-media"}>
      <video ref={video} poster="/media/synora-flow.jpg" muted playsInline loop={!scroll} preload="none" aria-hidden="true" />
      <div className="cinematic-shade" />
      <button type="button" className="motion-control" onClick={() => setPaused(value => !value)} aria-label={paused ? "Enable background motion" : "Pause background motion"} aria-pressed={paused}>
        {paused ? <Play size={13} /> : <Pause size={13} />}
        <span>{paused ? "Motion paused" : scroll ? "Scroll motion" : "Ambient motion"}</span>
      </button>
    </div>
  );
}

export function MemoryStory({ onOpenAtlas }: { onOpenAtlas: () => void }) {
  return (
    <section className="memory-story" aria-label="From conversation to clarity">
      <CinematicMedia scroll />
      <div className="memory-story-content">
        <span className="cinematic-eyebrow"><span /> CONNECTED BY CONTEXT</span>
        <h2>Every conversation.<br /><em>A clearer picture.</em></h2>
        <p>Follow the thread from what was said to what matters. Your evidence, decisions and architecture, connected in one living Atlas.</p>
        <button type="button" onClick={onOpenAtlas}>Explore your Atlas <ArrowUpRight size={16} /></button>
        <div className="story-chapters"><span>01 / Capture</span><span>02 / Understand</span><span>03 / Connect</span></div>
      </div>
      <div className="story-scroll-hint"><ArrowDown size={14} /> Scroll to unfold</div>
    </section>
  );
}
