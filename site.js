const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;

// Silent looping captures play only while they are on screen, and one film at a time.
const films = [...document.querySelectorAll("video")];
films.filter(v => v.hasAttribute("data-auto") && !calm).forEach(v =>
  new IntersectionObserver(([x]) => x.isIntersecting ? v.play().catch(() => {}) : v.pause(), { threshold: .35 }).observe(v));
films.forEach(v => v.addEventListener("play", () => films.forEach(o => o !== v && o.pause())));

// Each screen and diagram moves once, when it is first reached.
const seen = new IntersectionObserver(es => es.forEach(x => {
  if (x.isIntersecting) { x.target.classList.add("in"); seen.unobserve(x.target); }
}), { rootMargin: "0px 0px 12% 0px" });
document.querySelectorAll(".proj .pic, .feat figure, .how ol, .years ol").forEach(n => seen.observe(n));

// The colour panel that was pressed grows into the next page (browsers without this just open the page).
addEventListener("click", ev => {
  const a = ev.target.closest('a[href*="work/"]'), panel = a && a.closest(".brand");
  if (!panel) return;
  document.querySelectorAll(".brand").forEach(b => b.style.viewTransitionName = "none");
  panel.style.viewTransitionName = "project";
});

// Footer: the three shapes of the logo lock together when it is reached, then loosen a little around the pointer.
const giant = document.querySelector(".giant");
if (giant) {
  new IntersectionObserver(([x], o) => { if (x.isIntersecting) { giant.classList.add("in"); o.disconnect(); setTimeout(() => giant.classList.add("free"), 1000); } }, { threshold: .35 }).observe(giant);
  const depth = { "p-a": [-1, -.7], "p-z": [.8, .5], "p-f": [1.5, 2] }, shapes = [...giant.children];
  const pull = (x, y) => shapes.forEach(n => { const d = depth[n.classList[1]]; n.style.translate = x || y ? `${x * d[0]}px ${y * d[1]}px` : ""; });
  if (!calm && matchMedia("(hover: hover)").matches) {
    let next = 0;
    const foot = giant.parentElement;
    foot.addEventListener("pointermove", ev => {
      if (next || !giant.classList.contains("free")) return;
      next = requestAnimationFrame(() => { next = 0; const b = foot.getBoundingClientRect(); pull((ev.clientX - b.left) / b.width * 36 - 18, (ev.clientY - b.top) / b.height * 36 - 18); });
    });
    foot.addEventListener("pointerleave", () => { cancelAnimationFrame(next); next = 0; pull(0, 0); });
  }
}
const copy = document.querySelector(".copy");
if (copy && navigator.clipboard) {
  const label = copy.textContent; copy.hidden = false; copy.setAttribute("aria-live", "polite");
  copy.addEventListener("click", () => navigator.clipboard.writeText(copy.dataset.copy).then(() => {
    copy.style.minWidth = copy.offsetWidth + "px"; copy.textContent = copy.dataset.done; setTimeout(() => copy.textContent = label, 1800);
  }));
}
const clock = document.querySelector(".clock");
if (clock) {
  const now = () => clock.lastElementChild.textContent = new Intl.DateTimeFormat("en-GB", { hour: "2-digit", minute: "2-digit", timeZone: "Asia/Baghdad" }).format();
  now(); clock.hidden = false; setInterval(now, 15000);
}

// Opened straight from disk there is no server to turn "work/gard/" into its index.html.
if (location.protocol === "file:") document.querySelectorAll("a[href]").forEach(a => {
  if (a.protocol === "file:" && a.pathname.endsWith("/")) a.pathname += "index.html";
});
