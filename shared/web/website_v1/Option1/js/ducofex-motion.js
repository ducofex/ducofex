/* ==========================================================================
   DUCOFEX INDUSTRIES — MOTION, THEME & INTERACTIVE SCHEMATICS (Anime.js)
   ========================================================================== */
(function () {
  "use strict";

  var THEME_KEY = "ducofex-theme";

  function getResolvedTheme() {
    var html = document.documentElement;
    if (html.classList.contains("light-theme") || html.getAttribute("data-theme") === "light") {
      return "light";
    }
    return "dark";
  }

  function applyTheme(theme, persist) {
    var html = document.documentElement;
    var meta = document.querySelector('meta[name="color-scheme"]');
    var isLight = theme === "light";

    html.classList.toggle("light-theme", isLight);
    html.classList.toggle("dark-theme", !isLight);
    html.setAttribute("data-theme", isLight ? "light" : "dark");
    if (meta) {
      meta.setAttribute("content", isLight ? "light" : "dark");
    }

    var toggleBtn = document.getElementById("theme-toggle");
    if (toggleBtn) {
      toggleBtn.setAttribute("aria-pressed", isLight ? "true" : "false");
    }

    if (persist) {
      try {
        localStorage.setItem(THEME_KEY, isLight ? "light" : "dark");
      } catch (e) {
        /* ignore storage restrictions */
      }
    }
  }

  function initThemeToggle() {
    var saved = "dark";
    try {
      saved = localStorage.getItem(THEME_KEY) || "dark";
    } catch (e) {
      saved = "dark";
    }
    applyTheme(saved === "light" ? "light" : "dark", false);

    var toggleBtn = document.getElementById("theme-toggle");
    if (toggleBtn) {
      toggleBtn.addEventListener("click", function () {
        var next = getResolvedTheme() === "light" ? "dark" : "light";
        applyTheme(next, true);
      });
    }

    window.addEventListener("storage", function (event) {
      if (event.key === THEME_KEY && event.newValue) {
        applyTheme(event.newValue === "light" ? "light" : "dark", false);
      }
    });
  }

  function initMobileMenu() {
    var btn = document.getElementById("mobile-menu-toggle");
    var nav = document.getElementById("primary-nav");
    if (!btn || !nav) return;

    function setOpen(open) {
      nav.classList.toggle("is-open", open);
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    }

    btn.addEventListener("click", function () {
      var open = btn.getAttribute("aria-expanded") !== "true";
      setOpen(open);
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && nav.classList.contains("is-open")) {
        setOpen(false);
        btn.focus();
      }
    });

    window.addEventListener("resize", function () {
      if (window.innerWidth > 1120 && nav.classList.contains("is-open")) {
        setOpen(false);
      }
    });
  }

  function initAnimeEnhancements() {
    var prefersReduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (prefersReduced || typeof window.anime !== "function") {
      return;
    }

    var anime = window.anime;

    // 1. Editorial Hero Stagger Entrance
    var heroItems = document.querySelectorAll(".dfx-hero [data-anime-hero]");
    if (heroItems.length > 0) {
      anime({
        targets: heroItems,
        opacity: [0, 1],
        translateY: [20, 0],
        delay: anime.stagger(85, { start: 60 }),
        duration: 850,
        easing: "cubicBezier(0.16, 1, 0.3, 1)"
      });
    }

    // 2. SVG Technical Blueprint Line-Drawing via Anime.js strokeDashoffset
    var schematics = document.querySelectorAll(".dfx-schematic-svg");
    if (schematics.length > 0 && "IntersectionObserver" in window) {
      var svgObserver = new IntersectionObserver(function (entries, observer) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          observer.unobserve(entry.target);

          var paths = entry.target.querySelectorAll(".dfx-draw-path:not([stroke-dasharray])");
          if (paths.length > 0) {
            anime({
              targets: paths,
              strokeDashoffset: [anime.setDashoffset, 0],
              easing: "easeOutQuart",
              duration: 900,
              delay: anime.stagger(40)
            });
          }

          var nodes = entry.target.querySelectorAll(".dfx-pulse-node");
          if (nodes.length > 0) {
            anime({
              targets: nodes,
              opacity: [0.35, 1],
              scale: [0.92, 1.06],
              direction: "alternate",
              loop: true,
              easing: "easeInOutSine",
              duration: 1800,
              delay: anime.stagger(240)
            });
          }
        });
      }, { threshold: 0.2 });

      schematics.forEach(function (svg) {
        svgObserver.observe(svg);
      });
    }

    // 3. Scroll-Triggered Architectural Cells & Ledger Reveals
    var revealGroups = document.querySelectorAll("[data-anime-group]");
    if (revealGroups.length > 0 && "IntersectionObserver" in window) {
      var groupObserver = new IntersectionObserver(function (entries, observer) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          observer.unobserve(entry.target);
          var children = entry.target.querySelectorAll("[data-anime-item]");
          var targets = children.length > 0 ? children : [entry.target];
          anime({
            targets: targets,
            opacity: [0, 1],
            translateY: [18, 0],
            duration: 760,
            delay: anime.stagger(65),
            easing: "cubicBezier(0.16, 1, 0.3, 1)"
          });
        });
      }, { threshold: 0.12 });

      revealGroups.forEach(function (group) {
        groupObserver.observe(group);
      });
    }
  }

  // 4. Interactive 3D Orthographic CNC Kinematic Canvas (Homepage Hero)
  function initKinematicCanvas() {
    var canvas = document.getElementById("dfx-kinematic-canvas");
    if (!canvas) return;
    var ctx = canvas.getContext("2d");
    if (!ctx) return;

    var prefersReduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var state = { angle: 0.62, pitch: 0.42, toolZ: 0, pointerX: 0, pointerY: 0 };

    if (!prefersReduced && typeof window.anime === "function") {
      window.anime({
        targets: state,
        toolZ: [-18, 16],
        duration: 3600,
        direction: "alternate",
        loop: true,
        easing: "easeInOutSine"
      });
    }

    window.addEventListener("pointermove", function (e) {
      if (prefersReduced) return;
      state.pointerX = (e.clientX / window.innerWidth - 0.5) * 0.28;
      state.pointerY = (e.clientY / window.innerHeight - 0.5) * 0.16;
    }, { passive: true });

    function resize() {
      var rect = canvas.getBoundingClientRect();
      var dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.max(300, Math.floor(rect.width * dpr));
      canvas.height = Math.max(225, Math.floor(rect.height * dpr));
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }

    function project(x, y, z, cx, cy, scale, yaw, pitch) {
      var cosY = Math.cos(yaw), sinY = Math.sin(yaw);
      var x1 = x * cosY - z * sinY;
      var z1 = x * sinY + z * cosY;
      var cosP = Math.cos(pitch), sinP = Math.sin(pitch);
      var y2 = y * cosP - z1 * sinP;
      return [cx + x1 * scale, cy - y2 * scale];
    }

    function drawBox(cx, cy, scale, yaw, pitch, bx, by, bz, wx, wy, wz, stroke) {
      var pts = [
        [bx - wx, by - wy, bz - wz], [bx + wx, by - wy, bz - wz],
        [bx + wx, by - wy, bz + wz], [bx - wx, by - wy, bz + wz],
        [bx - wx, by + wy, bz - wz], [bx + wx, by + wy, bz - wz],
        [bx + wx, by + wy, bz + wz], [bx - wx, by + wy, bz + wz]
      ].map(function (p) { return project(p[0], p[1], p[2], cx, cy, scale, yaw, pitch); });

      var edges = [
        [0,1],[1,2],[2,3],[3,0],
        [4,5],[5,6],[6,7],[7,4],
        [0,4],[1,5],[2,6],[3,7]
      ];
      ctx.strokeStyle = stroke;
      ctx.beginPath();
      for (var i = 0; i < edges.length; i++) {
        var a = pts[edges[i][0]], b = pts[edges[i][1]];
        ctx.moveTo(a[0], a[1]);
        ctx.lineTo(b[0], b[1]);
      }
      ctx.stroke();
    }

    var rafId = 0;

    function render(now) {
      if (document.hidden && !prefersReduced) {
        rafId = 0;
        return;
      }
      var rect = canvas.getBoundingClientRect();
      var w = rect.width, h = rect.height;
      ctx.clearRect(0, 0, w, h);

      var isLight = getResolvedTheme() === "light";
      var lineMuted = isLight ? "rgba(20, 20, 22, 0.16)" : "rgba(245, 245, 247, 0.16)";
      var lineStrong = isLight ? "rgba(20, 20, 22, 0.62)" : "rgba(245, 245, 247, 0.66)";
      var accent = isLight ? "#193FCC" : "#5E83FF";

      var scrollRatio = window.scrollY / Math.max(1, window.innerHeight);
      var yaw = state.angle + (prefersReduced ? 0 : now * 0.00018) + state.pointerX + scrollRatio * 0.5;
      var pitch = state.pitch + state.pointerY;
      var cx = w * 0.5, cy = h * 0.54;
      var scale = Math.min(w, h) * 0.0033;

      ctx.lineWidth = 1;

      // Worktable Bed & Grid
      drawBox(cx, cy, scale, yaw, pitch, 0, -44, 0, 88, 6, 68, lineStrong);
      for (var g = -66; g <= 66; g += 22) {
        var p1 = project(g, -38, -68, cx, cy, scale, yaw, pitch);
        var p2 = project(g, -38, 68, cx, cy, scale, yaw, pitch);
        ctx.strokeStyle = lineMuted;
        ctx.beginPath();
        ctx.moveTo(p1[0], p1[1]);
        ctx.lineTo(p2[0], p2[1]);
        ctx.stroke();
      }

      // Dual-layer Enclosure Frame
      drawBox(cx, cy, scale, yaw, pitch, 0, 4, 0, 96, 54, 76, lineMuted);

      // Gantry Columns & Linear Guideway Bridge
      drawBox(cx, cy, scale, yaw, pitch, -82, 6, 0, 6, 44, 10, lineStrong);
      drawBox(cx, cy, scale, yaw, pitch, 82, 6, 0, 6, 44, 10, lineStrong);
      drawBox(cx, cy, scale, yaw, pitch, 0, 32, 0, 86, 9, 10, lineStrong);

      // Z-Axis Carriage & Spindle Head (Animated via Anime.js state.toolZ)
      var carriageX = prefersReduced ? 0 : Math.sin(now * 0.0007) * 36;
      ctx.lineWidth = 1.35;
      drawBox(cx, cy, scale, yaw, pitch, carriageX, 26 + state.toolZ * 0.45, 12, 15, 22, 12, accent);

      // Spindle Tool Tip & Datum Crosshair
      var tipTop = project(carriageX, 4 + state.toolZ * 0.45, 12, cx, cy, scale, yaw, pitch);
      var tipBot = project(carriageX, -20 + state.toolZ * 0.45, 12, cx, cy, scale, yaw, pitch);
      ctx.strokeStyle = accent;
      ctx.beginPath();
      ctx.moveTo(tipTop[0], tipTop[1]);
      ctx.lineTo(tipBot[0], tipBot[1]);
      ctx.stroke();

      ctx.fillStyle = accent;
      ctx.beginPath();
      ctx.arc(tipBot[0], tipBot[1], 3, 0, Math.PI * 2);
      ctx.fill();

      if (!prefersReduced) {
        rafId = requestAnimationFrame(render);
      }
    }

    resize();
    window.addEventListener("resize", function () {
      resize();
      if (prefersReduced) render(0);
    });
    document.addEventListener("visibilitychange", function () {
      if (!document.hidden && !prefersReduced && !rafId) {
        rafId = requestAnimationFrame(render);
      }
    });
    rafId = requestAnimationFrame(render);
  }

  document.addEventListener("DOMContentLoaded", function () {
    initThemeToggle();
    initMobileMenu();
    initAnimeEnhancements();
    initKinematicCanvas();
  });
})();
