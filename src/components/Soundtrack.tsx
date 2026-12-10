import { useEffect, useRef, useState } from 'react';

/** Looping background theme. Browsers block sound until the visitor interacts with the page, so the
 *  track starts on the first click or key press unless the visitor has turned it off (remembered). */
export function Soundtrack() {
  const ref = useRef<HTMLAudioElement>(null);
  const [on, setOn] = useState(() => localStorage.getItem('omerta-sound') !== 'off');
  const [playing, setPlaying] = useState(false);

  useEffect(() => {
    const a = ref.current; if (!a) return;
    a.volume = 0.35;
    if (!on) { a.pause(); return; }
    const start = () => { a.play().then(() => setPlaying(true)).catch(() => {}); };
    start(); // works where autoplay is allowed
    const kick = () => { if (a.paused) start(); };
    window.addEventListener('pointerdown', kick, { once: true });
    window.addEventListener('keydown', kick, { once: true });
    return () => { window.removeEventListener('pointerdown', kick); window.removeEventListener('keydown', kick); };
  }, [on]);

  const toggle = (e: React.MouseEvent) => {
    e.stopPropagation();
    const next = !(on && playing);
    localStorage.setItem('omerta-sound', next ? 'on' : 'off');
    setOn(next);
    const a = ref.current;
    if (a) { if (next) a.play().then(() => setPlaying(true)).catch(() => {}); else { a.pause(); setPlaying(false); } }
  };
  const active = on && playing;

  return (
    <>
      <audio ref={ref} src={`${import.meta.env.BASE_URL}audio/theme.mp3`} loop preload="none" onPause={() => setPlaying(false)} onPlay={() => setPlaying(true)} />
      <button className={`sound-btn ${active ? 'on' : ''}`} onPointerDown={(e) => e.stopPropagation()} onClick={toggle} aria-pressed={active} aria-label={active ? 'Turn music off' : 'Turn music on'} title={active ? 'Music on' : 'Music off'}>
        <svg width="16" height="16" viewBox="0 0 16 16" aria-hidden>
          <path d="M2 6h3l4-3v10l-4-3H2z" fill="currentColor" />
          {active ? <><path d="M11 5.5c1 .8 1 4.2 0 5" fill="none" stroke="currentColor" strokeWidth="1.2" /><path d="M12.8 3.8c2 1.8 2 6.6 0 8.4" fill="none" stroke="currentColor" strokeWidth="1.2" /></>
            : <path d="M11 6l4 4M15 6l-4 4" stroke="currentColor" strokeWidth="1.2" />}
        </svg>
        <span className="lbl">{active ? 'Music' : on ? 'Play music' : 'Music off'}</span>
      </button>
    </>
  );
}
