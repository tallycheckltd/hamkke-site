// Inner pages: clouds, stars, the header's glass bubble, and gentle reveals. Transform and opacity only.
(() => {
  const $ = id => document.getElementById(id);
  // clouds: a flat rounded base plus puffs, drifting slowly; a little parallax on scroll
  const small = matchMedia("(max-width:600px)").matches;
  // Phones: four smaller clouds in two lanes, one speed per lane, so they never overlap (same as the homepage).
  const CL = small ? [{ x: -10, y: 8, w: 52, sp: .08 }, { x: 57, y: 32, w: 46, sp: .12 }, { x: -6, y: 58, w: 48, sp: .08 }, { x: 59, y: 82, w: 42, sp: .12 }]
    .map(c => ({ ...c, w: c.w * innerWidth / 100 }))
    : [{ x: 4, y: 18, w: 300, sp: .08 }, { x: 64, y: 34, w: 220, sp: .14 }, { x: 30, y: 64, w: 360, sp: .05 }, { x: 80, y: 78, w: 180, sp: .18 }, { x: 12, y: 92, w: 240, sp: .1 }];
  const SHAPES = [[[.08, .42, .34], [.26, .18, .46], [.5, .06, .5], [.72, .24, .38], [.86, .44, .26]], [[.1, .36, .4], [.34, .1, .52], [.62, .22, .42], [.86, .4, .3]], [[.12, .4, .3], [.3, .26, .38], [.5, .12, .44], [.68, .3, .34], [.84, .46, .22]]];
  const host = $("clouds"); const els = [];
  CL.forEach((c, n) => {
    const el = document.createElement("div"); el.className = "cl"; el.style.width = c.w + "px"; el.style.height = c.w * .5 + "px"; el.style.opacity = .85;
    const inn = document.createElement("div"); inn.className = "in"; inn.style.setProperty("--d", (40 + n * 9) + "s"); inn.style.setProperty("--dx", (n % 2 ? -1 : 1) * (30 + n * 8) + "px");
    inn.innerHTML = `<i class="b" style="left:2%;right:2%;top:55%;height:42%"></i>` + SHAPES[n % 3].map(([l, t, r]) => `<i style="left:${l * 100 - r * 50}%;top:${t * 100}%;width:${r * 100}%;aspect-ratio:1"></i>`).join("");
    el.appendChild(inn); host.appendChild(el); els.push({ el, ...c });
  });
  const place = () => { const range = innerHeight * 1.5; els.forEach(c => { const y = (((c.y / 100) * range - scrollY * c.sp) % range + range) % range - innerHeight * .25; c.el.style.transform = `translate(${c.x}vw, ${y}px)`; }); };
  let busy = false; addEventListener("scroll", () => { if (!busy) { busy = true; requestAnimationFrame(() => { place(); busy = false; }); } }, { passive: true }); place();
  // stars
  const st = $("stars"); for (let i = 0; i < (small ? 35 : 80); i++) { const b = document.createElement("b"); const z = Math.random() < .12 ? 3 : Math.random() < .5 ? 2 : 1.3;
    Object.assign(b.style, { left: Math.random() * 100 + "%", top: Math.random() * 100 + "%", width: z + "px", height: z + "px" }); b.style.setProperty("--t", (2.5 + Math.random() * 4) + "s"); b.style.setProperty("--dl", (-Math.random() * 5) + "s"); st.appendChild(b); }
  // header bubble
  const wrap = document.querySelector(".links"), bub = $("bub");
  wrap.querySelectorAll("a").forEach(a => a.addEventListener("mouseenter", () => { bub.style.left = a.offsetLeft + "px"; bub.style.width = a.offsetWidth + "px"; bub.style.opacity = 1; }));
  wrap.addEventListener("mouseleave", () => { const on = wrap.querySelector("a.on"); if (on) { bub.style.left = on.offsetLeft + "px"; bub.style.width = on.offsetWidth + "px"; } else bub.style.opacity = 0; });
  const on = wrap.querySelector("a.on"); if (on) requestAnimationFrame(() => { bub.style.left = on.offsetLeft + "px"; bub.style.width = on.offsetWidth + "px"; bub.style.opacity = 1; });
  // reveals
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { threshold: .12 });
  document.querySelectorAll(".reveal").forEach(el => io.observe(el));
  // demo form: no network in the mockup, just the thank-you state
  const f = $("demoform"); if (f) f.addEventListener("submit", e => { e.preventDefault(); f.style.display = "none"; $("thanks").style.display = "block"; });
})();
// legal pages: highlight where you are in "On this page"
(() => {
  const links = [...document.querySelectorAll(".ltoc a")]; if (!links.length) return;
  const secs = links.map(a => document.querySelector(a.getAttribute("href")));
  const mark = () => { let cur = 0; secs.forEach((s, i) => { if (s && s.getBoundingClientRect().top < 160) cur = i; }); links.forEach((a, i) => a.classList.toggle("on", i === cur)); };
  addEventListener("scroll", () => requestAnimationFrame(mark), { passive: true }); mark();
})();
// product page: hero tilt, section pills, and the animated pieces (they play when on screen)
(() => {
  const hb = document.getElementById("herobrowser");
  if (hb) { const tilt = () => { const t = Math.min(1, scrollY / (innerHeight * .6)); hb.style.transform = `rotateX(${18 - t * 18}deg) scale(${.94 + t * .06})`; }; addEventListener("scroll", () => requestAnimationFrame(tilt), { passive: true }); tilt(); }
  const pills = [...document.querySelectorAll("#pills a")];
  if (pills.length) { const secs = pills.map(a => document.querySelector(a.getAttribute("href")));
    const mark = () => { let cur = -1; secs.forEach((s, i) => { if (s.getBoundingClientRect().top < innerHeight * .5) cur = i; }); pills.forEach((a, i) => a.classList.toggle("on", i === cur)); };
    addEventListener("scroll", () => requestAnimationFrame(mark), { passive: true }); mark(); }
  const fmt = (v, f) => f === "k" ? (v >= 1000 ? (v / 1000).toFixed(1) + "K" : String(Math.round(v))) : f === "pct" ? Math.round(v) + "%" : Math.round(v).toLocaleString("en-KE");
  const count = el => { const to = +el.dataset.to, f = el.dataset.fmt, t0 = performance.now(); const step = now => { const k = Math.min(1, (now - t0) / 1400), e = 1 - Math.pow(1 - k, 3); el.textContent = fmt(to * e, f); if (k < 1) requestAnimationFrame(step); }; requestAnimationFrame(step); };
  const chat = v => { const [me, typing, ans] = v.querySelectorAll(".msg"), conf = v.querySelector(".confirm"), btn = conf.querySelector("button");
    const run = () => { [me, typing, ans].forEach(m => m.classList.remove("show")); conf.style.opacity = 0; btn.textContent = "Yes, nudge";
      setTimeout(() => me.classList.add("show"), 300); setTimeout(() => typing.classList.add("show"), 1100); setTimeout(() => { typing.classList.remove("show"); ans.classList.add("show"); }, 2600); setTimeout(() => conf.style.opacity = 1, 3400); };
    btn.onclick = () => { btn.textContent = "Nudged ✓"; }; run(); v._loop = setInterval(run, 11000); };
  const media = v => { const segs = v.querySelectorAll(".seg2 span"); let c = false; v._loop = setInterval(() => { c = !c; v.classList.toggle("client", c); segs[0].classList.toggle("on", !c); segs[1].classList.toggle("on", c); }, 2600); };
  const io = new IntersectionObserver(es => es.forEach(e => { const v = e.target;
    if (e.isIntersecting && !v.classList.contains("play")) { v.classList.add("play"); v.querySelectorAll(".count").forEach(count); if (v.classList.contains("v-chat")) chat(v); if (v.classList.contains("v-media")) media(v); }
    else if (!e.isIntersecting && v.classList.contains("play")) { v.classList.remove("play"); clearInterval(v._loop); v.classList.remove("client"); } }), { threshold: .35 });
  document.querySelectorAll("[data-play]").forEach(v => io.observe(v));
})();

(() => {
  // phones: the menu button opens a glass sheet with the links
  (() => { const b = document.querySelector(".mbtn"); if (!b) return; const root = document.documentElement;
    const set = o => { root.classList.toggle("menu-open", o); b.setAttribute("aria-expanded", o); };
    b.addEventListener("click", () => set(!root.classList.contains("menu-open")));
    document.querySelectorAll(".msheet a").forEach(a => a.addEventListener("click", () => set(false)));
    addEventListener("keydown", e => { if (e.key === "Escape") set(false); });
    let y0 = 0; addEventListener("scroll", () => { if (!root.classList.contains("menu-open")) { y0 = scrollY; return; } if (Math.abs(scrollY - y0) > 60) set(false); }, { passive: true }); })();
})();
