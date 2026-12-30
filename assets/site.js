/* JeraGate site.js: nav, background motion, reveals, enquiry form.
   No dependencies. Forms still POST natively without this file. */
(function () {
  "use strict";

  var root = document.documentElement;
  root.classList.add("js");

  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Mobile nav */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", String(open));
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a") && nav.classList.contains("is-open")) {
        nav.classList.remove("is-open");
        toggle.setAttribute("aria-expanded", "false");
      }
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("is-open")) {
        nav.classList.remove("is-open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.focus();
      }
    });
  }

  /* Scroll reveals: never hide the hero or LCP text */
  var revealed = document.querySelectorAll(".reveal");
  if (revealed.length) {
    if ("IntersectionObserver" in window && !reduce) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-in");
            io.unobserve(entry.target);
          }
        });
      }, { threshold: 0.12, rootMargin: "0px 0px -8% 0px" });
      revealed.forEach(function (el) { io.observe(el); });
    } else {
      revealed.forEach(function (el) { el.classList.add("is-in"); });
    }
  }

  /* Particle field: paused when off-screen, hidden, or reduced motion */
  var cv = document.getElementById("bg");
  var stage = document.querySelector(".bg-stage");
  if (cv && cv.getContext && stage && !reduce) {
    var c = cv.getContext("2d");
    var pts = [];
    var W = 0, H = 0, t = 0;
    var running = false;
    var visible = true;
    var raf = 0;
    var N = window.innerWidth < 700 ? 36 : 72;

    function size() {
      var dpr = Math.min(window.devicePixelRatio || 1, 2);
      W = stage.clientWidth;
      H = stage.clientHeight;
      cv.width = Math.max(1, Math.floor(W * dpr));
      cv.height = Math.max(1, Math.floor(H * dpr));
      cv.style.width = W + "px";
      cv.style.height = H + "px";
      c.setTransform(dpr, 0, 0, dpr, 0, 0);
    }

    function seed() {
      pts = [];
      for (var i = 0; i < N; i++) {
        pts.push({
          x: Math.random(),
          y: Math.random(),
          vx: (Math.random() - 0.5) * 0.00035,
          vy: (Math.random() - 0.5) * 0.00035,
          z: 0.4 + Math.random() * 0.9
        });
      }
    }

    function draw() {
      if (!running) return;
      t += 0.006;
      c.clearRect(0, 0, W, H);
      var P = [];
      for (var i = 0; i < N; i++) {
        var p = pts[i];
        p.x += p.vx + Math.sin(t + i) * 0.00018;
        p.y += p.vy + Math.cos(t * 0.8 + i) * 0.00018;
        if (p.x < 0 || p.x > 1) p.vx *= -1;
        if (p.y < 0 || p.y > 1) p.vy *= -1;
        P.push([p.x * W, p.y * H + Math.sin(t * 2 + p.x * 6) * 8, p.z]);
      }
      var link = window.innerWidth < 700 ? 11000 : 14000;
      for (i = 0; i < N; i++) {
        for (var j = i + 1; j < N; j++) {
          var a = P[i], b = P[j];
          var dx = a[0] - b[0], dy = a[1] - b[1], dd = dx * dx + dy * dy;
          if (dd < link) {
            c.strokeStyle = "rgba(167,139,250," + (0.26 * (1 - dd / link)) + ")";
            c.beginPath();
            c.moveTo(a[0], a[1]);
            c.lineTo(b[0], b[1]);
            c.stroke();
          }
        }
      }
      for (i = 0; i < N; i++) {
        c.fillStyle = "rgba(230,224,255," + (0.35 + P[i][2] * 0.35) + ")";
        c.beginPath();
        c.arc(P[i][0], P[i][1], 1.1 + P[i][2] * 1.5, 0, 6.283);
        c.fill();
      }
      raf = requestAnimationFrame(draw);
    }

    function start() {
      if (running || !visible || document.hidden) return;
      running = true;
      draw();
    }
    function stop() {
      running = false;
      if (raf) cancelAnimationFrame(raf);
      raf = 0;
    }

    size();
    seed();
    addEventListener("resize", function () { size(); }, { passive: true });
    document.addEventListener("visibilitychange", function () {
      if (document.hidden) stop();
      else start();
    });
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (entries) {
        visible = entries[0] && entries[0].isIntersecting;
        if (visible) start();
        else stop();
      }, { threshold: 0 }).observe(stage);
    } else {
      start();
    }
  }

  /* Enquiry form */
  document.querySelectorAll("form[data-form]").forEach(function (f) {
    var t0 = Date.now();
    f.setAttribute("novalidate", "");
    var btn = f.querySelector("[data-submit]");
    var sum = f.querySelector("[data-summary]");
    var fail = f.querySelector("[data-fail]");
    var live = f.querySelector("[data-live]");
    var sent = document.getElementById(f.dataset.sent || "sent");
    var mail = fail && fail.querySelector("[data-mailto]");
    var base = mail ? mail.getAttribute("href") : "";
    var label = btn ? btn.textContent : "Send";
    var fields = Array.prototype.slice.call(f.querySelectorAll("[data-err]"));

    function mark(el, bad) {
      var id = el.dataset.err, box = document.getElementById(id), d = el.dataset.desc || "";
      if (box) box.hidden = !bad;
      if (bad) {
        el.setAttribute("aria-invalid", "true");
        el.setAttribute("aria-describedby", (d ? d + " " : "") + id);
      } else {
        el.removeAttribute("aria-invalid");
        if (d) el.setAttribute("aria-describedby", d);
        else el.removeAttribute("aria-describedby");
      }
    }

    fields.forEach(function (el) {
      el.addEventListener("blur", function () {
        if (el.value || el.type === "radio") mark(el, !el.validity.valid);
      });
    });

    function check() {
      var bad = fields.filter(function (el) {
        var ok = el.validity.valid;
        mark(el, !ok);
        return !ok;
      });
      var ul = sum && sum.querySelector("ul");
      if (ul) {
        ul.textContent = "";
        bad.forEach(function (el) {
          var li = document.createElement("li"), a = document.createElement("a");
          var lb = f.querySelector('label[for="' + el.id + '"]');
          a.href = "#" + el.id;
          a.textContent = el.dataset.label || (lb ? lb.textContent.trim() : el.name);
          a.addEventListener("click", function (e) { e.preventDefault(); el.focus(); });
          li.append(a);
          ul.append(li);
        });
      }
      if (sum) { sum.hidden = !bad.length; if (bad.length) sum.focus(); }
      return !bad.length;
    }

    function busy(on) {
      if (btn) {
        btn.textContent = on ? "Sending…" : label;
        if (on) btn.setAttribute("aria-busy", "true");
        else btn.removeAttribute("aria-busy");
      }
      fields.forEach(function (el) { if (el.type !== "radio") el.readOnly = on; });
      if (live) live.textContent = on ? "Sending your message" : "";
    }

    f.addEventListener("submit", function (e) {
      if (!check()) return e.preventDefault();
      if (Date.now() - t0 < 3000) return;
      e.preventDefault();
      if (fail) fail.hidden = true;

      var data = {};
      new FormData(f).forEach(function (v, k) { if (k !== "botcheck") data[k] = v; });
      data.t = Math.round((Date.now() - t0) / 1000);
      busy(true);
      var ac = new AbortController();
      var tm = setTimeout(function () { ac.abort(); }, 8000);

      fetch(f.action, {
        method: "POST",
        signal: ac.signal,
        headers: { "Content-Type": "application/json", Accept: "application/json" },
        body: JSON.stringify(data)
      }).then(function (r) {
        if (!r.ok) throw 0;
        if (live) live.textContent = "";
        if (!sent) return;
        sent.querySelectorAll("[data-field]").forEach(function (s) {
          s.textContent = data[s.dataset.field] || "";
        });
        f.hidden = true;
        sent.classList.add("is-open");
        sent.focus();
      }).catch(function () {
        busy(false);
        if (mail) {
          var skip = "access_key redirect subject from_name page t";
          var body = "";
          for (var k in data) if (skip.indexOf(k) < 0) body += k + ": " + data[k] + "\n";
          mail.href = base + "?subject=" + encodeURIComponent(f.dataset.subject || "JeraGate enquiry") + "&body=" + encodeURIComponent(body);
        }
        if (fail) { fail.hidden = false; fail.focus(); }
      }).then(function () { clearTimeout(tm); });
    });
  });

  addEventListener("beforeprint", function () {
    document.querySelectorAll("details").forEach(function (d) { d.open = true; });
  });
})();
