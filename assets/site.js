(() => {
  "use strict";
  const doc = document.documentElement;
  doc.classList.add("js");
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const AR = doc.lang === "ar";
  const L = AR ? { close: "إغلاق القائمة", open: "فتح القائمة", copied: "تم النسخ" } : { close: "Close menu", open: "Open menu", copied: "Copied" };
  const BASE = ((document.currentScript && document.currentScript.src) || "assets/site.js").replace(/site\.js(\?.*)?$/, "");

  /* ---------- language switch: slide the knob, fade, then go ---------- */
  $$(".lang-sw").forEach(sw => sw.addEventListener("click", e => {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    e.preventDefault();
    try { localStorage.setItem("yh-lang", sw.dataset.cur === "en" ? "ar" : "en"); } catch (_) {}
    try { sessionStorage.setItem("yh-intro", "1"); } catch (_) {}
    sw.classList.add("go");
    const href = sw.getAttribute("href") + location.hash;
    setTimeout(() => doc.classList.add("lang-leave"), 220);
    setTimeout(() => { location.href = href; }, reduce ? 0 : 480);
  }));

  /* ---------- mobile menu ---------- */
  const menuBtn = $(".menu-btn"), links = $(".links");
  if (menuBtn && links) {
    const setMenu = open => {
      links.classList.toggle("show", open);
      menuBtn.setAttribute("aria-expanded", open);
      menuBtn.setAttribute("aria-label", open ? L.close : L.open);
    };
    menuBtn.addEventListener("click", e => { e.stopPropagation(); setMenu(!links.classList.contains("show")); });
    links.addEventListener("click", e => { if (e.target.closest("a")) setMenu(false); });
    document.addEventListener("click", e => { if (links.classList.contains("show") && !e.target.closest(".nav")) setMenu(false); });
    document.addEventListener("keydown", e => { if (e.key === "Escape" && links.classList.contains("show")) { setMenu(false); menuBtn.focus(); } });
    addEventListener("resize", () => { if (innerWidth > 980) setMenu(false); });
  }

  /* ---------- text splitting (letters / words) ---------- */
  const splitText = (el, mode) => {
    let i = 0;
    const walk = node => {
      [...node.childNodes].forEach(n => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(p => {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(p)); return; }
            if (mode === "words") {
              const s = document.createElement("span"); s.className = "w"; s.style.setProperty("--i", i++); s.textContent = p; frag.appendChild(s); return;
            }
            const wd = document.createElement("span"); wd.className = "wd";
            [...p].forEach(c => { const s = document.createElement("span"); s.className = "ch"; s.style.setProperty("--i", i++); s.textContent = c; wd.appendChild(s); });
            frag.appendChild(wd);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1 && !n.matches("br")) walk(n);
      });
    };
    if (!el.getAttribute("aria-label")) el.setAttribute("aria-label", el.textContent.replace(/\s+/g, " ").trim());
    walk(el);
    $$(".wd,.w", el).forEach(s => s.setAttribute("aria-hidden", "true"));
  };
  /* Arabic letters join, so Arabic text animates word by word instead of letter by letter */
  $$("[data-split]").forEach(el => {
    const arabic = /[\u0600-\u06FF]/.test(el.textContent);
    if (AR && arabic) { el.classList.add("words"); splitText(el, "words"); }
    else { if (AR) el.setAttribute("dir", "ltr"); el.classList.add("split"); splitText(el, "chars"); }
  });
  $$("[data-words]").forEach(el => { el.classList.add("words"); splitText(el, "words"); });

  /* ---------- reveal on load + on scroll ---------- */
  const heroSel = ".hero .rv,.hero .pop,.hero .split,.hero .words,.hero .tag,.a-hero .rv,.a-hero .split,.a-hero .words";
  const startHero = () => requestAnimationFrame(() => requestAnimationFrame(() => $$(heroSel).forEach(el => el.classList.add("in"))));
  const introEl = $("#intro");
  const hasIntro = introEl && doc.classList.contains("intro-on");
  if (introEl && !hasIntro) introEl.remove();
  if (hasIntro) addEventListener("intro:open", startHero, { once: true }); else startHero();

  /* ---------- intro: warp stars, logo drawn as outline, name, doors (about 3.8s) ---------- */
  if (hasIntro) {
    try { sessionStorage.setItem("yh-intro", "1"); } catch (e) {}
    /* logo raster, used to break the logo into pieces when the blade cuts it */
    const mark = $(".in-mark", introEl), shards = [];
    let raster = null, rasterCv = null, cutRect = null, cutting = false;
    const blade = $(".in-blade", introEl);
    (() => {
      const svg = $(".in-logo", introEl).cloneNode(true);
      svg.setAttribute("xmlns", "http://www.w3.org/2000/svg"); svg.setAttribute("width", 888); svg.setAttribute("height", 524);
      svg.querySelectorAll(".lw *").forEach(e => e.setAttribute("fill", "#fff"));
      svg.querySelectorAll(".lg *").forEach(e => e.setAttribute("fill", "#31ee33"));
      const img = new Image();
      img.onload = () => { const oc = document.createElement("canvas"); oc.width = 888; oc.height = 524; const o = oc.getContext("2d"); o.drawImage(img, 0, 0); rasterCv = oc; try { raster = o.getImageData(0, 0, 888, 524); } catch (e) {} };
      img.src = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(new XMLSerializer().serializeToString(svg));
    })();
    const CUT = 680;
    const shatter = () => {
      if (!raster) return;
      const r = mark.getBoundingClientRect(), step = innerWidth < 700 ? 4.2 : 4;
      cutRect = r; cutting = true;
      const sx = 888 / r.width, sy = 524 / r.height, cyp = r.top + r.height / 2, now = performance.now();
      for (let y = 0; y < r.height; y += step) for (let x = 0; x < r.width; x += step) {
        const i = ((y * sy | 0) * 888 + (x * sx | 0)) * 4;
        if (raster.data[i + 3] < 128) continue;
        const g = raster.data[i] < 120, X = r.left + x, Y = r.top + y, up = Y < cyp ? -1 : 1;
        shards.push({ x: X * dpr, y: Y * dpr, s: step * dpr * 1.15, c: g ? "#31ee33" : (Math.random() < .25 ? "#b9c6ff" : "#ffffff"), on: false,
          vx: (200 + Math.random() * 900) * dpr, vy: up * (180 + Math.random() * 700 + Math.abs(Y - cyp) * 3) * dpr,
          life: 1, d: .45 + Math.random() * .6 });
      }
    };
    const cv = $(".in-warp", introEl), cx = cv.getContext("2d");
    let W, H, dpr, raf, warp = .2, done = false;
    const size = () => { dpr = Math.min(2, devicePixelRatio || 1); W = cv.width = innerWidth * dpr; H = cv.height = innerHeight * dpr; };
    size(); addEventListener("resize", size);
    const N = innerWidth < 700 ? 150 : 300;
    const cols = ["255,255,255", "170,188,255", "120,140,255", "190,150,255", "120,255,140"];
    const mk = s => ({ x: (Math.random() - .5) * 2.2, y: (Math.random() - .5) * 2.2, z: s ? .15 + Math.random() * .85 : 1, pz: 1, c: cols[Math.random() < .72 ? (Math.random() * 3 | 0) : 3 + (Math.random() * 2 | 0)] });
    const stars = Array.from({ length: N }, () => mk(true));
    stars.forEach(st => st.tw = Math.random() * 6.28);
    let mx = 0, my = 0, tmx = 0, tmy = 0;
    const onMove = e => { tmx = (e.clientX / innerWidth - .5) * 2; tmy = (e.clientY / innerHeight - .5) * 2; };
    addEventListener("pointermove", onMove);
    const sparks = [];
    const burst = () => {
      const r = $(".in-mark", introEl).getBoundingClientRect();
      for (let i = 0; i < (innerWidth < 700 ? 70 : 140); i++) {
        const edge = Math.random() * 4 | 0;
        const x = (edge === 1 ? r.right : edge === 3 ? r.left : r.left + Math.random() * r.width) * dpr;
        const y = (edge === 0 ? r.top : edge === 2 ? r.bottom : r.top + Math.random() * r.height) * dpr;
        const cxp = (r.left + r.width / 2) * dpr, cyp = (r.top + r.height / 2) * dpr;
        const a = Math.atan2(y - cyp, x - cxp) + (Math.random() - .5) * .6, v = (120 + Math.random() * 420) * dpr;
        sparks.push({ x, y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, life: 1, d: .6 + Math.random() * .7, c: Math.random() < .25 ? "49,238,51" : Math.random() < .5 ? "170,188,255" : "255,255,255" });
      }
    };
    stars.forEach(st => st.pz = st.z);
    let lt = performance.now();
    const draw = t => {
      const dt = Math.min(.05, (t - lt) / 1000); lt = t;
      cx.clearRect(0, 0, W, H);
      mx += (tmx - mx) * Math.min(1, dt * 3); my += (tmy - my) * Math.min(1, dt * 3);
      const f = Math.min(W, H) * .5, ox = W / 2 - mx * 40 * dpr, oy = H / 2 - my * 30 * dpr;
      cx.lineCap = "round";
      for (const st of stars) {
        st.pz = st.z; st.z -= dt * warp * .5;
        if (st.z <= .03) { Object.assign(st, mk(false)); continue; }
        const sx = ox + st.x / st.z * f, sy = oy + st.y / st.z * f;
        const px = ox + st.x / st.pz * f, py = oy + st.y / st.pz * f;
        if (sx < -60 || sx > W + 60 || sy < -60 || sy > H + 60) { Object.assign(st, mk(false)); continue; }
        st.tw += dt * 4;
        const tw = warp < .6 ? .55 + .45 * Math.sin(st.tw) : 1;
        cx.strokeStyle = `rgba(${st.c},${Math.min(1, (1 - st.z) * 1.5) * tw})`;
        cx.lineWidth = Math.max(.6, (1 - st.z) * 2.4) * dpr;
        cx.beginPath(); cx.moveTo(px, py); cx.lineTo(sx + .1, sy + .1); cx.stroke();
      }
      for (let i = sparks.length - 1; i >= 0; i--) {
        const p = sparks[i];
        p.life -= dt / p.d; if (p.life <= 0) { sparks.splice(i, 1); continue; }
        const px = p.x, py = p.y;
        p.vx *= 1 - dt * 2.2; p.vy *= 1 - dt * 2.2; p.x += p.vx * dt; p.y += p.vy * dt;
        cx.strokeStyle = `rgba(${p.c},${p.life})`; cx.lineWidth = 1.6 * dpr * p.life + .4;
        cx.beginPath(); cx.moveTo(px, py); cx.lineTo(p.x, p.y); cx.stroke();
      }
      let bx = -1;
      if (cutting) {
        bx = blade.getBoundingClientRect().right * dpr;
        if (rasterCv && cutRect && bx < (cutRect.right + 4) * dpr) {
          cx.save(); cx.beginPath(); cx.rect(Math.max(bx, cutRect.left * dpr), 0, W, H); cx.clip();
          cx.shadowColor = "rgba(64,94,227,.6)"; cx.shadowBlur = 18 * dpr;
          cx.drawImage(rasterCv, cutRect.left * dpr, cutRect.top * dpr, cutRect.width * dpr, cutRect.height * dpr);
          cx.restore();
        }
      }
      for (let i = shards.length - 1; i >= 0; i--) {
        const p = shards[i];
        if (!p.on && p.x <= bx) p.on = true;
        if (!p.on) continue;
        {
          p.life -= dt / p.d; if (p.life <= 0) { shards.splice(i, 1); continue; }
          p.vx *= 1 - dt * 1.2; p.vy *= 1 - dt * 1.2; p.x += p.vx * dt; p.y += p.vy * dt;
        }
        const sz = p.s * (.35 + .65 * p.life);
        cx.globalAlpha = p.life; cx.fillStyle = p.c;
        cx.fillRect(p.x, p.y, sz, sz);
      }
      cx.globalAlpha = 1;
      if (!done) raf = requestAnimationFrame(draw);
    };
    raf = requestAnimationFrame(draw);

    const OUT = reduce ? 500 : 2250, OPEN = reduce ? 40 : 520, END = reduce ? 300 : 1250;
    introEl.style.setProperty("--cut", CUT + "ms");
    const t0 = performance.now();
    const ramp = t => { if (done) return; const p = Math.min(1, (t - t0) / OUT); warp = .08 + Math.pow(p, 3) * 2.2; if (p < 1) requestAnimationFrame(ramp); };
    requestAnimationFrame(() => requestAnimationFrame(() => {
      introEl.classList.add("s1");
      requestAnimationFrame(ramp);
      if (!reduce) setTimeout(burst, 1180);
      setTimeout(() => {
        if (!reduce) shatter();
        introEl.classList.add("s-cut");
        setTimeout(() => { warp = reduce ? .2 : 9; }, CUT * .5);
        setTimeout(() => {
          introEl.classList.add("s-open"); doc.classList.add("intro-open");
          dispatchEvent(new Event("intro:open"));
          setTimeout(() => {
            done = true; cancelAnimationFrame(raf); removeEventListener("pointermove", onMove);
            doc.classList.remove("intro-on"); introEl.classList.add("gone");
            setTimeout(() => { introEl.remove(); doc.classList.remove("intro-open"); }, 1500);
          }, END);
        }, OPEN);
      }, OUT);
    }));
  }
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
  }), { threshold: .12, rootMargin: "0px 0px -6% 0px" });
  $$(".rv,.pop,.split,.words,.hint,.tag").filter(el => !el.closest(".hero,.a-hero")).forEach(el => io.observe(el));
  setTimeout(() => $$(".rv,.pop,.split,.words,.hint,.tag").forEach(el => el.classList.add("in")), 9000);

  /* ---------- statement chips: staggered shine ---------- */
  $$(".chip").forEach((c, k) => {
    c.style.setProperty("--sh", (k * .32) + "s");
    if (!$(".txt", c)) { const t = document.createElement("span"); t.className = "txt"; t.textContent = c.textContent; c.textContent = ""; c.appendChild(t); }
  });

  /* ---------- the wave: videos travel along a drawn curve while the page scrolls ----------
     They come in small, grow at the crest in the middle, and leave small again.
     The first time the section shows, they ride in one after another along the same curve.
     Scroll, sideways swipe and a slow drift all move it. */
  function helix(track, cards, load, save) {
    const stage = $(".hx-stage", track), section = track.closest("section");
    const items = cards.map(el => {
      const dim = document.createElement("i"); dim.className = "hx-dim"; $(".wk-media", el).appendChild(dim);
      return { el, dim, v: $("video", el), c: 0, on: null };
    });

    /* the curve, left to right: x, y as shares of the stage */
    const P = [[-.15, .82], [0, .80], [.07, .798], [.13, .78], [.2, .75], [.25, .70], [.3, .625], [.36, .54], [.42, .468], [.47, .443], [.52, .443],
      [.57, .455], [.62, .475], [.68, .53], [.74, .578], [.8, .595], [.85, .58], [.9, .535], [.95, .46], [1, .38], [1.15, .2]];
    const N = 260, LUT = new Float32Array(N + 1);
    for (let k = 0; k <= N; k++) {
      const x = -.15 + 1.3 * k / N;
      let i = 1; while (i < P.length - 2 && P[i + 1][0] < x) i++;
      const a = P[i - 1], b = P[i], c = P[i + 1], d = P[i + 2] || c, h = c[0] - b[0], t = Math.max(0, Math.min(1, (x - b[0]) / h));
      const m0 = (c[1] - a[1]) / (c[0] - a[0]) * h, m1 = (d[1] - b[1]) / ((d[0] - b[0]) || 1) * h, t2 = t * t, t3 = t2 * t;
      LUT[k] = (2 * t3 - 3 * t2 + 1) * b[1] + (t3 - 2 * t2 + t) * m0 + (-2 * t3 + 3 * t2) * c[1] + (t3 - t2) * m1;
    }
    for (let r = 0; r < 6; r++) for (let k = 1; k < N; k++) LUT[k] = (LUT[k - 1] + 2 * LUT[k] + LUT[k + 1]) / 4;
    const curve = n => { const f = Math.max(0, Math.min(N, (n + .15) / 1.3 * N)), k = Math.min(N - 1, f | 0); return LUT[k] + (LUT[k + 1] - LUT[k]) * (f - k); };

    const all = document.createElement("button"); all.type = "button"; all.className = "hx-all";
    stage.appendChild(all);

    let W = 0, H = 0, cw = 0, total = 1, mid = .443, amp = 1, small = false, cur = null, drift = 0, seen = false, on = false, hover = false, last = 0, raf = 0;
    const MIN = .34, A = 1.3;
    let born = 0;   /* seconds since the entrance began, 0 = not yet */
    const out = t => 1 - Math.pow(1 - t, 4);
    const layout = () => {
      if (!on) return;
      W = stage.clientWidth; H = stage.clientHeight; small = W < 761;
      const ch = small ? Math.min(H * .56, W * .62 * 16 / 9) : Math.min(H * .64, W * (W < 1100 ? .4 : .3) * 16 / 9);
      cw = ch * 9 / 16; amp = small ? .42 : W < 1100 ? .75 : 1; mid = small ? .56 : .5;
      let x = 0;
      items.forEach(o => { o.w = cw; o.h = ch; o.el.style.width = cw + "px"; o.c = x; x += 1.27; });
      total = x;
      track.style.height = Math.round(H + items.length * H * (small ? .26 : .3)) + "px";
    };
    const yAt = n => (mid + (curve(AR ? 1 - n : n) - .443) * amp) * H;
    const X = d => cw * (MIN * d + (1 - MIN) * A * Math.atan(d / A));
    const wrap = d => { d %= total; if (d > total / 2) d -= total; if (d < -total / 2) d += total; return d; };

    const frame = now => {
      raf = 0; if (!on || !seen) return;
      const dt = Math.min(.05, (now - last) / 1000 || 0); last = now;
      const locked = doc.classList.contains("vbox-lock");
      const r = track.getBoundingClientRect(), p = Math.max(0, Math.min(1, -r.top / Math.max(1, r.height - H)));
      if (!hover && !locked) drift += dt * .07;
      if (r.top < H * .45) born += dt;
      /* each video lingers a little at the crest before the next one takes over */
      const q = (p * (total - 1.27) + drift) / 1.27, goal = (q - (small ? .9 : .6) * Math.sin(q * Math.PI * 2) / (Math.PI * 2)) * 1.27;
      cur = cur === null ? goal : cur + (goal - cur) * (1 - Math.exp(-dt * 7));
      const dir = AR ? -1 : 1, reach = small ? 1.7 : 3.1;
      items.forEach((o, i) => {
        const at = wrap(o.c - cur);
        /* entrance: every card starts beyond the far end and slides along the curve to its place, the leading one first */
        const e = reduce || born > 4 ? 1 : out(Math.max(0, Math.min(1, (born - .1 - (at / total + .5) * 1.1) / 1.7)));
        const d = at + (1 - e) * (total / 2 + 3 - at * .35), ad = Math.abs(d), x = X(d) * dir, n = .5 + x / W;
        const far = n < -.2 || n > 1.2 || e === 0;
        if (far) { if (!o.hid) { o.hid = true; o.el.style.visibility = "hidden"; } return; }
        const s = MIN + (1 - MIN) / (1 + (d / A) * (d / A));
        const y = yAt(n) + Math.sin(now / 1500 + i * 1.7) * 5 * s;
        const slope = Math.atan2(yAt(n + .02) - yAt(n - .02), .04 * W) * 180 / Math.PI;
        const edge = Math.min(1, ad / 1.1);
        o.el.style.transform = `translate3d(${(W / 2 + x - o.w / 2).toFixed(1)}px,${(y - o.h / 2).toFixed(1)}px,0) scale(${s.toFixed(4)}) rotateZ(${(slope * .32 * edge).toFixed(2)}deg) rotateY(${(-dir * Math.max(-1, Math.min(1, d / 3)) * 34).toFixed(2)}deg)`;
        o.el.style.zIndex = 100 - Math.round(ad * 10);
        o.dim.style.opacity = Math.min(.55, Math.max(0, ad - .5) * .2).toFixed(3);
        o.el.style.opacity = Math.max(0, Math.min(1, (total / 2 - Math.abs(at)) * 1.6, e * 3)).toFixed(3);
        const want = !locked && !save && Math.abs(at) < reach ? "play" : "still";
        if (o.hid !== false) { o.hid = false; o.el.style.visibility = ""; }
        if (o.on !== want) {
          o.on = want;
          if (want === "play") { load(o.v); o.v.play().then(() => o.el.classList.add("playing")).catch(() => {}); }
          else { o.v.pause(); o.el.classList.remove("playing"); }
        }
      });
      raf = requestAnimationFrame(frame);
    };
    const wake = () => { if (on && seen && !raf) { last = performance.now(); raf = requestAnimationFrame(frame); } };

    const set = v => {
      on = v; section.classList.toggle("hx", v);
      all.textContent = v ? (AR ? "عرض الكل" : "Show all") : (AR ? "رجوع للموجة" : "Back to the wave");
      if (v) { layout(); wake(); }
      else {
        track.style.height = "";
        items.forEach(o => { o.on = null; o.hid = null; o.el.removeAttribute("style"); o.dim.removeAttribute("style"); o.v.pause(); o.el.classList.remove("playing"); });
      }
    };
    cards.forEach(c => c.classList.remove("rv"));
    all.addEventListener("click", () => { set(!on); section.scrollIntoView({ behavior: "instant", block: "start" }); });
    new IntersectionObserver(es => {
      seen = es[0].isIntersecting;
      if (!seen) items.forEach(o => { if (o.on === "play") { o.v.pause(); o.on = null; } });
      wake();
    }).observe(track);
    if (!save) {   /* get the previews ready, one by one, before the section arrives */
      const near = new IntersectionObserver(es => {
        if (!es[0].isIntersecting) return; near.disconnect();
        const order = items.slice().sort((a, b) => Math.abs(wrap(a.c)) - Math.abs(wrap(b.c))); let i = 0;
        const next = () => { const o = order[i++]; if (!o) return; let done = false; const go = () => { if (!done) { done = true; next(); } };
          o.v.preload = "auto"; o.v.addEventListener("canplay", go, { once: true }); setTimeout(go, 1500); load(o.v); };
        next(); next();
      }, { rootMargin: "150% 0px" });
      near.observe(track);
    }
    if (!save) {   /* the "show all" grid also plays what is on screen */
      const gio = new IntersectionObserver(es => es.forEach(e => {
        if (on) return; const v = $("video", e.target);
        if (e.isIntersecting) { load(v); v.play().then(() => e.target.classList.add("playing")).catch(() => {}); } else { v.pause(); e.target.classList.remove("playing"); }
      }), { threshold: .5 });
      cards.forEach(c => gio.observe(c));
    }
    if (matchMedia("(hover:hover)").matches) cards.forEach(c => { c.addEventListener("mouseenter", () => hover = true); c.addEventListener("mouseleave", () => hover = false); });
    /* keyboard: the focused video comes to the middle */
    cards.forEach(c => c.addEventListener("focus", () => { if (on && c.matches(":focus-visible") && !doc.classList.contains("vbox-lock")) { const o = items.find(q => q.el === c); drift += wrap(o.c - cur); } }));
    /* phones: a sideways swipe moves the wave too */
    let tx = 0, ty = 0, side = null;
    stage.addEventListener("touchstart", e => { tx = e.touches[0].clientX; ty = e.touches[0].clientY; side = null; }, { passive: true });
    stage.addEventListener("touchmove", e => {
      if (!on) return; const x = e.touches[0].clientX, dx = x - tx;
      if (side === null && Math.hypot(dx, e.touches[0].clientY - ty) > 8) side = Math.abs(dx) > Math.abs(e.touches[0].clientY - ty);
      if (side) { drift -= dx / cw * (AR ? -1 : 1); tx = x; }
    }, { passive: true });
    let rw = innerWidth;
    addEventListener("resize", () => { if (innerWidth !== rw || !small) { rw = innerWidth; layout(); wake(); } });
    set(true);
  }

  /* ---------- work videos: silent preview in view (larger screens), full player with sound on tap ---------- */
  const vids = $$(".wk.vid");
  if (vids.length) {
    const wide = matchMedia("(min-width: 761px)").matches;
    const save = navigator.connection && navigator.connection.saveData;
    const load = v => { if (!v.src) { v.src = v.dataset.src; } };
    const track = $(".hx-track");
    if (track && !reduce) helix(track, vids, load, save);
    else if (wide && !reduce && !save && "IntersectionObserver" in window) {
      const io = new IntersectionObserver(es => es.forEach(e => {
        const v = e.target.querySelector("video"), card = e.target;
        if (e.isIntersecting) { load(v); v.play().then(() => card.classList.add("playing")).catch(() => {}); }
        else { v.pause(); card.classList.remove("playing"); }
      }), { threshold: 0.55 });
      vids.forEach(c => io.observe(c));
    }
    const box = document.createElement("div");
    box.className = "vbox"; box.setAttribute("role", "dialog"); box.setAttribute("aria-modal", "true");
    box.innerHTML = `<button class="vbox-x" type="button" aria-label="${AR ? "إغلاق الفيديو" : "Close video"}"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg></button><div class="vbox-in"><video controls playsinline></video></div>`;
    document.body.appendChild(box);
    const bv = box.querySelector("video"), x = box.querySelector(".vbox-x");
    let last = null;
    const close = () => { box.classList.remove("open"); doc.classList.remove("vbox-lock"); bv.pause(); bv.removeAttribute("src"); bv.load(); if (last) last.focus(); };
    vids.forEach(c => c.addEventListener("click", () => {
      last = c;
      vids.forEach(o => { const v = o.querySelector("video"); if (!v.paused) v.pause(); o.classList.remove("playing"); });
      bv.src = c.dataset.video; bv.muted = false; 
      box.setAttribute("aria-label", c.dataset.title || "");
      box.classList.add("open"); doc.classList.add("vbox-lock");
      bv.play().catch(() => {}); x.focus();
    }));
    x.addEventListener("click", close);
    box.addEventListener("click", e => { if (e.target === box) close(); });
    addEventListener("keydown", e => { if (e.key === "Escape" && box.classList.contains("open")) close(); });
  }

  /* ---------- design work: fan of panels ---------- */
  $$(".dz-fan").forEach(fan => {
    const ps = $$(".dzp", fan), canHover = matchMedia("(hover:hover)").matches;
    let cur = 0, touched = false, seen = false, timer = 0;
    const open = i => { cur = i; ps.forEach((p, k) => p.classList.toggle("open", k === i)); };
    ps.forEach((p, i) => {
      if (canHover) p.addEventListener("mouseenter", () => { touched = true; open(i); });
      p.addEventListener("focus", () => { if (p.matches(":focus-visible")) { touched = true; open(i); } });
      /* touch: the first tap opens the panel, the second one goes to the project */
      p.addEventListener("click", e => { if (!p.classList.contains("open")) { e.preventDefault(); touched = true; open(i); } });
    });
    fan.addEventListener("mouseleave", () => { touched = false; });
    const io = new IntersectionObserver(es => {
      seen = es[0].isIntersecting;
      if (seen) fan.classList.add("in");
      clearInterval(timer);
      /* until someone touches it, it walks through the projects by itself */
      if (seen && !reduce) timer = setInterval(() => { if (!touched && !document.hidden) open((cur + 1) % ps.length); }, 3200);
    }, { threshold: .25 });
    io.observe(fan);
  });

  /* ---------- typewriter (type 90ms, delete 55ms, pause 950ms) ---------- */
  $$("[data-type]").forEach(el => {
    const words = el.dataset.type.split("|");
    el.setAttribute("aria-label", words.join(", "));
    if (reduce) { el.textContent = words[0]; return; }
    if (AR) {
      /* Arabic: letters must stay joined, so phrases swap word by word with a soft blur instead of being typed */
      const paint = k => { el.innerHTML = words[k].split(" ").map((t, i) => `<span class="tw" style="--i:${i}">${t}</span>`).join(" "); };
      const fit = () => {
        el.style.minHeight = "";
        let h = 0; words.forEach((_, k) => { paint(k); h = Math.max(h, el.offsetHeight); });
        el.style.minHeight = h + "px"; paint(cur);
        el.classList.add("tw-in");
      };
      let cur = 0;
      fit(); addEventListener("resize", fit);
      if (document.fonts) document.fonts.ready.then(fit);
      const swap = () => {
        el.classList.add("tw-out");
        setTimeout(() => {
          cur = (cur + 1) % words.length; paint(cur);
          el.classList.remove("tw-out", "tw-in"); void el.offsetWidth; el.classList.add("tw-in");
          setTimeout(swap, 3400);
        }, 650);
      };
      if (hasIntro) addEventListener("intro:open", () => setTimeout(swap, 3000), { once: true }); else setTimeout(swap, 3000);
      return;
    }
    let w = 0, i = words[0].length, dir = -1;
    const tick = () => {
      const word = words[w];
      i += dir; el.textContent = word.slice(0, i) || "\u200b";
      let wait = dir > 0 ? 90 : 55;
      if (dir > 0 && i >= word.length) { dir = -1; wait = 1600; }
      else if (dir < 0 && i <= 0) { dir = 1; w = (w + 1) % words.length; wait = 380; }
      setTimeout(tick, wait);
    };
    if (hasIntro) addEventListener("intro:open", () => setTimeout(tick, 2200), { once: true }); else setTimeout(tick, 2200);
  });

  /* ---------- programs ticker: 40px/s, half speed on hover ---------- */
  const APPS = [
    ["higgsfield", "Higgsfield", "For AI video, UGC-style ads and cinematic camera moves"],
    ["flow", "Google Flow", "For generating cinematic AI video shots with Veo"],
    ["magnific", "Magnific", "All-in-one AI studio for image and video generation, editing and upscaling"],
    ["premiere", "Adobe Premiere Pro", "For editing ads, cutting, sound and final export"],
    ["aftereffects", "Adobe After Effects", "For motion graphics and animated content"],
    ["photoshop", "Adobe Photoshop", "For visual design, image editing, and mockups"],
    ["illustrator", "Adobe Illustrator", "For logo design, icons, and vector illustrations"],
    ["indesign", "Adobe InDesign", "Used for layout and print design"],
    ["word", "Microsoft Word", "Used for document writing and formatting"],
    ["powerpoint", "Microsoft PowerPoint", "Used for presentation design and slideshows"]
  ];
  const PLATFORMS = {
    facebook: ["Facebook", "Pages, posts and paid campaigns", "الصفحات والبوستات والحملات الممولة", '<path d="M15 3h-2.5A4.5 4.5 0 0 0 8 7.5V10H5.5v3.5H8V21h3.6v-7.5h2.9l.6-3.5h-3.5V7.8c0-.8.5-1.3 1.3-1.3H15z"/>'],
    instagram: ["Instagram", "Posts, stories, reels and ads", "بوستات وستوريز وريلز وإعلانات", '<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="16.8" cy="7.2" r=".6"/>']
  };
  const APPS_AR = {
    higgsfield: "لفيديوهات الذكاء الاصطناعي وإعلانات UGC وحركات الكاميرا السينمائية",
    flow: "لتوليد لقطات فيديو سينمائية بالذكاء الاصطناعي باستخدام Veo",
    magnific: "استوديو متكامل لتوليد الصور والفيديو بالذكاء الاصطناعي وتعديلها وتكبيرها",
    premiere: "لمونتاج الإعلانات والقص والصوت والتصدير النهائي",
    aftereffects: "للموشن جرافيك والمحتوى المتحرك",
    photoshop: "للتصميم وتعديل الصور والموك أب",
    illustrator: "لتصميم الشعارات والأيقونات والرسومات",
    indesign: "لتنسيق الصفحات وتصميم المطبوعات",
    word: "لكتابة المستندات وتنسيقها",
    powerpoint: "لتصميم العروض التقديمية"
  };
  if (AR) APPS.forEach(a => { if (APPS_AR[a[0]]) a[2] = APPS_AR[a[0]]; });
  const APP_SETS = {
    ai: ["higgsfield", "magnific", "flow", "premiere", "aftereffects"],
    design: ["photoshop", "illustrator", "indesign", "aftereffects"],
    both: ["higgsfield", "photoshop", "magnific", "illustrator", "flow", "indesign", "premiere", "aftereffects"],
    video: ["premiere", "aftereffects", "photoshop"],
    social: ["facebook", "instagram", "photoshop", "illustrator", "premiere"],
    media: ["facebook", "instagram", "photoshop", "premiere"]
  };
  $$("[data-ticker]").forEach(box => {
    const track = $(".track", box);
    const own = (APP_SETS[box.dataset.ticker] || APPS.map(a => a[0])).map(k => {
      const p = PLATFORMS[k];
      return p ? [k, p[0], AR ? p[2] : p[1]] : APPS.find(a => a[0] === k);
    });
    const face = (k, n, hidden) => PLATFORMS[k]
      ? `<span class="glyph"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" ${hidden ? "" : `role="img" aria-label="${n}"`}>${PLATFORMS[k][3]}</svg></span>`
      : `<img src="${BASE}img/icon-${k}.png" alt="${hidden ? "" : n}" width="58" height="58" loading="lazy">`;
    /* short lists are repeated so one round is always wider than the strip */
    const list = Array.from({ length: Math.max(1, Math.ceil(9 / own.length)) }, () => own).flat();
    const one = (dup) => list.map(([k, n, d], i) => [k, n, d, dup || i >= own.length]).map(([k, n, d, hidden]) =>
      `<div class="app" ${hidden ? 'aria-hidden="true"' : 'tabindex="0"'}>${face(k, n, hidden)}<div class="tip"><strong>${n}</strong><span>${d}</span></div></div>`).join("");
    track.innerHTML = one(false) + one(true) + one(true);
    let x = 0, last = performance.now(), speed = 1, target = 1;
    box.addEventListener("mouseenter", () => target = .5);
    box.addEventListener("mouseleave", () => target = 1);
    const step = t => {
      const dt = Math.min(.05, (t - last) / 1000); last = t;
      speed += (target - speed) * Math.min(1, dt * 6);
      if (!reduce) {
        x -= 40 * speed * dt;
        const third = track.scrollWidth / 3;
        if (third && -x >= third) x += third;
        track.style.transform = `translate3d(${x.toFixed(2)}px,0,0)`;
      }
      requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  });

  /* ---------- counters ---------- */
  const cio = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return; cio.unobserve(e.target);
    const el = e.target, n = +el.dataset.count, suf = el.dataset.suffix || "";
    if (reduce) return;
    const t0 = performance.now(), dur = 1600;
    const f = t => {
      const p = clamp((t - t0) / dur, 0, 1), v = Math.round(n * (1 - Math.pow(1 - p, 3)));
      el.innerHTML = `${v}<em>${suf}</em>`;
      if (p < 1) requestAnimationFrame(f);
    };
    requestAnimationFrame(f);
  }), { threshold: .5 });
  $$("[data-count]").forEach(el => cio.observe(el));

  /* ---------- FAQ ---------- */
  $$(".faq").forEach(list => list.addEventListener("click", e => {
    const c = e.target.closest(".copy");
    if (c) {
      const orig = c.textContent, done = () => { c.textContent = L.copied; setTimeout(() => c.textContent = orig, 1300); };
      const sel = () => { const r = document.createRange(); r.selectNodeContents(c); const s = getSelection(); s.removeAllRanges(); s.addRange(r); };
      try { navigator.clipboard.writeText(c.dataset.copy).then(done, sel); } catch (_) { sel(); }
      return;
    }
    const b = e.target.closest(".q > button"); if (!b) return;
    const q = b.parentElement, open = q.classList.toggle("open");
    b.setAttribute("aria-expanded", open);
  }));

  /* ---------- scroll-linked: blur on exit at the top, steps rail ---------- */
  const sbEls = $$("[data-sb]"), rails = $$(".step .rail i");
  let ticking = false;
  const onScroll = () => {
    ticking = false;
    const vh = innerHeight, zone = Math.min(130, vh * .18);
    sbEls.forEach(el => {
      const r = el.getBoundingClientRect();
      if (r.bottom < -50 || r.top > vh) return;
      const t = clamp((zone - r.top) / zone, 0, 1);
      if (t > 0) { el.style.filter = `blur(${(t * 9).toFixed(2)}px)`; el.style.opacity = (1 - t * .85).toFixed(3); }
      else if (el.style.filter) { el.style.filter = ""; el.style.opacity = ""; }
    });
    rails.forEach(i => {
      const r = i.parentElement.getBoundingClientRect();
      i.style.setProperty("--p", clamp((vh * .55 - r.top) / r.height, 0, 1).toFixed(3));
    });
  };
  if (!reduce) { addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true }); onScroll(); }
  else rails.forEach(i => i.style.setProperty("--p", 1));

  /* ---------- background light (Framer "Particles" colours, drifting) ---------- */
  const PALETTES = {
    home: [[64, 94, 227, .9], [78, 8, 191, .85], [23, 135, 209, .35], [18, 82, 201, .7], [12, 176, 18, .3], [40, 30, 180, .6]],
    about: [[12, 176, 18, .62], [23, 135, 209, .55], [40, 110, 130, .6], [18, 82, 201, .7], [12, 150, 60, .45], [30, 70, 170, .55]],
    video: [[18, 82, 201, .85], [64, 94, 227, .8], [78, 8, 191, .55], [23, 135, 209, .6], [30, 50, 160, .7], [40, 60, 200, .6]]
  };
  const cv = $(".stage canvas");
  if (cv) {
    const g = cv.getContext("2d"), pal = PALETTES[document.body.dataset.palette] || PALETTES.home, S = 1 / 6;
    let W = 0, H = 0;
    const fit = () => { W = Math.max(1, Math.round(innerWidth * S)); H = Math.max(1, Math.round(innerHeight * S)); cv.width = W; cv.height = H; };
    fit(); addEventListener("resize", fit);
    const blobs = pal.map((c, k) => ({
      c, px: .5 + (Math.random() - .5) * .5, py: .5 + (Math.random() - .5) * .45,
      ax: .14 + Math.random() * .16, ay: .1 + Math.random() * .14,
      fx: (.035 + Math.random() * .04) * (k % 2 ? 1 : -1), fy: .03 + Math.random() * .04,
      ph: Math.random() * 6.28, r: .26 + Math.random() * .16
    }));
    let last = 0;
    const draw = t => {
      if (t - last > 33 || !last) {
        last = t; const s = t / 1000;
        g.globalCompositeOperation = "source-over";
        g.fillStyle = "rgb(12,12,12)"; g.fillRect(0, 0, W, H);
        g.globalCompositeOperation = "lighter";
        const m = Math.max(W, H);
        blobs.forEach(b => {
          const x = (b.px + Math.sin(s * b.fx * 6.28 + b.ph) * b.ax) * W;
          const y = (b.py + Math.cos(s * b.fy * 6.28 + b.ph * 1.3) * b.ay) * H;
          const r = b.r * m * (1 + .08 * Math.sin(s * .3 + b.ph));
          const gr = g.createRadialGradient(x, y, 0, x, y, r);
          const [R, G, B, A] = b.c;
          gr.addColorStop(0, `rgba(${R},${G},${B},${A * .5})`);
          gr.addColorStop(.4, `rgba(${R},${G},${B},${A * .24})`);
          gr.addColorStop(1, `rgba(${R},${G},${B},0)`);
          g.fillStyle = gr; g.fillRect(0, 0, W, H);
        });
      }
      if (!reduce) requestAnimationFrame(draw);
    };
    requestAnimationFrame(draw);
  }

  /* ---------- shooting stars (travel 780 x 325, Framer loop timings) ---------- */
  const starBox = $(".stars");
  if (starBox && !reduce) {
    const cfg = [[1, 6, 5.4, 18, 4], [2, 6, 4.5, 33, 13], [.6, 7, 1.7, 12, 26], [3.4, 6.5, 3.2, 44, 2], [4.8, 7, 2.6, 26, 34]];
    const ang = Math.atan2(325, 780) * 180 / Math.PI;
    cfg.forEach(([wait, dur, rep, left, top]) => {
      const st = document.createElement("i");
      st.className = "star"; st.style.left = left + "%"; st.style.top = top + "%";
      starBox.appendChild(st);
      const sc = .5 + Math.random() * .4;
      const run = () => {
        const a = st.animate([
          { opacity: 0, transform: `translate(0,0) rotate(${ang}deg) scaleX(${sc})` },
          { opacity: 1, offset: .2 },
          { opacity: .9, offset: .6 },
          { opacity: 0, transform: `translate(780px,325px) rotate(${ang}deg) scaleX(1)` }
        ], { duration: dur * 1000, easing: "cubic-bezier(.12,.23,.5,1)", fill: "both" });
        a.onfinish = () => setTimeout(run, rep * 1000);
      };
      setTimeout(run, wait * 1000);
    });
  }

  /* ---------- contact card: flowing white ribbons (WebGL) ---------- */
  $$(".cta canvas").forEach(cvs => {
    const gl = cvs.getContext("webgl", { premultipliedAlpha: false, antialias: false });
    if (!gl) { cvs.remove(); return; }
    const vs = "attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}";
    const fs = `precision highp float;uniform vec2 r;uniform float t;
float h1(float x){return fract(sin(x*127.1)*43758.5453);}
float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n1(float x){float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(h1(i),h1(i+1.),f);}
float fb(float x){float v=0.,a=.5;for(int i=0;i<3;i++){v+=a*n1(x);x=x*2.03+1.7;a*=.5;}return v;}
float ctr(float x,float sd,float s,float off){return (fb(x*.62+sd*7.1+s)-.45)*1.55+sin(x*1.55+sd*3.3+s*1.6)*.24+off;}
float ribbon(vec2 p,float sd,float s,float off,float dir){
  float c=ctr(p.x,sd,s,off), c2=ctr(p.x+.01,sd,s,off), sl=(c2-c)/.01;
  float d=(p.y-c)/sqrt(1.+sl*sl), dd=d*dir;
  float along=fb(p.x*.75+sd*13.-s*.7);
  float w=mix(.04,.2,along);
  float mist=dd>0.?exp(-pow(dd/w,1.25)):exp(-dd*dd/.0004);
  mist*=smoothstep(.28,.7,along)*.95;
  mist+=exp(-abs(d)/.3)*.07*along;
  mist*=.72+.56*h2(floor(gl_FragCoord.xy)+.37);
  float core=exp(-d*d/.0000045)*smoothstep(.28,.62,fb(p.x*1.05+sd*5.+s*.5))*.95;
  return mist+core;
}
void main(){
  vec2 p=(gl_FragCoord.xy-.5*r)/r.y;
  float an=-.32; p=mat2(cos(an),-sin(an),sin(an),cos(an))*p;
  float s=t*.045;
  float v=ribbon(p,1.,s,-.42,1.)+ribbon(p,2.,s*1.15,.06,-1.)+ribbon(p,3.,s*.9,.47,1.);
  gl_FragColor=vec4(vec3(clamp(v,0.,1.)),1.);
}`;
    const sh = (type, src) => { const o = gl.createShader(type); gl.shaderSource(o, src); gl.compileShader(o); return o; };
    const pr = gl.createProgram();
    gl.attachShader(pr, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, fs)); gl.linkProgram(pr);
    if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) { cvs.remove(); return; }
    gl.useProgram(pr);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    const lp = gl.getAttribLocation(pr, "p"); gl.enableVertexAttribArray(lp); gl.vertexAttribPointer(lp, 2, gl.FLOAT, false, 0, 0);
    const ur = gl.getUniformLocation(pr, "r"), ut = gl.getUniformLocation(pr, "t");
    const fitGL = () => { const d = Math.min(devicePixelRatio || 1, 2); cvs.width = Math.round(cvs.clientWidth * d); cvs.height = Math.round(cvs.clientHeight * d); gl.viewport(0, 0, cvs.width, cvs.height); };
    fitGL(); addEventListener("resize", fitGL);
    let visible = false;
    new IntersectionObserver(es => { visible = es[0].isIntersecting; if (visible) cvs.classList.add("on"); }).observe(cvs);
    const t0 = performance.now() - 20000;
    const frame = now => {
      if (visible || reduce) { gl.uniform2f(ur, cvs.width, cvs.height); gl.uniform1f(ut, (now - t0) / 1000); gl.drawArrays(gl.TRIANGLES, 0, 3); }
      if (!reduce) requestAnimationFrame(frame);
    };
    requestAnimationFrame(frame);
  });

  /* ---------- light that follows the cursor ---------- */
  const orb = $(".orb");
  if (orb && matchMedia("(hover:hover) and (pointer:fine)").matches) {
    let mx = -100, my = -100, ox = -100, oy = -100, live = false;
    addEventListener("pointermove", e => {
      mx = e.clientX; my = e.clientY;
      if (!live) { ox = mx; oy = my; live = true; orb.classList.add("on"); }
      orb.classList.toggle("big", !!e.target.closest("a,button,.app,.q"));
    }, { passive: true });
    document.addEventListener("pointerleave", () => orb.classList.remove("on"));
    document.addEventListener("pointerenter", () => { if (live) orb.classList.add("on"); });
    const follow = () => {
      const k = reduce ? 1 : .32;
      ox += (mx - ox) * k; oy += (my - oy) * k;
      orb.style.transform = `translate3d(${ox.toFixed(1)}px,${oy.toFixed(1)}px,0)`;
      requestAnimationFrame(follow);
    };
    requestAnimationFrame(follow);
  } else if (orb) orb.hidden = true;

  /* ---------- CV overlay ---------- */
  const cvBox = $("#cv");
  if (cvBox) {
    let lastFocus = null;
    const panel = $(".cv-panel", cvBox);
    const openCV = () => {
      if (!cvBox.hidden) return;
      lastFocus = document.activeElement;
      cvBox.hidden = false; cvBox.scrollTop = 0;
      doc.classList.add("cv-lock");
      requestAnimationFrame(() => requestAnimationFrame(() => cvBox.classList.add("open")));
      setTimeout(() => panel.focus({ preventScroll: true }), 60);
    };
    const closeCV = () => {
      if (cvBox.hidden) return;
      cvBox.classList.remove("open");
      doc.classList.remove("cv-lock");
      setTimeout(() => { cvBox.hidden = true; }, reduce ? 0 : 420);
      if (location.hash === "#cv") history.replaceState(null, "", location.pathname + location.search);
      if (lastFocus) lastFocus.focus({ preventScroll: true });
    };
    $$("[data-cv]").forEach(b => b.addEventListener("click", openCV));
    $$("[data-cv-close]", cvBox).forEach(b => b.addEventListener("click", closeCV));
    cvBox.addEventListener("click", e => {
      const c = e.target.closest(".copy"); if (!c) return;
      const orig = c.textContent;
      try { navigator.clipboard.writeText(c.dataset.copy).then(() => { c.textContent = L.copied; setTimeout(() => c.textContent = orig, 1300); }, () => {}); } catch (_) {}
    });
    document.addEventListener("keydown", e => {
      if (cvBox.hidden) return;
      if (e.key === "Escape") closeCV();
      if (e.key === "Tab") {
        const f = $$("button,a[href]", cvBox).filter(el => el.offsetParent);
        if (!f.length) return;
        if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
        else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
      }
    });
    if (location.hash === "#cv") openCV();
    addEventListener("hashchange", () => { if (location.hash === "#cv") openCV(); });
  }

  /* ---------- nav shade on scroll, card spotlight, back to top ---------- */
  const navEl = $(".nav");
  if (navEl) { const sh = () => navEl.classList.toggle("scrolled", scrollY > 30); sh(); addEventListener("scroll", sh, { passive: true }); }
  $$(".card").forEach(c => c.addEventListener("pointermove", e => {
    const r = c.getBoundingClientRect();
    c.style.setProperty("--mx", (e.clientX - r.left) + "px"); c.style.setProperty("--my", (e.clientY - r.top) + "px");
  }));
  $$(".totop").forEach(b => b.addEventListener("click", () => scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" })));

  /* ---------- footer year ---------- */
  $$("[data-year]").forEach(el => el.textContent = new Date().getFullYear());

  /* ---------- private door: 5 taps on the © line, then the password, opens hub.html (its content is encrypted) ---------- */
  const legal = $(".end-pill .legal"), foot = $(".end-foot"), hub = $("#hub");
  if ((legal || hub) && window.crypto && crypto.subtle) {
    const BOX = "Eioj5Sfv429xConIDcqnnA==.Va4I0x7+lC8Khcu8.Ko2/h3IYS9vszyVC4r4eFRYq+d6tQcCMRTjGBS722fb441rcEsOU0Gcua7FbqOaG//ZlBMr8+kwwH1utPKK6dFjJS/jau6k700wvdheukHSm/fZ9TN51InGyuopDkrjsvaZP+LptVL+CFaKjjOTnwxxbv94V8ENMISpTHog6TxK2rcoM9sZK645WKdBevv4pUml8sM+wRtomOjczs058jjtqKv7Upuj48KPGwclgKYogWSgdF4iqgHFFm1adSLxVDv97P1DichSq4P27EEKsCPuydTwx9jbzMji/ElfL+BGz0UJV6RazTJ59aRRns371pRS4RDwFQt8Tu6qbFCJclsdVv4wVFiwC2S0qIpdr5VbtQuqGubqyAErDoQjSDidVUOj5xtg50tHrF+eJXf8du+ngL0OfRjVceBR9uYUFqeU950OAfdpkRT1vH1b28gBy2ou+e3bC8hsGranOvGzQoPXkP0oHGWJv8We4760RLRXfBoKnQo1qNJF7Gc14ddapcebBpjcNvoF4boT7jDvreXyxFL780zAL387yg387jPz2tb2NVp2xfw2z5pFwSawdsCvd8eVwIvofuHnWZZSVQ49aly/xXHPAxEMnsw8xyhzCx0mWTnBvM7gFaby46zJoAPhqmuU77pajw+ZesSYzNp3XvTPyI2j3FxvEx7I61++Jre1HQDnPcfXmuFXkvarOEKgHDQgZPe0pfOn6ST0+D7eK2RPokSEL0DLdfSjmRgIlkd8a5l4Bb0o4cq3Oj8AY12jd6SLoCZabANOAoazPJguo4kluvz/6rf9nH0m0jp7MQW/vML5gruwHCbXxLcAISPWK7ZD4XvNtiIdrqsJ1qCuvuKQHKiK4sFimDeDHOLFAYLruqcKDQVRfHmwltzYX32Igc7pZ83LJyM7Dle70BVcLW7Nbxl1jPMAA/HTXddC8NgJLfajW2dGowJQ0Q5bYJpaechYKcwG5mgrEgTsAYSXuZQL5yWsOSUWU+SSv/4jRnFBtYMGgpdcRH99fFe4I+o/YcrIflWCGKfAlN8WhLMVxPOtGfiTRvQbeAvqy/EXPn94NRX1Y4mBGVblWYg2wbHlGYEKhBXa/Wm2XzQgnioJ+eD4Cqak3omv1Tqx4m61PjtYn2ZA4UEQV55nN01rAH4cPg3zozR2niKQHvawTyl/7cdAa8M8OZIQwdd1P0DqnQ4buaOnM0/+iCwaTcni7CrX4trI75DxH6OCIEMPTQ7BVwtw+RKg2feKrAaD34ntQviizrvNx4/ffSG+/4VM5X1B+GrvYD+S8XlCAyzflUPiKNmBs/2ix9FSn4RSZCslyvWaX8voogEam0qibZ/u0Rs38l1h3xycR7QJ7YIU89EAnExe0NiThf5HeZxisaql3Kv6J9fQZ8c5iIR9Jr3zt1HwEtBZKc6cwgbJTUOWf1HfO1svllRCEdGsIV4PEuYxN7iX1QOX2zw7b7JFzmEjyoHTFL6znmhYpTIarLHQ6mFo79OnM42xYg6vEMQ7HSZRyGmUOYGxetbQA6HboQWAmxKndrd6mNtnxFKfHN/jTf0unYyuBoCpV53PvcA/Bircf/+iW7DWKkjCyjHAiI/tFwWFF6+pMs8LI4fTdXz4ZFTX8h4C+3+mhB6tpBztfo7Y5eKntpQx7/0k4+SRe+wj549vBpz+bS4hTce3/j4nXtmQRcXBLTjYms5qGWCWZhJzzLb6o3wlL7ebVxzYR";
    const raw = t => Uint8Array.from(atob(t), c => c.charCodeAt(0));
    const isAr = document.documentElement.lang === "ar";
    const read = () => { try { return localStorage.getItem("yh-k"); } catch (_) { return null; } };
    const save = v => { try { v ? localStorage.setItem("yh-k", v) : localStorage.removeItem("yh-k"); } catch (_) {} };
    const unlock = async word => {
      const [salt, iv, data] = BOX.split(".").map(raw);
      const base = await crypto.subtle.importKey("raw", new TextEncoder().encode(word), "PBKDF2", false, ["deriveKey"]);
      const key = await crypto.subtle.deriveKey({ name: "PBKDF2", salt, iterations: 600000, hash: "SHA-256" }, base, { name: "AES-GCM", length: 256 }, false, ["decrypt"]);
      return JSON.parse(new TextDecoder().decode(await crypto.subtle.decrypt({ name: "AES-GCM", iv }, key, data)));
    };
    const ask = (box, done, fail) => {
      const f = document.createElement("form"), i = document.createElement("input");
      f.className = "pin"; i.type = "password"; i.inputMode = "numeric"; i.autocomplete = "off"; i.dir = "ltr";
      i.setAttribute("aria-label", isAr ? "كلمة السر" : "Password");
      f.append(i); box.append(f); i.focus();
      f.addEventListener("submit", async e => {
        e.preventDefault();
        // Arabic keyboards type ١٢٣
        const word = i.value.trim().replace(/[٠-٩]/g, d => "٠١٢٣٤٥٦٧٨٩".indexOf(d));
        try { const d = await unlock(word); save(word); done(d, f); }
        catch (_) { i.value = ""; fail && fail(f); }
      });
    };
    if (hub) {
      const show = (d, f) => {
        if (f) f.remove();
        const L = isAr ? "ar" : "en", dir = isAr ? "/ar/" : "/";
        const h = document.createElement("h1"); h.textContent = d.ask[L];
        const g = document.createElement("div"); g.className = "hub-grid";
        d.list.forEach(([path, en, ar, tint, icon], n) => {
          const a = document.createElement("a"), t = document.createElement("span"), b = document.createElement("b"), s = document.createElement("small"), ic = document.createElement("i");
          a.href = dir + path; a.style.setProperty("--tint", tint); a.style.setProperty("--n", n);
          ic.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + icon + "</svg>";
          s.textContent = d.me[L]; b.textContent = isAr ? ar : en;
          t.append(s, b); a.append(ic, t); g.append(a);
        });
        hub.append(h, g);
      };
      const word = read(), open = () => ask(hub, show);
      word ? unlock(word).then(d => show(d), () => { save(""); open(); }) : open();
    }
    if (legal) {
      let taps = 0, last = 0;
      const go = () => { location.href = isAr ? "/ar/hub" : "/hub"; };
      legal.addEventListener("click", async e => {
        taps = e.timeStamp - last < 1500 ? taps + 1 : 1; last = e.timeStamp;
        if (taps < 5) return;
        taps = 0;
        const open = $(".pin", foot);
        if (open) { open.remove(); return; }
        const word = read();
        if (word) { try { await unlock(word); go(); return; } catch (_) { save(""); } }
        ask(foot, (d, f) => { f.remove(); go(); }, f => f.remove());
      });
    }
  }
})();
