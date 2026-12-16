(()=>{
  const root = document.documentElement, curtain = document.querySelector(".curtain");
  if (!root.classList.contains("intro")) return curtain.remove();
  const over = curtain.querySelector(".over"), under = curtain.querySelector(".under"), sheet = curtain.querySelector(".sheet");
  const drawn = [...curtain.querySelectorAll(".fill,.line")];
  let moves, rate = 1;

  const done = () => { root.classList.remove("intro", "lift"); curtain.remove(); removeEventListener("keydown", skip); };
  const ease = t => { t = Math.min(1, Math.max(0, t)); t = 1 - (1 - t) ** 1.45; return t * t * (3 - 2 * t); };

  // First the logo crosses the dark sheet to its place in the header, then the sheet lifts off the page.
  // Only transforms move, so the graphics chip does all of it. The cream logo lives inside the sheet and is pushed down
  // by exactly as much as the sheet goes up; the ink copy below makes the same trip, so the colour changes at the sheet's edge.
  const lift = () => {
    if (moves || !curtain.isConnected) return;
    const home = document.querySelector(".top .logo");
    if (!curtain.animate || !home || scrollY > 4) return done();
    curtain.querySelectorAll(".line").forEach(n => n.remove());
    const a = over.getBoundingClientRect(), b = home.getBoundingClientRect(), H = sheet.offsetHeight;
    const dx = b.left - a.left, dy = b.top - a.top, ds = b.width / a.width - 1;
    under.style.color = getComputedStyle(home).color;
    const total = 1300, fly = 1000, wait = 420, steps = 52, o = [], u = [], s = [];
    for (let i = 0; i <= steps; i++) {
      const t = i / steps * total, l = ease(t / fly), up = ease((t - wait) / (total - wait)) * H;
      const to = y => ({ transform: `translate3d(${dx * l}px,${dy * l + y}px,0) scale(${1 + ds * l})` });
      o.push(to(up)); u.push(to(0)); s.push({ transform: `translate3d(0,${-up}px,0)` });
    }
    moves = [[over, o], [under, u], [sheet, s]].map(([n, k]) => n.animate(k, { duration: total, fill: "forwards" }));
    moves.forEach(m => m.playbackRate = rate);
    setTimeout(() => curtain.isConnected && root.classList.add("lift"), wait / rate);
    Promise.all(moves.map(m => m.finished)).then(done, done);
  };
  // Screens under the sheet are unpacked before it moves, so nothing stutters mid-flight. Slow connections do not hold it up.
  const ready = Promise.race([
    new Promise(r => addEventListener("DOMContentLoaded", r)).then(() => Promise.all([...document.querySelectorAll(".strip img")].map(i => i.decode().catch(() => {})))),
    new Promise(r => setTimeout(r, 1800))]);

  // Any key, tap or scroll hurries it along instead of being ignored.
  const skip = ev => {
    if (ev && ev.type === "keydown" && /^( |Page|Arrow|Home|End)/.test(ev.key)) ev.preventDefault();
    rate = 2.2;
    if (moves) moves.forEach(m => m.playbackRate = rate);
    else drawn.forEach(p => p.getAnimations().forEach(m => m.finish())), lift();
  };
  addEventListener("keydown", skip);
  curtain.addEventListener("pointerdown", skip);
  for (const n of ["wheel", "touchmove"]) curtain.addEventListener(n, ev => { ev.preventDefault(); skip(); }, { passive: false });

  Promise.all([ready, ...drawn.flatMap(n => n.getAnimations().map(m => m.finished))]).then(() => setTimeout(lift, 120), lift);
  setTimeout(lift, 3500);
})()
