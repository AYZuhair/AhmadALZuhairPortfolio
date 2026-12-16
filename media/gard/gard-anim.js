/*!
 * <gard-logo> — animated G.A.R.D logo, one element for every assistant state.
 *
 *   <script src="gard-anim.js"></script>
 *   <gard-logo state="boot"></gard-logo>
 *
 * Attributes / properties
 *   state     boot | idle | loading | listening | thinking | speaking | success | alert | shutdown | off
 *             boot and success are one-shots that settle into `after` (default idle); shutdown settles into off.
 *   variant   full (default, the whole lockup) | mark (reticle + arrowhead, for icons and avatars)
 *   progress  0..1 while loading; leave it out for an indeterminate spinner
 *   after     the state boot and success settle into (default idle)
 *   el.level  0..1 live audio level (mic or TTS). Without it, listening and speaking simulate one.
 *   el.play(state) -> Promise that resolves when a one-shot settles.
 *   el.glitch(ms)  fire a glitch burst on demand.
 * Events: gard:statechange {detail:{state}}, gard:settle {detail:{state}}
 * Colours: CSS color (ink), --gard-signal, --gard-glitch.  Honours prefers-reduced-motion.
 */
(() => {
  if (customElements.get('gard-logo')) return;
  const CX = 836, CY = 455, NS = 'http://www.w3.org/2000/svg';
  const P = (r, a) => [CX + r * Math.cos(a * Math.PI / 180), CY + r * Math.sin(a * Math.PI / 180)];
  const arc = (r, a0, a1) => {
    const [x0, y0] = P(r, a0), [x1, y1] = P(r, a1);
    const large = (((a1 - a0) % 360) + 360) % 360 > 180 ? 1 : 0;
    return `M${x0.toFixed(1)} ${y0.toFixed(1)}A${r} ${r} 0 ${large} 1 ${x1.toFixed(1)} ${y1.toFixed(1)}`;
  };
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const ONE_SHOT = { boot: 1, success: 1, shutdown: 1 };

  const TRACES = ['M612 300H560L536 330H245', 'M1110 292L1140 325H1252', 'M530 372H150L128 393', 'M600 576H150L128 548',
    'M600 596H425', 'M1170 347H1558L1574 366', 'M1180 548H1512L1532 530', 'M1110 578H1310'];
  const NODES = [[1096, 276, 12, 'led'], [1572, 370, 10], [86, 402, 10], [86, 532, 10], [1542, 510, 10], [1556, 542, 8]];
  const TICKS = [];
  for (let i = 0; i < 5; i++) TICKS.push(`M${298 + i * 26} 589h18l-6 12h-18z`);
  for (let i = 0; i < 5; i++) TICKS.push(`M${1270 + i * 26} 319h18l-6 12h-18z`);
  const STREAKS = ['M215 412H60', 'M200 440H20', 'M230 470H120', 'M180 498H40', 'M1470 418H1610', 'M1480 446H1660', 'M1460 474H1580', 'M1500 500H1630'];

  const WORD = `
    <path fill="none" stroke-width="36" d="M478 403H265Q243 403 243 425V485Q243 507 265 507H448Q470 507 470 485V458H380"/>
    <rect stroke="none" x="510" y="501" width="24" height="24"/>
    <path stroke="none" fill-rule="evenodd" d="M558 525L640 385H694L776 525H722L706 498H628L612 525ZM667 434L638 478H696Z"/>
    <rect stroke="none" x="794" y="501" width="24" height="24"/>
    <path fill="none" stroke-width="36" d="M858 540V403H1062Q1082 403 1082 423V445Q1082 466 1062 466H900"/>
    <path fill="none" stroke-width="38" d="M985 466L1088 545"/>
    <rect stroke="none" x="1130" y="501" width="24" height="24"/>
    <path fill="none" stroke-width="36" d="M1206 403H1418Q1442 403 1442 427V483Q1442 507 1418 507H1206Z"/>`;

  const CSS = `
gard-logo{display:inline-block;vertical-align:middle;line-height:0;width:480px;max-width:100%;--gard-signal:#00e5ff;--gard-glitch:#ff2a3d}
gard-logo[variant=mark]{width:160px}
gard-logo svg{display:block;width:100%;height:auto;overflow:visible}
gard-logo .gs{--k:currentColor;--lv:0}
gard-logo[data-s=alert] .gs{--k:var(--gard-glitch)}
gard-logo .gs .thin,gard-logo .gs .mid,gard-logo .gs .bold,gard-logo .gs .dotted{fill:none;stroke:var(--k);transition:stroke .35s}
gard-logo .thin{stroke-width:2.5}gard-logo .mid{stroke-width:5}gard-logo .bold{stroke-width:9}
gard-logo .dotted{stroke-dasharray:2 9}
gard-logo .g-nodes rect,gard-logo .tick,gard-logo .g-arrow{fill:var(--k);transition:fill .35s,opacity .25s}
gard-logo .g-main{fill:var(--k);stroke:var(--k);transition:fill .35s,stroke .35s}
gard-logo .g-red{fill:var(--gard-glitch);stroke:var(--gard-glitch);opacity:0}
gard-logo .g-cyan{fill:var(--gard-signal);stroke:var(--gard-signal);opacity:0}
gard-logo .g-sl{fill:var(--k);stroke:var(--k);opacity:0}
gard-logo .rot,gard-logo .g-ring,gard-logo .g-word,gard-logo .g-nodes rect,gard-logo .g-arrow,gard-logo .g-ripples circle{transform-box:fill-box;transform-origin:50% 50%}
gard-logo .g-prog{fill:none;stroke:var(--gard-signal);stroke-width:6;opacity:0;stroke-dasharray:.18 .82;transition:opacity .3s,stroke-dasharray .3s}
gard-logo .g-ripples circle{fill:none;stroke:var(--gard-signal);stroke-width:2.5;opacity:0}
gard-logo .g-radar{opacity:0;transition:opacity .3s}
gard-logo .g-radar path{fill:none;stroke:var(--gard-signal);stroke-width:2.5}
gard-logo .g-wave{opacity:0;transition:opacity .3s}
gard-logo .g-wave rect{fill:var(--gard-signal)}
gard-logo .g-arrow,gard-logo .g-markx{display:none}
gard-logo .g-streaks path{opacity:.55}
/* mark variant */
gard-logo .is-mark .g-hud{mask:none}
gard-logo .is-mark :is(.g-streaks,.g-traces,.g-nodes,.g-ticks,.g-word,.g-cross,.g-vt){display:none}
gard-logo .is-mark :is(.g-arrow,.g-markx){display:inline}
gard-logo .is-mark .thin{stroke-width:9}gard-logo .is-mark .mid{stroke-width:14}gard-logo .is-mark .bold{stroke-width:28}
gard-logo .is-mark .g-prog{stroke-width:14}gard-logo .is-mark .g-ripples circle{stroke-width:6}gard-logo .is-mark .g-radar path{stroke-width:6}
gard-logo .is-mark .dotted{stroke-dasharray:4 14}
/* off */
gard-logo[data-s=off] svg{opacity:0}
/* idle */
gard-logo[data-s=idle] .g-spinA{animation:g-spin 48s linear infinite}
gard-logo[data-s=idle] .g-spinB{animation:g-spin 72s linear infinite reverse}
gard-logo[data-s=idle] .g-ring{animation:g-breath 5s ease-in-out infinite}
gard-logo[data-s=idle] .tick{animation:g-chase 3.2s ease-in-out infinite;animation-delay:calc(var(--i)*.16s)}
gard-logo[data-s=idle] .g-streaks path{animation:g-drift 6s ease-in-out infinite;animation-delay:calc(var(--i)*-.7s)}
gard-logo[data-s=idle] .led{animation:g-led 4s steps(1) infinite}
gard-logo[data-s=idle] .g-cross{animation:g-cross 6s ease-in-out infinite}
gard-logo[data-s=idle] .g-arrow{animation:g-breath 5s ease-in-out infinite}
/* loading */
gard-logo[data-s=loading] .g-spinA{animation:g-spin 1.3s cubic-bezier(.55,.1,.45,.9) infinite}
gard-logo[data-s=loading] .g-spinB{animation:g-spin 2.8s linear infinite reverse}
gard-logo[data-s=loading] .g-prog{opacity:1;animation:g-indet 1.4s linear infinite}
gard-logo[data-s=loading][progress] .g-prog{animation:none}
gard-logo[data-s=loading] .tick{animation:g-chase 1s linear infinite;animation-delay:calc(var(--j)*.1s)}
gard-logo[data-s=loading][progress] .tick{animation:none}
gard-logo[data-s=loading] .g-word,gard-logo[data-s=loading] .g-arrow{animation:g-breath 1.6s ease-in-out infinite}
gard-logo[data-s=loading] .g-streaks path{animation:g-drift 1.2s ease-in-out infinite;animation-delay:calc(var(--i)*-.15s)}
/* listening */
gard-logo[data-s=listening] .g-ripples circle{animation:g-rip 2.1s cubic-bezier(.2,.6,.3,1) infinite;animation-delay:calc(var(--i)*.7s)}
gard-logo[data-s=listening] :is(.g-ring,.g-spinA .bold){stroke:var(--gard-signal)}
gard-logo[data-s=listening] .g-ring{stroke-width:calc(2.5px + var(--lv)*9px)}
gard-logo[data-s=listening] .is-mark .g-ring{stroke-width:calc(9px + var(--lv)*16px)}
gard-logo[data-s=listening] .g-spinA{animation:g-spin 14s linear infinite}
gard-logo[data-s=listening] .g-arrow{fill:var(--gard-signal)}
/* thinking */
gard-logo[data-s=thinking] .g-radar{opacity:1}
gard-logo[data-s=thinking] .g-radar g{animation:g-spin 1.8s linear infinite}
gard-logo[data-s=thinking] .g-spinA{animation:g-osc 1.3s cubic-bezier(.65,0,.35,1) infinite alternate}
gard-logo[data-s=thinking] .g-spinB{animation:g-spin 3s linear infinite reverse}
gard-logo[data-s=thinking] .dotted{stroke:var(--gard-signal)}
gard-logo[data-s=thinking] .tick{animation:g-chase 1.6s ease-in-out infinite alternate;animation-delay:calc(var(--j)*.12s)}
gard-logo[data-s=thinking] .g-arrow{animation:g-breath 1.3s ease-in-out infinite}
/* speaking */
gard-logo[data-s=speaking] .g-wave{opacity:1}
gard-logo[data-s=speaking] :is(.g-ring,.g-spinA .bold){stroke:var(--gard-signal)}
gard-logo[data-s=speaking] .g-ring{stroke-width:calc(2.5px + var(--lv)*6px)}
gard-logo[data-s=speaking] .is-mark .g-ring{stroke-width:calc(9px + var(--lv)*12px)}
gard-logo[data-s=speaking] .g-spinA{animation:g-spin 16s linear infinite}
gard-logo[data-s=speaking] .g-cross{opacity:0}
gard-logo[data-s=speaking] .is-mark .g-arrow{opacity:0}
/* alert */
gard-logo[data-s=alert] svg{animation:g-shake .5s steps(2) infinite}
gard-logo[data-s=alert] .g-spinA{animation:g-blink .6s steps(1) infinite}
gard-logo[data-s=alert] .g-spinB{animation:g-spin 6s linear infinite}
gard-logo[data-s=alert] .tick{animation:g-blink .6s steps(1) infinite;animation-delay:calc(var(--i)*.3s)}
gard-logo[data-s=alert] .g-red{opacity:.9;transform:translateX(-5px)}
@keyframes g-spin{to{transform:rotate(360deg)}}
@keyframes g-osc{from{transform:rotate(-40deg)}to{transform:rotate(40deg)}}
@keyframes g-breath{0%,100%{opacity:.55}50%{opacity:1}}
@keyframes g-rip{0%{transform:scale(1);opacity:.9}100%{transform:scale(var(--rip,1.55));opacity:0}}
@keyframes g-chase{0%,100%{opacity:.2}25%{opacity:1}}
@keyframes g-blink{0%{opacity:1}50%{opacity:.15}}
@keyframes g-indet{from{stroke-dashoffset:0}to{stroke-dashoffset:-1}}
@keyframes g-drift{0%,100%{transform:translateX(0);opacity:.55}50%{transform:translateX(-18px);opacity:.2}}
@keyframes g-led{0%{fill:var(--k)}88%{fill:var(--gard-signal)}94%{fill:var(--k)}97%{fill:var(--gard-signal)}}
@keyframes g-cross{0%,100%{transform:translateY(0)}50%{transform:translateY(-22px)}}
@keyframes g-shake{0%{transform:translate(0,0)}50%{transform:translate(-3px,1px)}}
gard-logo .is-mark{--rip:1.22}
@media (prefers-reduced-motion:reduce){
 gard-logo *{animation:none!important}
 gard-logo[data-s=loading] .g-prog{stroke-dasharray:.25 .75}
}`;

  let uid = 0;
  function injectCSS() {
    if (document.getElementById('gard-logo-css')) return;
    const s = document.createElement('style');
    s.id = 'gard-logo-css';
    s.textContent = CSS;
    document.head.appendChild(s);
  }

  function markup(u) {
    const rot = '<circle r="262" cx="836" cy="455" fill="none" stroke="none"/>';
    const radar = [0, 4, 8, 12, 16].map((d, i) => {
      const [x, y] = P(214, -90 - d);
      return `<path d="M836 455L${x.toFixed(1)} ${y.toFixed(1)}" opacity="${(1 - i * .2).toFixed(2)}"/>`;
    }).join('');
    let bars = '';
    for (let i = 0; i < 17; i++) {
      const x = 836 - 8 * 16 + i * 16 - 3;
      bars += `<rect class="wb" x="${x}" y="600" width="7" height="4"/><rect class="wt" x="${x}" y="306" width="7" height="4"/>`;
    }
    return `<svg class="gs" viewBox="0 0 1672 941" xmlns="${NS}" role="img" aria-label="G.A.R.D">
<defs>
 <clipPath id="${u}c"><rect x="0" y="385" width="1672" height="140"/></clipPath>
 <mask id="${u}m" maskUnits="userSpaceOnUse" x="-200" y="-200" width="2072" height="1341"><rect x="-200" y="-200" width="2072" height="1341" fill="#fff"/><rect x="205" y="362" width="1260" height="186" fill="#000"/></mask>
 <g id="${u}w" clip-path="url(#${u}c)">${WORD}</g>
 <clipPath id="${u}s1"><rect class="s1" x="0" y="0" width="1672" height="0"/></clipPath>
 <clipPath id="${u}s2"><rect class="s2" x="0" y="0" width="1672" height="0"/></clipPath>
</defs>
<g class="g-streaks">${STREAKS.map((d, i) => `<path class="thin draw" style="--i:${i}" pathLength="1" stroke-width="2" d="${d}"/>`).join('')}</g>
<g class="g-hud" mask="url(#${u}m)">
 <g class="g-ripples">${[0, 1, 2].map(i => `<circle style="--i:${i}" cx="836" cy="455" r="218"/>`).join('')}</g>
 <g class="g-radar"><g class="rot">${rot}${radar}</g></g>
 <circle class="thin draw g-ring" pathLength="1" cx="836" cy="455" r="218"/>
 <circle class="g-prog" pathLength="1" cx="836" cy="455" r="234" transform="rotate(-90 836 455)"/>
 <g class="g-spinA rot">${rot}<path class="bold draw" pathLength="1" d="${arc(250, -138, -93)}"/><path class="bold draw" pathLength="1" d="${arc(250, 22, 78)}"/></g>
 <g class="g-spinB rot">${rot}<path class="thin dotted" d="${arc(250, -82, -22)}"/><path class="thin draw" pathLength="1" d="${arc(250, 100, 152)}"/><path class="mid draw" pathLength="1" d="${arc(234, 190, 212)}"/></g>
 <path class="thin draw g-vt" pathLength="1" d="M836 455V118"/><path class="thin draw g-vt" pathLength="1" d="M836 455V800"/>
 <path class="thin draw g-markx" pathLength="1" d="M836 320V170M836 590V740M690 455H551M982 455H1121"/>
 <path class="thin g-cross" d="M818 283H854"/>
 <g class="g-traces">${TRACES.map(d => `<path class="thin draw" pathLength="1" d="${d}"/>`).join('')}</g>
 <g class="g-nodes">${NODES.map(([x, y, s, c]) => `<rect${c ? ` class="${c}"` : ''} x="${x}" y="${y}" width="${s}" height="${s}"/>`).join('')}</g>
 <g class="g-ticks">${TICKS.map((d, i) => `<path class="tick" style="--i:${i};--j:${i % 5}" d="${d}"/>`).join('')}</g>
 <g class="g-wave">${bars}</g>
</g>
<g class="g-word">
 <use class="g-red" href="#${u}w"/><use class="g-cyan" href="#${u}w"/>
 <use class="g-main" href="#${u}w"/>
 <use class="g-sl" href="#${u}w" clip-path="url(#${u}s1)"/><use class="g-sl" href="#${u}w" clip-path="url(#${u}s2)"/>
</g>
<path class="g-arrow" fill-rule="evenodd" d="M836 335L756 470H916ZM836 385L792 455H880Z"/>
</svg>`;
  }

  class GardLogo extends HTMLElement {
    static get observedAttributes() { return ['state', 'variant', 'progress']; }
    constructor() { super(); this._anims = []; this._timers = []; this._lv = 0; this._ext = null; this._extT = 0; this._gUntil = 0; this._gNext = 0; this._gLive = false; }
    connectedCallback() {
      if (!this._svg) this._build();
      if (!this._s) this._apply(this.getAttribute('state') || 'boot');
      const loop = t => { this._frame(t); this._raf = requestAnimationFrame(loop); };
      this._raf = requestAnimationFrame(loop);
    }
    disconnectedCallback() { cancelAnimationFrame(this._raf); }
    attributeChangedCallback(n, o, v) {
      if (!this._svg) return;
      if (n === 'state' && v && v !== this._s) this._apply(v);
      if (n === 'variant') this._variant();
      if (n === 'progress') this._progress();
    }
    get state() { return this._s; }
    set state(v) { if (v === this._s && ONE_SHOT[v]) this._apply(v); else this.setAttribute('state', v); }
    get progress() { const p = this.getAttribute('progress'); return p == null ? null : +p; }
    set progress(v) { v == null ? this.removeAttribute('progress') : this.setAttribute('progress', v); }
    get level() { return this._lv; }
    set level(v) { this._ext = Math.max(0, Math.min(1, +v || 0)); this._extT = performance.now(); }
    play(s) {
      return new Promise(res => {
        const h = e => { if (e.detail.state === s) { this.removeEventListener('gard:settle', h); res(); } };
        this.addEventListener('gard:settle', h);
        this.state = s;
      });
    }
    glitch(ms = 260) { if (!reduce.matches) this._gUntil = performance.now() + ms; }

    _build() {
      injectCSS();
      this._u = 'gard' + (++uid) + '-';
      this.innerHTML = markup(this._u);
      const q = s => this.querySelector(s), qa = s => [...this.querySelectorAll(s)];
      this._svg = q('svg');
      this.$ = {
        word: q('.g-word'), red: q('.g-red'), cyan: q('.g-cyan'), main: q('.g-main'), sl: qa('.g-sl'),
        s1: q('.s1'), s2: q('.s2'), ring: q('.g-ring'), prog: q('.g-prog'), A: q('.g-spinA'), B: q('.g-spinB'),
        vt: qa('.g-vt'), markx: q('.g-markx'), cross: q('.g-cross'), traces: qa('.g-traces path'), nodes: qa('.g-nodes rect'),
        ticks: qa('.tick'), streaks: qa('.g-streaks path'), ripples: qa('.g-ripples circle'), arrow: q('.g-arrow'),
        wb: qa('.wb'), wt: qa('.wt'),
      };
      this._variant();
    }
    _variant() {
      const mark = this.getAttribute('variant') === 'mark';
      this._svg.classList.toggle('is-mark', mark);
      this._svg.setAttribute('viewBox', mark ? '541 160 590 590' : '0 0 1672 941');
    }
    _progress() {
      const p = this.progress, $ = this.$;
      if (p == null || isNaN(p)) { $.prog.style.strokeDasharray = ''; $.ticks.forEach(t => t.style.opacity = ''); return; }
      const v = Math.max(0, Math.min(1, p));
      $.prog.style.strokeDasharray = `${v} 1`;
      if (this._s === 'loading') $.ticks.forEach((t, i) => t.style.opacity = i < Math.round(v * 10) ? 1 : .2);
    }
    _A(el, kf, o) { const a = el.animate(kf, Object.assign({ fill: 'both', easing: 'cubic-bezier(.2,.8,.2,1)' }, o)); this._anims.push(a); return a; }
    _later(fn, ms) { this._timers.push(setTimeout(fn, ms)); }
    _reset() {
      this._anims.forEach(a => a.cancel()); this._anims = [];
      this._timers.forEach(clearTimeout); this._timers = [];
      this.$.ticks.forEach(t => t.style.opacity = '');
      this.$.arrow.style.transform = '';
    }
    _apply(s) {
      this._reset();
      if (!ONE_SHOT[s] && s !== 'off') this._loop = s;
      this._s = s;
      this.dataset.s = s;
      if (this.getAttribute('state') !== s) this.setAttribute('state', s);
      this._gNext = performance.now() + (s === 'alert' ? 200 : 2500 + Math.random() * 4000);
      this._progress();
      this.dispatchEvent(new CustomEvent('gard:statechange', { detail: { state: s }, bubbles: true }));
      if (s === 'boot') this._boot();
      else if (s === 'shutdown') this._shutdown();
      else if (s === 'success') this._success();
    }
    _settle(s, next) {
      this.dispatchEvent(new CustomEvent('gard:settle', { detail: { state: s }, bubbles: true }));
      if (this._s === s) this._apply(next);
    }
    _boot() {
      const $ = this.$, r = reduce.matches, k = r ? 0 : 1, draw = [{ strokeDashoffset: 1, strokeDasharray: '1 1' }, { strokeDashoffset: 0, strokeDasharray: '1 1' }];
      if (r) { this._A(this._svg, [{ opacity: 0 }, { opacity: 1 }], { duration: 400 }); this._later(() => this._settle('boot', this.getAttribute('after') || 'idle'), 450); return; }
      this._A(this._svg, [{ opacity: 1 }, { opacity: 1 }], { duration: 10 });
      [...$.vt, $.markx].forEach(e => this._A(e, draw, { duration: 600, easing: 'cubic-bezier(.7,0,.3,1)' }));
      this._A($.ring, draw, { duration: 800, delay: 150, easing: 'cubic-bezier(.65,0,.35,1)' });
      this._A($.A, [{ transform: 'rotate(-200deg)', opacity: 0 }, { transform: 'rotate(0)', opacity: 1 }], { duration: 1100, delay: 350 });
      this._A($.B, [{ transform: 'rotate(140deg)', opacity: 0 }, { transform: 'rotate(0)', opacity: 1 }], { duration: 1200, delay: 450 });
      $.traces.forEach((e, i) => this._A(e, draw, { duration: 500, delay: 700 + i * 60, easing: 'cubic-bezier(.4,0,.2,1)' }));
      $.nodes.forEach((e, i) => this._A(e, [{ transform: 'scale(0)', opacity: 0 }, { transform: 'scale(1.8)', opacity: 1, offset: .6 }, { transform: 'scale(1)', opacity: 1 }], { duration: 380, delay: 1050 + i * 50 }));
      $.ticks.forEach((e, i) => this._A(e, [{ opacity: 0 }, { opacity: 1 }], { duration: 120, delay: 1150 + (i % 5) * 55 + (i > 4 ? 120 : 0), easing: 'steps(2)' }));
      $.streaks.forEach((e, i) => this._A(e, [{ transform: `translateX(${i < 4 ? -160 : 160}px)`, opacity: 0 }, { transform: 'translateX(0)', opacity: .55 }], { duration: 700, delay: 950 + (i % 4) * 70 }));
      this._A($.cross, [{ opacity: 0, transform: 'translateY(30px)' }, { opacity: 1, transform: 'translateY(0)' }], { duration: 500, delay: 1300 });
      this._A($.word, [{ clipPath: 'inset(0 100% 0 0)' }, { clipPath: 'inset(0 0% 0 0)' }], { duration: 750, delay: 1250, easing: 'cubic-bezier(.7,0,.2,1)' });
      this._A($.arrow, [{ transform: 'scale(0) rotate(-90deg)', opacity: 0 }, { transform: 'scale(1) rotate(0)', opacity: 1 }], { duration: 700, delay: 900 });
      this._A($.ring, [{ stroke: 'var(--gard-signal)' }, { stroke: 'var(--k)' }], { duration: 700, delay: 2050, fill: 'none', easing: 'ease-out' });
      this._later(() => this.glitch(800), 1250 * k);
      this._later(() => this.glitch(160), 2300);
      this._later(() => this._settle('boot', this.getAttribute('after') || 'idle'), 2600);
    }
    _shutdown() {
      const $ = this.$, r = reduce.matches, undraw = [{ strokeDashoffset: 0, strokeDasharray: '1 1' }, { strokeDashoffset: 1, strokeDasharray: '1 1' }], ease = 'cubic-bezier(.7,0,.84,0)';
      if (r) { this._A(this._svg, [{ opacity: 1 }, { opacity: 0 }], { duration: 400 }); this._later(() => this._settle('shutdown', 'off'), 450); return; }
      this.glitch(320);
      this._A($.word, [{ transform: 'scale(1,1)', opacity: 1 }, { transform: 'scale(1.02,.04)', opacity: 1, offset: .5 }, { transform: 'scale(0,.04)', opacity: 1, offset: .9 }, { transform: 'scale(0,0)', opacity: 0 }], { duration: 520, delay: 260, easing: 'cubic-bezier(.5,0,.5,1)' });
      $.traces.forEach((e, i) => this._A(e, undraw, { duration: 400, delay: 200 + i * 40, easing: ease }));
      [...$.nodes, ...$.ticks, ...$.streaks, $.cross].forEach((e, i) => this._A(e, [{ opacity: 1 }, { opacity: 0 }], { duration: 200, delay: 200 + (i % 6) * 40, easing: 'steps(2)' }));
      this._A($.A, [{ transform: 'rotate(0)', opacity: 1 }, { transform: 'rotate(220deg)', opacity: 0 }], { duration: 800, delay: 350, easing: ease });
      this._A($.B, [{ transform: 'rotate(0)', opacity: 1 }, { transform: 'rotate(-160deg)', opacity: 0 }], { duration: 800, delay: 400, easing: ease });
      [...$.vt, $.markx].forEach(e => this._A(e, undraw, { duration: 500, delay: 500, easing: ease }));
      this._A($.arrow, [{ transform: 'scale(1)', opacity: 1 }, { transform: 'scale(0)', opacity: 0 }], { duration: 450, delay: 450, easing: ease });
      this._A($.ring, [{ transform: 'scale(1)', opacity: 1 }, { transform: 'scale(.03)', opacity: 1, strokeWidth: 60, offset: .8 }, { transform: 'scale(0)', opacity: 0 }], { duration: 750, delay: 650, easing: 'cubic-bezier(.6,0,.4,1)' });
      this._later(() => this._settle('shutdown', 'off'), 1500);
    }
    _success() {
      const $ = this.$, back = this.getAttribute('after') || (this._loop && this._loop !== 'alert' ? this._loop : 'idle');
      this._A($.ring, [{ stroke: 'var(--gard-signal)', strokeWidth: 10 }, { stroke: 'var(--k)' }], { duration: 1200, fill: 'none', easing: 'ease-out' });
      this._A($.A, [{ transform: 'rotate(0)' }, { transform: 'rotate(360deg)' }], { duration: reduce.matches ? 1 : 900, easing: 'cubic-bezier(.65,0,.35,1)', fill: 'none' });
      this._A($.ripples[0], [{ transform: 'scale(1)', opacity: 1, stroke: 'var(--gard-signal)' }, { transform: 'scale(var(--rip,1.55))', opacity: 0 }], { duration: 900, easing: 'cubic-bezier(.2,.6,.3,1)', fill: 'none' });
      $.ticks.forEach((e, i) => this._A(e, [{ opacity: .2, fill: 'var(--gard-signal)' }, { opacity: 1, fill: 'var(--gard-signal)' }, { opacity: 1, fill: 'var(--gard-signal)' }], { duration: 1200, delay: (i % 5) * 50, fill: 'none' }));
      this._A($.arrow, [{ fill: 'var(--gard-signal)', transform: 'scale(1.15)' }, { fill: 'var(--k)', transform: 'scale(1)' }], { duration: 900, fill: 'none' });
      this._later(() => this._settle('success', back), 1300);
    }
    _frame(t) {
      const $ = this.$; if (!$) return;
      const s = this._s, r = reduce.matches;
      // random glitch bursts
      if (!r && (s === 'idle' || s === 'alert') && t > this._gNext) {
        this.glitch(s === 'alert' ? 120 + Math.random() * 160 : 160 + Math.random() * 180);
        this._gNext = t + (s === 'alert' ? 500 + Math.random() * 900 : 4500 + Math.random() * 6000);
      }
      if (t < this._gUntil) {
        if (!this._gT || t - this._gT > 55) {
          this._gT = t; this._gLive = true;
          const R = (a) => (Math.random() * 2 - 1) * a;
          $.red.style.opacity = .95; $.red.style.transform = `translate(${-4 - Math.random() * 12}px,${R(2)}px)`;
          $.cyan.style.opacity = .95; $.cyan.style.transform = `translate(${4 + Math.random() * 12}px,${R(2)}px)`;
          $.main.style.transform = `translateX(${R(3)}px)`;
          [$.s1, $.s2].forEach((c, i) => { const y = 385 + Math.random() * 120; c.setAttribute('y', y); c.setAttribute('height', 4 + Math.random() * 22); $.sl[i].style.opacity = 1; $.sl[i].style.transform = `translateX(${R(34)}px)`; });
        }
      } else if (this._gLive) {
        this._gLive = false;
        [$.red, $.cyan, $.main, ...$.sl].forEach(e => { e.style.transform = ''; e.style.opacity = ''; });
      }
      // audio level
      if (s === 'listening' || s === 'speaking') {
        const sec = t / 1000; let tgt;
        if (this._ext != null && t - this._extT < 400) tgt = this._ext;
        else if (s === 'listening') tgt = .18 + .3 * Math.abs(Math.sin(sec * 1.7) * Math.sin(sec * 4.3 + 1)) + Math.random() * .08;
        else { const syl = Math.max(0, Math.sin(sec * 8.5)) * (.55 + .45 * Math.sin(sec * 1.9)); tgt = .15 + .75 * syl * (Math.sin(sec * .7) > -.7 ? 1 : .1) + Math.random() * .1; }
        this._lv += (tgt - this._lv) * (tgt > this._lv ? .45 : .18);
        this._svg.style.setProperty('--lv', this._lv.toFixed(3));
        const lit = Math.round(this._lv * 5.5);
        $.ticks.forEach((e, i) => e.style.opacity = (i % 5) < lit ? 1 : .18);
        if (s === 'speaking') {
          const n = $.wb.length;
          for (let i = 0; i < n; i++) {
            const shape = Math.pow(Math.sin(Math.PI * (i + .5) / n), 1.4);
            const h = 4 + this._lv * 44 * shape * (.55 + .45 * Math.sin(sec * 13 + i * 1.7));
            $.wb[i].setAttribute('height', h.toFixed(1)); $.wb[i].setAttribute('y', (614 - h / 2).toFixed(1));
            $.wt[i].setAttribute('height', (h * .6).toFixed(1)); $.wt[i].setAttribute('y', (306 - h * .3).toFixed(1));
          }
        }
      } else if (this._lv) { this._lv = 0; this._svg.style.setProperty('--lv', 0); }
    }
  }
  customElements.define('gard-logo', GardLogo);
})();
