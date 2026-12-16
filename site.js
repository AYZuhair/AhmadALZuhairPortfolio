const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;

// Silent looping captures play only while they are on screen, and one film at a time.
const films = [...document.querySelectorAll("video")];
films.filter(v => v.hasAttribute("data-auto") && !calm).forEach(v =>
  new IntersectionObserver(([x]) => x.isIntersecting ? v.play().catch(() => {}) : v.pause(), { threshold: .35 }).observe(v));
films.forEach(v => v.addEventListener("play", () => films.forEach(o => o !== v && o.pause())));

// Each screen and diagram moves once, when it is first reached.
const seen = new IntersectionObserver(es => es.forEach(x => {
  if (x.isIntersecting) { x.target.classList.add("in"); seen.unobserve(x.target); }
}), { threshold: .12 });
document.querySelectorAll(".proj .pic, .feat figure, .how ol, .years ol").forEach(n => seen.observe(n));

// The colour panel that was pressed grows into the next page (browsers without this just open the page).
addEventListener("click", ev => {
  const a = ev.target.closest('a[href*="work/"]'), panel = a && a.closest(".brand");
  if (!panel) return;
  document.querySelectorAll(".brand").forEach(b => b.style.viewTransitionName = "none");
  panel.style.viewTransitionName = "project";
});
