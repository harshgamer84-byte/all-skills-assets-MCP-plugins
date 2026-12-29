/**
 * Mono Pop // Liquid Glass — 2D/3D Mixed-Media Vertical Shorts Engine (v1)
 * Resolution: 1080x1920 @ 24 fps (with 12 fps stepped paper boil on 2D cutout planes)
 *
 * Signature Capabilities:
 *   - 5 switchable monochrome + single micro-accent + radiating keyword palettes
 *   - True 4-Plane 3D Parallax Rig via withDepthPlane(c, cam, depthMul, fn):
 *       Z=0 (0.28x - 0.35x): Archival Swiss newsprint canvas, Ben-Day halftone fields, ink grid bars
 *       Z=1 (0.58x - 0.72x): Layered 2D torn/clean newspaper cutout cards, B&W halftone portraits, monumental typography
 *       Z=2 (1.00x):         Refractive 3D Liquid Glass UI cards + tactile 3D fuzzy Fuz Moji popping OVER card rims
 *       Z=3 (1.50x - 1.85x): Floating 3D crystal glass bubbles (live lens magnification), frosted bottom UI dock, safe-zone captions
 *   - Real deterministic Canvas Liquid Glass optics (no flaky CSS backdrop-filter):
 *       drawLiquidGlassCard() — live offscreen backdrop warp (1.07x body + 1.18x curved rim bevel + animated specular sheen)
 *       drawGlassBubble()     — 3D crystal orb optically magnifying newsprint text underneath (1.28x core + 1.45x rim)
 *   - Colorful, Slightly Radiating Power Keywords:
 *       drawRadiantKeyword()  — smooth multi-stop chromatic gradient + refined layered bloom aura pulsing with voice RMS
 *       drawShortsCaptions()  — frosted Liquid Glass caption pill at y=1450 where POWER_WORDS ignite in radiating color
 *   - Dual-Cadence Animation:
 *       12 fps subtle paper boil on 2D cutout layers + buttery 24 fps 3D camera, voice-RMS Fuz Moji bounce & glass glare
 *   - Transitions: 4-way motion-blurred whip-pans + expanding refractive Liquid Glass bubble wipe ("glass_wipe")
 */
(() => {
  const W = 1080;
  const H = 1920;
  const DUR = 60.0; // Match <div id="root" data-duration="...">

  // Switch palette ID per episode:
  // "swiss_cyan_prism" | "editorial_vermilion" | "acid_citrus_editorial" | "ultraviolet_archive" | "obsidian_glass_night"
  const ACTIVE_PALETTE_ID = "swiss_cyan_prism";

  const PALETTES = {
    swiss_cyan_prism: {
      mode: "light",
      paper: "#F4F2EC", paperCard: "#FAF8F3", paperWarm: "#EAE6DC",
      ink: "#0D0E12", charcoal: "#23262E", muted: "#6E727C",
      accent: "#00B8FF", accentSoft: "rgba(0, 184, 255, 0.22)",
      glassTint: "rgba(255, 255, 255, 0.26)", glassRim: "rgba(255, 255, 255, 0.90)",
      glassShadow: "rgba(13, 14, 18, 0.18)",
      radiantStops: ["#00D2FF", "#5B7CFA", "#FF4FD8"],
      radiantGlow: "rgba(0, 198, 255, 0.52)", radiantCore: "#FFFFFF"
    },
    editorial_vermilion: {
      mode: "light",
      paper: "#F5F0E6", paperCard: "#FBF8F1", paperWarm: "#E8E0D1",
      ink: "#101012", charcoal: "#262523", muted: "#726E67",
      accent: "#FF3B30", accentSoft: "rgba(255, 59, 48, 0.20)",
      glassTint: "rgba(255, 252, 248, 0.25)", glassRim: "rgba(255, 255, 255, 0.90)",
      glassShadow: "rgba(16, 16, 18, 0.20)",
      radiantStops: ["#FF3B30", "#FF8A00", "#FFD426"],
      radiantGlow: "rgba(255, 78, 42, 0.54)", radiantCore: "#FFF9EC"
    },
    acid_citrus_editorial: {
      mode: "light",
      paper: "#F6F6F2", paperCard: "#FFFFFF", paperWarm: "#E7E7E1",
      ink: "#0B0C0E", charcoal: "#202227", muted: "#6B6F76",
      accent: "#B8E600", accentSoft: "rgba(184, 230, 0, 0.25)",
      glassTint: "rgba(255, 255, 255, 0.28)", glassRim: "rgba(255, 255, 255, 0.92)",
      glassShadow: "rgba(11, 12, 14, 0.17)",
      radiantStops: ["#B8FF00", "#00E896", "#00D0FF"],
      radiantGlow: "rgba(110, 235, 70, 0.48)", radiantCore: "#F8FFF0"
    },
    ultraviolet_archive: {
      mode: "light",
      paper: "#EFEFF4", paperCard: "#F9F9FC", paperWarm: "#E1E2EA",
      ink: "#0C0B14", charcoal: "#232133", muted: "#6F6D80",
      accent: "#8B5CF6", accentSoft: "rgba(139, 92, 246, 0.22)",
      glassTint: "rgba(250, 248, 255, 0.26)", glassRim: "rgba(255, 255, 255, 0.92)",
      glassShadow: "rgba(12, 11, 20, 0.19)",
      radiantStops: ["#9333EA", "#EC4899", "#38BDF8"],
      radiantGlow: "rgba(168, 85, 247, 0.54)", radiantCore: "#FDF4FF"
    },
    obsidian_glass_night: {
      mode: "dark",
      paper: "#0E1015", paperCard: "#181B23", paperWarm: "#222631",
      ink: "#F4F2EC", charcoal: "#D2D5DD", muted: "#8B91A0",
      accent: "#10F5A6", accentSoft: "rgba(16, 245, 166, 0.24)",
      glassTint: "rgba(255, 255, 255, 0.11)", glassRim: "rgba(255, 255, 255, 0.65)",
      glassShadow: "rgba(0, 0, 0, 0.48)",
      radiantStops: ["#10F5A6", "#38BDF8", "#F472B6"],
      radiantGlow: "rgba(16, 245, 166, 0.58)", radiantCore: "#FFFFFF"
    }
  };
  const COL = PALETTES[ACTIVE_PALETTE_ID] || PALETTES.swiss_cyan_prism;
  const IS_DARK = COL.mode === "dark";

  const canvas = document.getElementById("stage");
  const ctx = canvas.getContext("2d");

  // Offscreen transition & live glass-refraction buffers
  const offA = document.createElement("canvas");
  offA.width = W; offA.height = H;
  const ctxA = offA.getContext("2d");

  const offB = document.createElement("canvas");
  offB.width = W; offB.height = H;
  const ctxB = offB.getContext("2d");

  const glassBuf = document.createElement("canvas");
  glassBuf.width = W; glassBuf.height = H;
  const glassCtx = glassBuf.getContext("2d");

  const shCanvas = document.createElement("canvas");
  shCanvas.width = 1024; shCanvas.height = 1024;
  const shCtx = shCanvas.getContext("2d");

  // Deterministic archival paper grain tile
  const grainCanvas = document.createElement("canvas");
  grainCanvas.width = 256; grainCanvas.height = 256;
  const gCtx = grainCanvas.getContext("2d");
  {
    const imgData = gCtx.createImageData(256, 256);
    let s = 2026;
    const nextRand = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
    for (let i = 0; i < imgData.data.length; i += 4) {
      const v = nextRand() > 0.5 ? 250 : 14;
      imgData.data[i] = v; imgData.data[i + 1] = v - 2; imgData.data[i + 2] = v - 5;
      imgData.data[i + 3] = Math.floor(nextRand() * 14);
    }
    gCtx.putImageData(imgData, 0, 0);
  }

  // Deterministic Swiss Ben-Day halftone dot pattern tile
  const halftoneCanvas = document.createElement("canvas");
  halftoneCanvas.width = 16; halftoneCanvas.height = 16;
  const htCtx = halftoneCanvas.getContext("2d");
  {
    htCtx.fillStyle = IS_DARK ? "rgba(244, 242, 236, 0.24)" : "rgba(13, 14, 18, 0.22)";
    htCtx.beginPath(); htCtx.arc(4, 4, 2.1, 0, Math.PI * 2); htCtx.fill();
    htCtx.beginPath(); htCtx.arc(12, 12, 2.1, 0, Math.PI * 2); htCtx.fill();
  }

  // =========================================================================
  // DETERMINISTIC MATH, EASING & DUAL-CADENCE TIMING
  // =========================================================================
  const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
  const lerp = (a, b, t) => a + (b - a) * t;
  const smoothstep = (e0, e1, x) => { const u = clamp((x - e0) / Math.max(1e-6, e1 - e0), 0, 1); return u * u * (3 - 2 * u); };
  const easeOutCubic = (x) => 1 - Math.pow(1 - clamp(x, 0, 1), 3);
  const easeOutExpo = (x) => { const u = clamp(x, 0, 1); return u >= 1 ? 1 : 1 - Math.pow(2, -10 * u); };
  const easeInCubic = (x) => Math.pow(clamp(x, 0, 1), 3);
  const easeInOutCubic = (x) => { const u = clamp(x, 0, 1); return u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; };
  const easeOutBack = (x) => { const u = clamp(x, 0, 1); const c1 = 1.68, c3 = c1 + 1; return 1 + c3 * Math.pow(u - 1, 3) + c1 * Math.pow(u - 1, 2); };

  function hash1(n) { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453123; return x - Math.floor(x); }
  // 12 fps stepped boil for 2D newspaper cutouts (contrasts with smooth 24 fps glass & 3D Fuz Moji)
  function boil12(t, salt = 0) { return (hash1(Math.floor(t * 12) * 19.7 + salt * 61.3) - 0.5) * 2.0; }

  // =========================================================================
  // TRUE 4-PLANE 3D PARALLAX CAMERA RIG
  // =========================================================================
  function withDepthPlane(c, cam, depthMul, drawFn) {
    const {
      zoom = 1.0, panX = 0, panY = 0, rotDeg = 0,
      shakeX = 0, shakeY = 0, pivotX = W * 0.5, pivotY = H * 0.5,
      blur = 0
    } = cam || {};
    const zPlane = Math.max(0.55, 1.0 + (zoom - 1.0) * depthMul);
    const tx = panX * depthMul;
    const ty = panY * depthMul;
    const rPlane = rotDeg * Math.min(1.15, 0.55 + 0.45 * depthMul);
    const sx = shakeX * Math.min(1.25, 0.5 + 0.5 * depthMul);
    const sy = shakeY * Math.min(1.25, 0.5 + 0.5 * depthMul);

    c.save();
    c.translate(pivotX + sx, pivotY + sy);
    if (rPlane) c.rotate((rPlane * Math.PI) / 180);
    c.scale(zPlane, zPlane);
    c.translate(-pivotX + tx, -pivotY + ty);
    if (blur > 0.25) c.filter = `blur(${blur.toFixed(1)}px)`;
    drawFn();
    if (blur > 0.25) c.filter = "none";
    c.restore();
  }

  function camPunchIn(lt, startT = 0, dur = 0.28, fromZ = 1.0, toZ = 1.20) {
    return lerp(fromZ, toZ, easeOutExpo(clamp((lt - startT) / dur, 0, 1)));
  }
  function camSnapOut(lt, startT = 0, dur = 0.42, fromZ = 1.24, toZ = 1.02) {
    return lerp(fromZ, toZ, easeOutExpo(clamp((lt - startT) / dur, 0, 1)));
  }
  function camImpactShake(lt, hitT, amp = 14, decay = 8.0, dur = 0.42) {
    const dt = lt - hitT;
    if (dt < 0 || dt > dur) return { sx: 0, sy: 0 };
    const a = amp * Math.exp(-dt * decay);
    return { sx: Math.sin(dt * 145) * a, sy: Math.cos(dt * 118) * a * 0.62 };
  }

  // =========================================================================
  // ASSET LOADER (Populate IMG_MANIFEST with B&W cutouts, portraits & Fuz Moji cast)
  // =========================================================================
  const IMG_MANIFEST = {
    // Example Mono Pop // Liquid Glass manifest:
    // bg_paper_spread: "assets/bg/bg_paper_spread.jpg",
    // clip_portrait_a: "assets/cutouts/clip_portrait_a.png",
    // clip_portrait_b: "assets/cutouts/clip_portrait_b.png",
    // moji_peek:       "assets/cutouts/moji_peek.png",
    // moji_shock:      "assets/cutouts/moji_shock.png",
    // moji_point:      "assets/cutouts/moji_point.png",
    // moji_smirk:      "assets/cutouts/moji_smirk.png"
  };

  const ASSETS = {};
  let WORDS = [];
  let VOICE_RMS = [];
  let READY = false;

  function loadImg(url) {
    return new Promise((resolve, reject) => {
      const im = new Image();
      im.onload = () => resolve(im);
      im.onerror = () => reject(new Error("Failed to load " + url));
      im.src = url;
    });
  }

  async function init() {
    const jobs = Object.entries(IMG_MANIFEST).map(([k, url]) =>
      loadImg(url).then((im) => { ASSETS[k] = im; })
    );
    jobs.push(fetch("assets/words.json").then((r) => r.json()).then((d) => { WORDS = d; }).catch(() => { WORDS = []; }));
    jobs.push(fetch("assets/voice_rms_24fps.json").then((r) => r.json()).then((d) => { VOICE_RMS = d; }).catch(() => { VOICE_RMS = []; }));
    if (document.fonts && document.fonts.ready) {
      jobs.push(document.fonts.ready);
      jobs.push(document.fonts.load('700 120px "MonoHeadline"').catch(() => {}));
      jobs.push(document.fonts.load('700 64px "MonoSwiss"').catch(() => {}));
      jobs.push(document.fonts.load('400 32px "MonoEditorial"').catch(() => {}));
    }
    await Promise.all(jobs);
    READY = true;
    renderAt(0);
  }

  const initPromise = init();
  window.__hf = window.__hf || {};
  window.__hf.buildReady = window.__hf.buildReady || {};
  window.__hf.buildReady["mono-pop-glass"] = initPromise;

  function voiceEnergy(t) {
    if (!VOICE_RMS.length) return 0.35 + 0.25 * Math.sin(t * 7.5);
    const f = clamp(t * 24, 0, VOICE_RMS.length - 1);
    const i0 = Math.floor(f);
    const i1 = Math.min(VOICE_RMS.length - 1, i0 + 1);
    return lerp(VOICE_RMS[i0], VOICE_RMS[i1], f - i0);
  }

  // =========================================================================
  // 2D SWISS NEWSPAPER CUTOUT & HALFTONE LAYER PRIMITIVES (Z=0 / Z=1)
  // =========================================================================
  function roundRectPath(c, x, y, w, h, r) {
    const rad = Math.min(r, w * 0.5, h * 0.5);
    c.beginPath();
    c.moveTo(x + rad, y);
    c.arcTo(x + w, y, x + w, y + h, rad);
    c.arcTo(x + w, y + h, x, y + h, rad);
    c.arcTo(x, y + h, x, y, rad);
    c.arcTo(x, y, x + w, y, rad);
    c.closePath();
  }

  function traceDeckledCardPath(c, x, y, w, h, opts = {}) {
    const { tornTop = false, tornBottom = false, seed = 1, amp = 7 } = opts;
    const steps = 28;
    c.beginPath();
    c.moveTo(x, y);
    if (tornTop) {
      for (let i = 1; i < steps; i++) {
        const px = x + (w * i) / steps;
        const py = y + (hash1(seed * 31.7 + i * 7.3) - 0.5) * 2 * amp;
        c.lineTo(px, py);
      }
    }
    c.lineTo(x + w, y);
    c.lineTo(x + w, y + h);
    if (tornBottom) {
      for (let i = steps - 1; i > 0; i--) {
        const px = x + (w * i) / steps;
        const py = y + h + (hash1(seed * 91.3 + i * 11.9) - 0.5) * 2 * amp;
        c.lineTo(px, py);
      }
    }
    c.lineTo(x, y + h);
    c.closePath();
  }

  function drawHalftonePanel(c, x, y, w, h, alpha = 1.0) {
    if (alpha <= 0.01) return;
    c.save();
    c.globalAlpha = alpha;
    const pat = c.createPattern(halftoneCanvas, "repeat");
    c.fillStyle = pat;
    c.fillRect(x, y, w, h);
    c.restore();
  }

  function drawSwissRule(c, x, y, w, h, color = COL.ink, alpha = 1.0) {
    if (alpha <= 0.01) return;
    c.save();
    c.globalAlpha = alpha;
    c.fillStyle = color;
    c.fillRect(x, y, w, h);
    c.restore();
  }

  /**
   * Layered 2D Swiss Newspaper Cutout Card with realistic drop shadow, optional deckled
   * torn edges, crisp archival print columns, or halftone photo mount + subtle 12fps boil.
   */
  function drawNewsprintCard(c, opts = {}) {
    const {
      cx = W * 0.5, cy = H * 0.5, w = 480, h = 620, rot = 0,
      alpha = 1.0, scale = 1.0, t = 0, boilAmp = 1.2,
      tornTop = false, tornBottom = false, seed = 1,
      photoImg = null, masthead = null, columns = 0,
      accentBar = false, shadowAlpha = 0.22
    } = opts;
    if (alpha <= 0.01) return;

    const bx = boil12(t, seed) * boilAmp;
    const by = boil12(t, seed + 13) * boilAmp;
    const br = boil12(t, seed + 29) * 0.0025 * boilAmp;

    c.save();
    c.globalAlpha = alpha;
    c.translate(cx + bx, cy + by);
    c.rotate(rot + br);
    c.scale(scale, scale);

    // Physical layered elevation shadow onto plane behind it
    c.save();
    c.shadowColor = IS_DARK ? "rgba(0,0,0,0.65)" : `rgba(13, 14, 18, ${shadowAlpha})`;
    c.shadowBlur = 34;
    c.shadowOffsetX = 12;
    c.shadowOffsetY = 20;
    traceDeckledCardPath(c, -w * 0.5, -h * 0.5, w, h, { tornTop, tornBottom, seed });
    c.fillStyle = IS_DARK ? "#EFECE5" : COL.paperCard;
    c.fill();
    c.restore();

    // Clip card body
    c.save();
    traceDeckledCardPath(c, -w * 0.5, -h * 0.5, w, h, { tornTop, tornBottom, seed });
    c.clip();

    // Subtle aged paper gradient
    const pg = c.createLinearGradient(-w * 0.5, -h * 0.5, w * 0.5, h * 0.5);
    pg.addColorStop(0, "#FDFBF7");
    pg.addColorStop(1, "#ECE7DC");
    c.fillStyle = pg;
    c.fillRect(-w * 0.5, -h * 0.5, w, h);

    // Optional crisp B&W photo inset
    if (photoImg) {
      const pad = 22;
      const pw = w - pad * 2;
      const ph = h - pad * 2 - (masthead ? 44 : 0);
      const py = -h * 0.5 + pad + (masthead ? 42 : 0);
      c.save();
      c.beginPath();
      c.rect(-pw * 0.5, py, pw, ph);
      c.clip();
      c.filter = "grayscale(100%) contrast(116%)";
      const s = Math.max(pw / photoImg.width, ph / photoImg.height);
      c.drawImage(photoImg, -photoImg.width * s * 0.5, py + ph * 0.5 - photoImg.height * s * 0.5, photoImg.width * s, photoImg.height * s);
      c.filter = "none";
      c.restore();
      c.strokeStyle = "rgba(13, 14, 18, 0.22)";
      c.lineWidth = 2;
      c.strokeRect(-pw * 0.5, py, pw, ph);
    }

    // Optional masthead bar
    if (masthead) {
      c.fillStyle = "#111216";
      c.font = '700 22px "MonoSwiss", "Helvetica Neue", sans-serif';
      c.textAlign = "left";
      c.textBaseline = "middle";
      c.fillText(masthead, -w * 0.5 + 24, -h * 0.5 + 32);
      c.fillStyle = accentBar ? COL.accent : "#111216";
      c.fillRect(-w * 0.5 + 24, -h * 0.5 + 48, w - 48, accentBar ? 4 : 2);
    }

    // Optional crisp simulated editorial newsprint columns (zero AI gibberish!)
    if (columns > 0) {
      const padX = 28;
      const topY = -h * 0.5 + (masthead ? 72 : 34);
      const colGap = 20;
      const colW = (w - padX * 2 - colGap * (columns - 1)) / columns;
      const sampleLines = [
        "ARCHIVAL EDITION · NO. 04",
        "Swiss optical study finds",
        "layered B&W print drives",
        "instant visual retention",
        "on vertical mobile feeds.",
        "Tactile torn paper edges",
        "paired with liquid glass",
        "create bold 3D parallax.",
        "See Section B — Optics",
        "for full depth metrics &",
        "monochrome tone curves."
      ];
      c.fillStyle = "rgba(17, 18, 22, 0.78)";
      c.font = '400 17px "MonoEditorial", Georgia, serif';
      c.textAlign = "left";
      c.textBaseline = "top";
      for (let col = 0; col < columns; col++) {
        const x0 = -w * 0.5 + padX + col * (colW + colGap);
        let yCursor = topY;
        let lineIdx = (seed + col * 3) % sampleLines.length;
        while (yCursor < h * 0.5 - 32) {
          const line = sampleLines[lineIdx % sampleLines.length];
          c.save();
          c.beginPath(); c.rect(x0, yCursor, colW, 24); c.clip();
          c.fillText(line, x0, yCursor);
          c.restore();
          yCursor += 25;
          lineIdx++;
        }
      }
    }

    // Fine archival paper border
    c.strokeStyle = "rgba(13, 14, 18, 0.14)";
    c.lineWidth = 2;
    traceDeckledCardPath(c, -w * 0.5, -h * 0.5, w, h, { tornTop, tornBottom, seed });
    c.stroke();

    c.restore();
    c.restore();
  }

  // =========================================================================
  // REAL DETERMINISTIC PROCEDURAL APPLE LIQUID GLASS OPTICS (Z=2 / Z=3)
  // =========================================================================
  function captureGlassBackdrop(sourceCtx) {
    glassCtx.clearRect(0, 0, W, H);
    glassCtx.drawImage(sourceCtx.canvas, 0, 0);
  }

  /**
   * Draws glassBuf zoomed around the current transformed origin (0,0) in true screen space,
   * keeping refraction 100% pixel-locked under ANY camera zoom, pan, or rotation!
   */
  function drawRefractedBackdrop(c, zoomFactor, filterStr = "none") {
    const m = c.getTransform();
    const sx = m.e;
    const sy = m.f;
    c.save();
    c.setTransform(1, 0, 0, 1, 0, 0);
    if (filterStr && filterStr !== "none") c.filter = filterStr;
    c.translate(sx, sy);
    c.scale(zoomFactor, zoomFactor);
    c.drawImage(glassBuf, -sx, -sy);
    if (filterStr && filterStr !== "none") c.filter = "none";
    c.restore();
  }

  /**
   * Apple-style curved 3D Liquid Glass Pill / Card:
   *  - Live offscreen backdrop capture -> 1.07x magnified frosted core (true screen-space locked)
   *  - Outer curved bevel rim sampled at 1.22x magnification (+ optional subtle prism R/B rim)
   *  - Animated diagonal specular light sweep + razor-sharp white top-left rim + micro-accent caustic
   */
  function drawLiquidGlassCard(c, opts = {}) {
    const {
      cx = W * 0.5, cy = H * 0.5, w = 820, h = 320, r = 130,
      alpha = 1.0, scale = 1.0, rot = 0, t = 0,
      frostedBlur = 5.0, refractZoom = 1.08, rimZoom = 1.22,
      prismRim = true, accentCaustic = true,
      title = null, subtitle = null, badge = null
    } = opts;
    if (alpha <= 0.01) return;

    captureGlassBackdrop(c);

    const x = -w * 0.5;
    const y = -h * 0.5;
    const rad = Math.min(r, w * 0.5, h * 0.5);

    c.save();
    c.globalAlpha = alpha;
    c.translate(cx, cy);
    if (rot) c.rotate(rot);
    c.scale(scale, scale);

    // 1. Soft 3D floating elevation shadow under glass slab
    c.save();
    c.shadowColor = COL.glassShadow;
    c.shadowBlur = 46;
    c.shadowOffsetX = 0;
    c.shadowOffsetY = 26;
    roundRectPath(c, x, y, w, h, rad);
    c.fillStyle = "rgba(0,0,0,0.06)";
    c.fill();
    c.restore();

    // 2. Clipped interior: refracted + frosted live backdrop
    c.save();
    roundRectPath(c, x, y, w, h, rad);
    c.clip();

    // 2a. Magnified translucent body pass (screen-space locked so lines bend cleanly!)
    const bodyFilter = frostedBlur > 0.2 ? `blur(${frostedBlur.toFixed(1)}px) contrast(106%)` : "contrast(106%)";
    drawRefractedBackdrop(c, refractZoom, bodyFilter);

    // 2b. Thick curved liquid-glass perimeter bevel refraction ring!
    const rimThick = Math.min(24, Math.min(w, h) * 0.14);
    c.save();
    roundRectPath(c, x, y, w, h, rad);
    roundRectPath(c, x + rimThick, y + rimThick, w - rimThick * 2, h - rimThick * 2, Math.max(8, rad - rimThick));
    c.clip("evenodd");
    drawRefractedBackdrop(c, rimZoom, "blur(1.2px) contrast(120%)");

    // Subtle prismatic glass edge dispersion (tiny chromatic rim glint)
    if (prismRim) {
      c.save();
      c.globalCompositeOperation = "screen";
      c.globalAlpha = 0.24;
      c.strokeStyle = COL.radiantStops[0];
      c.lineWidth = 7;
      roundRectPath(c, x + 4, y + 4, w - 8, h - 8, Math.max(4, rad - 4));
      c.stroke();
      c.strokeStyle = COL.radiantStops[2];
      c.lineWidth = 5;
      roundRectPath(c, x + 9, y + 9, w - 18, h - 18, Math.max(4, rad - 9));
      c.stroke();
      c.restore();
    }
    c.restore();

    // 2c. Satin translucent glass body wash
    const bodyGrad = c.createLinearGradient(x, y, x + w * 0.4, y + h);
    bodyGrad.addColorStop(0, IS_DARK ? "rgba(255,255,255,0.18)" : "rgba(255,255,255,0.42)");
    bodyGrad.addColorStop(0.45, COL.glassTint);
    bodyGrad.addColorStop(1, IS_DARK ? "rgba(255,255,255,0.06)" : "rgba(240,242,248,0.14)");
    c.fillStyle = bodyGrad;
    c.fillRect(x, y, w, h);

    // 2d. Animated diagonal specular glass sheen sweep
    const sheenShift = Math.sin(t * 0.9) * (w * 0.22);
    const sheenGrad = c.createLinearGradient(x - 120 + sheenShift, y, x + 220 + sheenShift, y + h);
    sheenGrad.addColorStop(0, "rgba(255,255,255,0)");
    sheenGrad.addColorStop(0.46, "rgba(255,255,255,0)");
    sheenGrad.addColorStop(0.50, IS_DARK ? "rgba(255,255,255,0.22)" : "rgba(255,255,255,0.42)");
    sheenGrad.addColorStop(0.56, "rgba(255,255,255,0)");
    sheenGrad.addColorStop(1, "rgba(255,255,255,0)");
    c.fillStyle = sheenGrad;
    c.fillRect(x, y, w, h);

    // 2e. Subtle micro-accent bottom caustic reflection
    if (accentCaustic) {
      const caust = c.createRadialGradient(w * 0.22, h * 0.42, 10, w * 0.22, h * 0.42, w * 0.48);
      caust.addColorStop(0, COL.accentSoft);
      caust.addColorStop(1, "rgba(0,0,0,0)");
      c.fillStyle = caust;
      c.fillRect(x, y, w, h);
    }

    // 2f. Optional crisp internal UI labels inside the glass card
    if (title || subtitle || badge) {
      const textCol = IS_DARK ? "#F6F7FA" : "#0D0E12";
      const subCol = IS_DARK ? "rgba(246,247,250,0.72)" : "rgba(13,14,18,0.68)";
      c.textAlign = "left";
      c.textBaseline = "middle";
      const padL = Math.max(46, rad * 0.45);
      if (badge) {
        c.fillStyle = COL.accent;
        c.beginPath(); c.arc(x + padL + 8, y + h * 0.28, 7, 0, Math.PI * 2); c.fill();
        c.fillStyle = textCol;
        c.font = '700 24px "MonoSwiss", sans-serif';
        c.fillText(badge, x + padL + 26, y + h * 0.28 + 1);
      }
      if (title) {
        c.fillStyle = textCol;
        c.font = '700 44px "MonoSwiss", sans-serif';
        c.fillText(title, x + padL, y + h * (subtitle ? 0.51 : 0.54));
      }
      if (subtitle) {
        c.fillStyle = subCol;
        c.font = '700 25px "MonoSwiss", sans-serif';
        c.fillText(subtitle, x + padL, y + h * 0.74);
      }
    }

    // 2g. Inner dark contact edge + bright upper-left liquid glass highlight rim
    c.strokeStyle = IS_DARK ? "rgba(0,0,0,0.45)" : "rgba(13,14,18,0.16)";
    c.lineWidth = 3;
    roundRectPath(c, x + 1.5, y + 1.5, w - 3, h - 3, Math.max(4, rad - 1.5));
    c.stroke();

    const rimGrad = c.createLinearGradient(x, y, x + w, y + h);
    rimGrad.addColorStop(0, COL.glassRim);
    rimGrad.addColorStop(0.35, "rgba(255,255,255,0.28)");
    rimGrad.addColorStop(0.68, "rgba(255,255,255,0.12)");
    rimGrad.addColorStop(1, COL.glassRim);
    c.strokeStyle = rimGrad;
    c.lineWidth = 4.5;
    roundRectPath(c, x + 3, y + 3, w - 6, h - 6, Math.max(4, rad - 3));
    c.stroke();

    c.restore();
    c.restore();
  }

  /**
   * Floating 3D Crystal Refractive Glass Bubble (Z=2 or Z=3):
   * Optically magnifies & bends underlying B&W newspaper text in true screen space.
   */
  function drawGlassBubble(c, opts = {}) {
    const {
      cx = 200, cy = 400, radius = 78, alpha = 1.0,
      t = 0, bobAmp = 10, phase = 0, magnify = 1.32
    } = opts;
    if (alpha <= 0.01) return;

    captureGlassBackdrop(c);
    const by = Math.sin(t * 2.1 + phase) * bobAmp;
    const bx = Math.cos(t * 1.5 + phase) * (bobAmp * 0.45);
    const x = cx + bx;
    const y = cy + by;

    c.save();
    c.globalAlpha = alpha;
    c.translate(x, y);

    // Floating drop shadow
    c.save();
    c.shadowColor = COL.glassShadow;
    c.shadowBlur = 24;
    c.shadowOffsetX = 6;
    c.shadowOffsetY = 14;
    c.beginPath(); c.arc(0, 0, radius, 0, Math.PI * 2);
    c.fillStyle = "rgba(0,0,0,0.05)";
    c.fill();
    c.restore();

    // Clipped orb interior
    c.save();
    c.beginPath(); c.arc(0, 0, radius, 0, Math.PI * 2);
    c.clip();

    // Core optical lens magnification (screen-space locked!)
    drawRefractedBackdrop(c, magnify, "none");

    // Outer thick curved glass meniscus ring (stronger perimeter bend!)
    c.save();
    c.beginPath();
    c.arc(0, 0, radius, 0, Math.PI * 2);
    c.arc(0, 0, radius * 0.80, 0, Math.PI * 2, true);
    c.clip("evenodd");
    drawRefractedBackdrop(c, magnify * 1.18, "blur(1.1px) contrast(124%)");
    c.restore();

    // Spherical glass shading & bottom caustic
    const sph = c.createRadialGradient(-radius * 0.34, -radius * 0.36, radius * 0.08, 0, 0, radius);
    sph.addColorStop(0, "rgba(255,255,255,0.68)");
    sph.addColorStop(0.35, "rgba(255,255,255,0.08)");
    sph.addColorStop(0.80, "rgba(13,14,18,0.16)");
    sph.addColorStop(1, "rgba(255,255,255,0.58)");
    c.fillStyle = sph;
    c.fillRect(-radius, -radius, radius * 2, radius * 2);

    // Crisp upper-left window specular highlight
    c.save();
    c.rotate(-0.55);
    c.fillStyle = "rgba(255,255,255,0.88)";
    c.beginPath();
    c.ellipse(-radius * 0.12, -radius * 0.56, radius * 0.32, radius * 0.14, 0, 0, Math.PI * 2);
    c.fill();
    c.restore();

    // Crisp outer glass bezel stroke
    c.strokeStyle = "rgba(255,255,255,0.85)";
    c.lineWidth = 2.5;
    c.beginPath(); c.arc(0, 0, radius - 1.5, 0, Math.PI * 2); c.stroke();

    c.restore();
    c.restore();
  }

  // =========================================================================
  // TACTILE 3D FUZ MOJI ACTOR RIG (SOFT FUR-SAFE SPRITES + VOICE-RMS BOUNCE)
  // =========================================================================
  function drawSprite(c, img, opts = {}) {
    if (!img) return;
    const {
      x = 0, y = 0, scale = 1.0, scaleX = 1.0, scaleY = 1.0,
      rot = 0, alpha = 1.0, blur = 0, flipX = false,
      contactShadow = null, anchorBottom = false
    } = opts;
    if (alpha <= 0.01) return;
    const dw = img.width * scale;
    const dh = img.height * scale;
    const sxMul = flipX ? -scaleX : scaleX;

    // Soft ambient occlusion shadow where plush paws/body touch a paper card or glass rim
    if (contactShadow) {
      c.save();
      c.globalAlpha = (contactShadow.alpha ?? 0.28) * alpha;
      const sx = W * 0.5 + x + (contactShadow.ox ?? 0);
      const sy = H * 0.5 + y + dh * (contactShadow.footFrac ?? 0.42) + (contactShadow.oy ?? 6);
      const rx = dw * (contactShadow.rxFrac ?? 0.36);
      const ry = dh * (contactShadow.ryFrac ?? 0.07);
      const cg = c.createRadialGradient(sx, sy, 4, sx, sy, rx);
      cg.addColorStop(0, "rgba(10, 12, 16, 0.85)");
      cg.addColorStop(1, "rgba(10, 12, 16, 0)");
      c.fillStyle = cg;
      c.beginPath();
      c.ellipse(sx, sy, rx, ry, 0, 0, Math.PI * 2);
      c.fill();
      c.restore();
    }

    c.save();
    c.globalAlpha = alpha;
    if (anchorBottom) {
      const footY = H * 0.5 + y + dh * 0.43;
      c.translate(W * 0.5 + x, footY);
      if (rot) c.rotate(rot);
      c.scale(sxMul, scaleY);
      if (blur > 0.2) c.filter = `blur(${blur.toFixed(1)}px)`;
      c.drawImage(img, -dw * 0.5, -dh * 0.93, dw, dh);
    } else {
      c.translate(W * 0.5 + x, H * 0.5 + y);
      if (rot) c.rotate(rot);
      c.scale(sxMul, scaleY);
      if (blur > 0.2) c.filter = `blur(${blur.toFixed(1)}px)`;
      c.drawImage(img, -dw * 0.5, -dh * 0.5, dw, dh);
    }
    if (blur > 0.2) c.filter = "none";
    c.restore();
  }

  /**
   * Multi-pose animated Fuz Moji actor with 3-tap motion-blurred swaps + live 24fps voice-RMS plush bounce.
   */
  function drawAnimatedFuzMoji(c, schedule, lt, t, baseOpts = {}) {
    if (!schedule || !schedule.length) return;
    let idx = 0;
    for (let i = 0; i < schedule.length; i++) {
      if (lt >= schedule[i].t) idx = i;
    }
    const cur = schedule[idx];
    const dtSinceSnap = lt - cur.t;
    const e = voiceEnergy(t);
    const liveAmp = baseOpts.liveAmp ?? 1.0;

    // Soft plush breathing + energetic voice-reactive squash & stretch
    const breath = Math.sin(t * 4.0 + (baseOpts.phase || 0)) * 0.012 * liveAmp;
    const talkBounce = e * 0.032 * liveAmp;
    const snapSquash = idx > 0 && dtSinceSnap < 0.16 ? Math.sin((dtSinceSnap / 0.16) * Math.PI) * 0.065 : 0;

    const sx = (baseOpts.scaleX ?? 1.0) * (1.0 - talkBounce * 0.45 + snapSquash * 0.72);
    const sy = (baseOpts.scaleY ?? 1.0) * (1.0 + breath + talkBounce - snapSquash * 0.55);
    const talkTilt = (Math.sin(t * 7.2 + (baseOpts.phase || 0)) * 0.020 * e + (cur.rot || 0)) * liveAmp;

    if (idx > 0 && dtSinceSnap >= 0 && dtSinceSnap < 0.11) {
      const prev = schedule[idx - 1];
      const mU = dtSinceSnap / 0.11;
      const smearDir = (cur.dx || 0) >= (prev.dx || 0) ? 1 : -1;
      drawSprite(c, prev.img, {
        ...baseOpts, x: (baseOpts.x || 0) + (prev.dx || 0) + smearDir * mU * 22, y: (baseOpts.y || 0) + (prev.dy || 0),
        alpha: (baseOpts.alpha ?? 1.0) * (1 - mU) * 0.38, blur: 4.0, contactShadow: null, anchorBottom: true
      });
      drawSprite(c, cur.img, {
        ...baseOpts, x: (baseOpts.x || 0) + (cur.dx || 0) - smearDir * (1 - mU) * 16, y: (baseOpts.y || 0) + (cur.dy || 0),
        alpha: (baseOpts.alpha ?? 1.0) * 0.32, blur: 2.5, contactShadow: null, anchorBottom: true
      });
    }

    drawSprite(c, cur.img, {
      ...baseOpts, x: (baseOpts.x || 0) + (cur.dx || 0), y: (baseOpts.y || 0) + (cur.dy || 0),
      scaleX: sx, scaleY: sy, rot: (baseOpts.rot || 0) + talkTilt, anchorBottom: true
    });
  }

  /**
   * Procedural placeholder Fuz Moji renderer (used ONLY in the blank template preview before
   * real Nano Banana / 3D plush sprites are loaded into IMG_MANIFEST).
   */
  function drawDemoFuzMoji(c, cx, cy, radius, t) {
    const e = voiceEnergy(t);
    const sx = 1.0 - e * 0.035;
    const sy = 1.0 + e * 0.045 + Math.sin(t * 4.0) * 0.014;
    c.save();
    c.translate(cx, cy);
    c.scale(sx, sy);

    // Soft ambient shadow onto glass rim
    const sh = c.createRadialGradient(0, radius * 0.72, 10, 0, radius * 0.72, radius * 0.95);
    sh.addColorStop(0, "rgba(13, 14, 18, 0.32)");
    sh.addColorStop(1, "rgba(13, 14, 18, 0)");
    c.fillStyle = sh;
    c.beginPath(); c.ellipse(0, radius * 0.74, radius * 0.92, radius * 0.24, 0, 0, Math.PI * 2); c.fill();

    // Fluffy procedural tuft silhouette
    const tufts = 72;
    c.save();
    c.beginPath();
    for (let i = 0; i <= tufts; i++) {
      const a = (i / tufts) * Math.PI * 2;
      const jitter = 1.0 + (hash1(i * 19.3) - 0.35) * 0.16;
      const px = Math.cos(a) * radius * jitter;
      const py = Math.sin(a) * radius * 0.94 * jitter;
      if (i === 0) c.moveTo(px, py); else c.lineTo(px, py);
    }
    c.closePath();
    const furGrad = c.createRadialGradient(-radius * 0.28, -radius * 0.32, radius * 0.15, 0, 0, radius * 1.12);
    furGrad.addColorStop(0, "#FFFFFF");
    furGrad.addColorStop(0.55, "#DCDAD5");
    furGrad.addColorStop(0.88, "#8F9198");
    furGrad.addColorStop(1, "#575962");
    c.fillStyle = furGrad;
    c.fill();
    c.restore();

    // Fluffy charcoal crown tuft accent
    c.save();
    c.globalAlpha = 0.28;
    const crown = c.createRadialGradient(0, -radius * 0.78, 8, 0, -radius * 0.72, radius * 0.52);
    crown.addColorStop(0, "#23262E");
    crown.addColorStop(1, "rgba(35,38,46,0)");
    c.fillStyle = crown;
    c.beginPath(); c.arc(0, -radius * 0.65, radius * 0.52, 0, Math.PI * 2); c.fill();
    c.restore();

    // Glossy 3D obsidian eyes
    for (const dir of [-1, 1]) {
      const ex = dir * radius * 0.34;
      const ey = -radius * 0.05;
      const er = radius * 0.20;
      c.fillStyle = "#0A0B0E";
      c.beginPath(); c.arc(ex, ey, er, 0, Math.PI * 2); c.fill();
      c.fillStyle = "#FFFFFF";
      c.beginPath(); c.arc(ex - er * 0.32, ey - er * 0.34, er * 0.32, 0, Math.PI * 2); c.fill();
      c.beginPath(); c.arc(ex + er * 0.34, ey + er * 0.28, er * 0.13, 0, Math.PI * 2); c.fill();
    }

    // Sleek matte-black editorial glasses frames
    c.strokeStyle = "#121318";
    c.lineWidth = Math.max(8, radius * 0.075);
    roundRectPath(c, -radius * 0.74, -radius * 0.34, radius * 0.66, radius * 0.54, radius * 0.18);
    c.stroke();
    roundRectPath(c, radius * 0.08, -radius * 0.34, radius * 0.66, radius * 0.54, radius * 0.18);
    c.stroke();
    c.beginPath(); c.moveTo(-radius * 0.08, -radius * 0.10); c.lineTo(radius * 0.08, -radius * 0.10); c.stroke();

    // Happy tiny mouth
    c.fillStyle = "#121318";
    c.beginPath();
    c.arc(0, radius * 0.25, radius * 0.12, 0, Math.PI);
    c.fill();

    // Two fluffy plush paws gripping the top rim of the glass card
    for (const dir of [-1, 1]) {
      c.fillStyle = "#868992";
      c.beginPath();
      c.ellipse(dir * radius * 0.56, radius * 0.58, radius * 0.22, radius * 0.16, dir * 0.25, 0, Math.PI * 2);
      c.fill();
    }
    c.restore();
  }

  // =========================================================================
  // MONUMENTAL TYPOGRAPHY + COLORFUL SLIGHTLY-RADIATING KEYWORDS
  // =========================================================================
  function drawEditorialWord(c, text, cx, cy, sizePx, color = COL.ink, opts = {}) {
    const {
      alpha = 1.0, scale = 1.0, rot = 0, font = "MonoHeadline",
      align = "center", shadow = false
    } = opts;
    if (alpha <= 0.01) return;
    c.save();
    c.globalAlpha = alpha;
    c.translate(cx, cy);
    if (rot) c.rotate(rot);
    c.scale(scale, scale);
    c.font = `700 ${sizePx}px "${font}", "Helvetica Neue", Arial, sans-serif`;
    c.textAlign = align;
    c.textBaseline = "middle";
    if (shadow) {
      c.shadowColor = "rgba(13, 14, 18, 0.20)";
      c.shadowBlur = 16;
      c.shadowOffsetY = 8;
    }
    c.fillStyle = color;
    c.fillText(text, 0, 0);
    c.restore();
  }

  /**
   * Signature Mono Pop // Liquid Glass Feature:
   * Power keywords burst out of the monochrome B&W world in a lush animated chromatic gradient
   * with a refined, slightly radiating soft bloom aura that breathes with live voice energy.
   */
  function drawRadiantKeyword(c, text, cx, cy, sizePx, t, opts = {}) {
    const {
      alpha = 1.0, scale = 1.0, rot = 0, font = "MonoHeadline",
      align = "center", stops = COL.radiantStops, glowCol = COL.radiantGlow,
      intensity = 1.0, strokeDark = true
    } = opts;
    if (alpha <= 0.01) return;

    const e = voiceEnergy(t);
    const pulse = 1.0 + (0.04 * Math.sin(t * 5.5) + 0.08 * e) * intensity;

    c.save();
    c.globalAlpha = alpha;
    c.translate(cx, cy);
    if (rot) c.rotate(rot);
    c.scale(scale, scale);
    c.font = `700 ${sizePx}px "${font}", "Helvetica Neue", Arial, sans-serif`;
    c.textAlign = align;
    c.textBaseline = "middle";

    const tw = Math.max(120, c.measureText(text).width);
    const xStart = align === "center" ? -tw * 0.5 : (align === "right" ? -tw : 0);
    const shift = Math.sin(t * 1.8) * (tw * 0.16);

    const grad = c.createLinearGradient(xStart + shift, -sizePx * 0.4, xStart + tw + shift, sizePx * 0.45);
    grad.addColorStop(0.0, stops[0]);
    grad.addColorStop(0.5, stops[1] || stops[0]);
    grad.addColorStop(1.0, stops[2] || stops[1] || stops[0]);

    // Pass 1: Wide soft outer radiation bloom (refined, never muddy)
    c.save();
    c.globalAlpha = alpha * 0.36 * intensity;
    c.shadowColor = glowCol;
    c.shadowBlur = 44 * pulse;
    c.fillStyle = grad;
    c.fillText(text, 0, 0);
    c.restore();

    // Pass 2: Tighter luminous inner aura
    c.save();
    c.globalAlpha = alpha * 0.62 * intensity;
    c.shadowColor = stops[0];
    c.shadowBlur = 18 * pulse;
    c.fillStyle = grad;
    c.fillText(text, 0, 0);
    c.restore();

    // Pass 3: Crisp legibility edge (keeps bright gradients razor-sharp on bright archival paper cards!)
    if (strokeDark) {
      c.lineJoin = "round";
      c.strokeStyle = "rgba(13, 14, 18, 0.84)";
      c.lineWidth = Math.max(4, sizePx * 0.048);
      c.strokeText(text, 0, 0);
    }

    // Pass 4: Vibrant chromatic core fill
    c.fillStyle = grad;
    c.fillText(text, 0, 0);

    // Subtle specular top glint across the letters
    c.save();
    c.globalAlpha = alpha * 0.28;
    const glint = c.createLinearGradient(0, -sizePx * 0.45, 0, sizePx * 0.05);
    glint.addColorStop(0, COL.radiantCore);
    glint.addColorStop(1, "rgba(255,255,255,0)");
    c.fillStyle = glint;
    c.fillText(text, 0, 0);
    c.restore();

    c.restore();
  }

  function drawPaperFinish(c, t) {
    // 12 fps archival paper fiber grain
    c.save();
    const gx = Math.floor(hash1(Math.floor(t * 12) * 3.7) * 256);
    const gy = Math.floor(hash1(Math.floor(t * 12) * 9.1) * 256);
    const pat = c.createPattern(grainCanvas, "repeat");
    c.translate(-gx, -gy);
    c.fillStyle = pat;
    c.fillRect(gx, gy, W, H);
    c.restore();

    // Soft editorial edge vignette
    c.save();
    const grad = c.createRadialGradient(W * 0.5, H * 0.48, 420, W * 0.5, H * 0.5, 1220);
    grad.addColorStop(0, "rgba(13, 14, 18, 0)");
    grad.addColorStop(1, IS_DARK ? "rgba(0, 0, 0, 0.42)" : "rgba(13, 14, 18, 0.14)");
    c.fillStyle = grad;
    c.fillRect(0, 0, W, H);
    c.restore();
  }

  // =========================================================================
  // SAFE-ZONE LIQUID GLASS CAPTIONS WITH RADIATING POWER KEYWORDS (y = 1450)
  // =========================================================================
  const RADIANT_WORDS = new Set(["SECRET", "MILLION", "INVISIBLE", "LIQUID", "SHOCK", "NEVER", "99%", "TRUTH", "STOP"]);
  const ACCENT_WORDS = new Set(["BRAIN", "GLASS", "SYSTEM", "MONEY", "DESIGN", "TIME"]);
  const cleanWord = (s) => (s || "").replace(/[^A-Za-z0-9À-ÿ'%'-]/g, "").toUpperCase();

  let CACHED_PHRASES = null;
  function drawShortsCaptions(c, t) {
    if (!WORDS.length) return;
    if (!CACHED_PHRASES) {
      CACHED_PHRASES = [];
      let i = 0;
      while (i < WORDS.length) {
        const w1 = WORDS[i], c1 = cleanWord(w1.text);
        if (c1.length < 9 && !RADIANT_WORDS.has(c1) && i + 1 < WORDS.length) {
          const w2 = WORDS[i + 1], c2 = cleanWord(w2.text);
          if ((w2.start - w1.end) < 0.24 && (c1.length + c2.length) <= 13 && !w1.text.endsWith(".") && !w1.text.endsWith(",")) {
            CACHED_PHRASES.push({ words: [w1, w2], start: w1.start, end: w2.end });
            i += 2; continue;
          }
        }
        CACHED_PHRASES.push({ words: [w1], start: w1.start, end: w1.end });
        i += 1;
      }
    }

    let active = null;
    for (let i = 0; i < CACHED_PHRASES.length; i++) {
      const p = CACHED_PHRASES[i];
      const nextS = i + 1 < CACHED_PHRASES.length ? CACHED_PHRASES[i + 1].start : p.end + 0.16;
      if (t >= p.start - 0.02 && t <= Math.min(p.end + 0.18, nextS)) { active = p; break; }
    }
    if (!active) return;

    const hasRadiant = active.words.some((w) => RADIANT_WORDS.has(cleanWord(w.text)));
    const popScale = lerp(0.84, hasRadiant ? 1.05 : 1.0, easeOutBack(clamp((t - active.start) / 0.11, 0, 1)));
    const fontPx = active.words.length === 1 && hasRadiant ? 96 : 84;

    c.save();
    c.font = `700 ${fontPx}px "MonoHeadline", "Helvetica Neue", sans-serif`;
    const pieces = active.words.map((w) => {
      const display = w.text.replace(/[.,!?]+$/, "").toUpperCase();
      const key = cleanWord(w.text);
      const isRadiant = RADIANT_WORDS.has(key);
      const isAccent = ACCENT_WORDS.has(key);
      return { display, isRadiant, isAccent, width: c.measureText(display).width };
    });
    c.restore();

    const gapW = 24;
    const totalW = pieces.reduce((acc, p) => acc + p.width, 0) + gapW * (pieces.length - 1);
    const padX = 48, padY = 26;
    const pillW = totalW + padX * 2;
    const pillH = fontPx + padY * 2;

    // Frosted Liquid Glass pill backing at safe-zone y = 1450
    drawLiquidGlassCard(c, {
      cx: W * 0.5, cy: 1450, w: pillW, h: pillH, r: pillH * 0.48,
      scale: popScale, t, frostedBlur: 7.0, refractZoom: 1.06, rimZoom: 1.18,
      prismRim: hasRadiant, accentCaustic: hasRadiant
    });

    // Dark translucent scrim inside pill when a radiant keyword fires so bright colors pop cleanly
    c.save();
    c.translate(W * 0.5, 1450);
    c.scale(popScale, popScale);
    if (hasRadiant) {
      roundRectPath(c, -pillW * 0.5 + 4, -pillH * 0.5 + 4, pillW - 8, pillH - 8, pillH * 0.46);
      c.fillStyle = "rgba(11, 12, 16, 0.72)";
      c.fill();
    }

    let curX = -totalW * 0.5;
    c.font = `700 ${fontPx}px "MonoHeadline", "Helvetica Neue", sans-serif`;
    c.textAlign = "left";
    c.textBaseline = "middle";
    for (const p of pieces) {
      if (p.isRadiant) {
        drawRadiantKeyword(c, p.display, curX, 2, fontPx, t, {
          align: "left", intensity: 1.15, strokeDark: false
        });
      } else if (p.isAccent) {
        c.fillStyle = COL.accent;
        c.fillText(p.display, curX, 2);
      } else {
        c.fillStyle = hasRadiant || IS_DARK ? "#FAF9F5" : "#0D0E12";
        c.fillText(p.display, curX, 2);
      }
      curX += p.width + gapW;
    }
    c.restore();
  }

  // =========================================================================
  // SHOTS & 4-PLANE BEAT CHOREOGRAPHY (Populate 26 - 36 rapid beats)
  // =========================================================================
  const SHOTS = [
    { id: "b01_hook", t0: 0.0, t1: DUR, transition: null }
  ];

  function renderShot(c, shot, t, u, lt) {
    const cam = {
      zoom: camSnapOut(lt, 0, 0.55, 1.16, 1.02),
      panX: lerp(-22, 22, u),
      panY: lerp(10, -10, u),
      rotDeg: lerp(-1.1, 0.4, u)
    };

    // Z=0: Archival Swiss newsprint canvas & Ben-Day halftone field (0.30x parallax)
    withDepthPlane(c, cam, 0.30, () => {
      c.fillStyle = COL.paper;
      c.fillRect(-180, -180, W + 360, H + 360);
      drawHalftonePanel(c, W * 0.50, 120, 440, 620, 0.72);
      drawHalftonePanel(c, 70, 1280, 420, 420, 0.52);
      drawSwissRule(c, 520, 195, 450, 26, COL.ink);
      drawSwissRule(c, 340, 1525, 160, 10, COL.accent);
    });

    // Z=1: Layered 2D Swiss newspaper cutout cards + editorial headline & radiating keyword (0.65x parallax)
    withDepthPlane(c, cam, 0.65, () => {
      // Left monumental headline card
      drawNewsprintCard(c, {
        cx: 300, cy: 480, w: 460, h: 680, rot: -0.015, t, seed: 3, tornBottom: true
      });
      // Right archival column card peeking behind the Liquid Glass pill
      drawNewsprintCard(c, {
        cx: 740, cy: 1180, w: 500, h: 680, rot: 0.018, t, seed: 9,
        masthead: "THE ARCHIVE · VOL. 26", columns: 2, accentBar: true, tornTop: true
      });
      // Lower-left secondary clipping
      drawNewsprintCard(c, {
        cx: 305, cy: 1160, w: 410, h: 520, rot: -0.045, t, seed: 17,
        masthead: "FIG. 04", columns: 1
      });

      // Monumental B&W headline + Colorful Slightly-Radiating Power Keyword!
      drawRadiantKeyword(c, "99%", 300, 280, 210, t, { intensity: 1.05, strokeDark: true });
      drawEditorialWord(c, "MISS", 300, 470, 178, "#0D0E12");
      drawEditorialWord(c, "THIS", 300, 640, 178, "#0D0E12");
    });

    // Z=2: Curved 3D Liquid Glass card refracting the B&W newsprint + 3D Fuz Moji popping OVER rim (1.00x)
    withDepthPlane(c, cam, 1.00, () => {
      const cardPop = easeOutBack(clamp(lt / 0.45, 0, 1));
      drawLiquidGlassCard(c, {
        cx: 540, cy: 1015, w: 860, h: 360, r: 175, scale: lerp(0.88, 1.0, cardPop),
        t, frostedBlur: 4.0, refractZoom: 1.09, rimZoom: 1.24, prismRim: true, accentCaustic: true
      });

      // Fuz Moji anchored OVER the top edge of the Liquid Glass card for instant 3D pop-out depth!
      if (ASSETS.moji_peek) {
        drawAnimatedFuzMoji(c, [{ t: 0, img: ASSETS.moji_peek, dx: 150, dy: -210 }], lt, t, {
          scale: 0.56, contactShadow: { alpha: 0.30, oy: 12 }
        });
      } else {
        drawDemoFuzMoji(c, 690, 745, 205, t);
      }
    });

    // Z=3: Floating 3D Crystal Glass Bubbles (clear of y=1450 caption zone!) + Frosted Bottom Dock (1.55x)
    withDepthPlane(c, cam, 1.55, () => {
      drawGlassBubble(c, { cx: 860, cy: 325, radius: 74, t, phase: 0.4, bobAmp: 12 });
      drawGlassBubble(c, { cx: 195, cy: 1295, radius: 76, t, phase: 1.9, bobAmp: 12 });
      drawGlassBubble(c, { cx: 875, cy: 1270, radius: 58, t, phase: 3.1, bobAmp: 10 });
    });

    // Fixed bottom Swiss Liquid Glass overview dock (below safe-zone captions)
    drawLiquidGlassCard(c, {
      cx: W * 0.5, cy: 1715, w: 940, h: 176, r: 42, t,
      frostedBlur: 8.5, refractZoom: 1.05, rimZoom: 1.16, prismRim: false,
      badge: "01 / SYSTEM OVERVIEW",
      title: "MONO POP // LIQUID GLASS",
      subtitle: "SWISS ARCHIVE · 4-PLANE ENGINE READY"
    });
  }

  // =========================================================================
  // FRAME COMPOSITOR (4-WAY WHIP-PAN + REFRACTIVE LIQUID GLASS WIPE)
  // =========================================================================
  function renderAt(t) {
    if (!READY) return;
    const ct = clamp(t, 0, DUR);
    let idx = SHOTS.length - 1;
    for (let i = 0; i < SHOTS.length; i++) {
      if (ct >= SHOTS[i].t0 && ct < SHOTS[i].t1) { idx = i; break; }
    }
    const shot = SHOTS[idx];
    const lt = ct - shot.t0;
    const u = clamp(lt / Math.max(0.05, shot.t1 - shot.t0), 0, 1);
    const transKind = shot.transition || shot.whip;
    const transDur = transKind === "glass_wipe" ? 0.28 : 0.13;

    if (transKind && idx > 0 && lt < transDur) {
      const prev = SHOTS[idx - 1];
      ctxA.clearRect(0, 0, W, H); ctxB.clearRect(0, 0, W, H);
      renderShot(ctxA, prev, shot.t0 - 0.01, 1.0, prev.t1 - prev.t0);
      renderShot(ctxB, shot, ct, u, lt);
      const p = smoothstep(0, transDur, lt);
      ctx.clearRect(0, 0, W, H);

      if (transKind === "glass_wipe") {
        // Expanding 3D crystal bubble portal revealing next beat with curved glass rim
        ctx.drawImage(offA, 0, 0);
        const rad = lerp(20, Math.hypot(W, H) * 0.65, easeInOutCubic(p));
        ctx.save();
        ctx.beginPath(); ctx.arc(W * 0.5, H * 0.5, rad, 0, Math.PI * 2); ctx.clip();
        ctx.drawImage(offB, 0, 0);
        ctx.restore();
        // Thick glowing refractive glass ring along the wipe frontier
        ctx.save();
        ctx.strokeStyle = "rgba(255,255,255,0.88)";
        ctx.lineWidth = lerp(28, 6, p);
        ctx.beginPath(); ctx.arc(W * 0.5, H * 0.5, rad, 0, Math.PI * 2); ctx.stroke();
        ctx.strokeStyle = COL.accentSoft;
        ctx.lineWidth = lerp(52, 12, p);
        ctx.beginPath(); ctx.arc(W * 0.5, H * 0.5, rad + 12, 0, Math.PI * 2); ctx.stroke();
        ctx.restore();
      } else {
        ctx.save();
        for (const tap of [-28, -14, 0, 14, 28]) {
          ctx.globalAlpha = 0.20;
          if (transKind === "left") { ctx.drawImage(offA, lerp(0, -W, p) + tap, 0); ctx.drawImage(offB, lerp(W, 0, p) + tap, 0); }
          else if (transKind === "right") { ctx.drawImage(offA, lerp(0, W, p) + tap, 0); ctx.drawImage(offB, lerp(-W, 0, p) + tap, 0); }
          else if (transKind === "up") { ctx.drawImage(offA, 0, lerp(0, -H, p) + tap); ctx.drawImage(offB, 0, lerp(H, 0, p) + tap); }
          else { ctx.drawImage(offA, 0, lerp(0, H, p) + tap); ctx.drawImage(offB, 0, lerp(-H, 0, p) + tap); }
        }
        ctx.restore();
      }
    } else {
      ctx.clearRect(0, 0, W, H);
      renderShot(ctx, shot, ct, u, lt);
    }

    drawPaperFinish(ctx, ct);
    drawShortsCaptions(ctx, ct);
  }

  window.addEventListener("hf-seek", (e) => renderAt(e.detail.time));
  window.__monoPopRenderAt = renderAt;
})();
