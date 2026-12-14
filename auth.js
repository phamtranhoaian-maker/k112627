/* Đăng nhập bằng mã PIN + đồng bộ tiến độ lên Supabase.
   Chạy TRƯỚC script chính của index.html. Nếu supabase-config.js để trống thì không làm gì. */
(function () {
  "use strict";
  var C = window.E11_SUPABASE || {};
  if (!C.url || !C.anonKey) return;

  var KEY = "e11-progress", TK = "e11-token", TS = "e11-ts", WHO = "e11-who";
  var base = C.url.replace(/\/+$/, "");
  var SITE = C.site || "";   /* nhãn web khi dùng chung 1 project Supabase cho nhiều lớp */
  function withSite(o) { if (SITE) o.p_site = SITE; return o; }
  var ls = {
    get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} },
    del: function (k) { try { localStorage.removeItem(k); } catch (e) {} }
  };

  function rpc(fn, body, keepalive) {
    return fetch(base + "/rest/v1/rpc/" + fn, {
      method: "POST",
      keepalive: !!keepalive,
      headers: { apikey: C.anonKey, Authorization: "Bearer " + C.anonKey, "Content-Type": "application/json" },
      body: JSON.stringify(body)
    }).then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.status === 204 ? null : r.json(); });
  }

  /* ---------- Giao diện ---------- */
  var css =
    "#e11gate{position:fixed;inset:0;z-index:2147483000;background:#1f3fe6;display:flex;align-items:center;justify-content:center;padding:20px;font-family:'Be Vietnam Pro',system-ui,sans-serif;overflow:auto}" +
    "#e11gate .card{background:#fff;color:#0c1440;border-radius:28px;padding:32px 26px;width:100%;max-width:380px;text-align:center;box-shadow:0 20px 60px rgba(0,0,0,.25)}" +
    "#e11gate h1{margin:0;font-weight:900;font-size:40px;line-height:1;letter-spacing:-1px}" +
    "#e11gate h1 span{display:inline-block;background:#c6f432;padding:0 10px;border-radius:12px;margin-left:6px}" +
    "#e11gate p{margin:12px 0 20px;color:#4a5585;font-size:15px}" +
    "#e11gate label{display:block;text-align:left;font-weight:800;font-size:14px;margin:12px 0 6px}" +
    "#e11gate input{width:100%;font:700 18px 'Be Vietnam Pro',sans-serif;padding:12px 16px;border:3px solid #dfe4f7;border-radius:16px;color:#0c1440;background:#f4f6fd;outline:none}" +
    "#e11gate input.pin{font:900 26px/1 'Be Vietnam Pro',monospace;letter-spacing:10px;text-align:center}" +
    "#e11gate .hint{margin:10px 0 0;font-size:13px}" +
    "#e11gate input:focus{border-color:#1f3fe6}" +
    "#e11gate button{margin-top:16px;width:100%;min-height:52px;border:0;border-radius:999px;background:#c6f432;color:#0c1440;font:800 18px 'Be Vietnam Pro',sans-serif;cursor:pointer}" +
    "#e11gate button:disabled{opacity:.6;cursor:wait}" +
    "#e11gate .err{min-height:22px;margin-top:12px;color:#e5484d;font-weight:700;font-size:14px}" +
    "#e11who{margin-top:10px;font-size:14px;color:#fff}#e11who button{background:none;border:2px solid currentColor;color:inherit;border-radius:999px;padding:3px 12px;margin-left:8px;font:700 13px inherit;cursor:pointer}";

  function addStyle() {
    if (document.getElementById("e11css")) return;
    var s = document.createElement("style"); s.id = "e11css"; s.textContent = css;
    (document.head || document.documentElement).appendChild(s);
  }

  function showGate(msg) {
    addStyle();
    var old = document.getElementById("e11gate"); if (old) old.remove();
    var g = document.createElement("div");
    g.id = "e11gate"; g.setAttribute("role", "dialog"); g.setAttribute("aria-modal", "true"); g.setAttribute("aria-labelledby", "e11gt");
    g.innerHTML =
      '<form class="card" novalidate><h1 id="e11gt">ENGLISH<span>11</span></h1>' +
      '<p>Nhập <b>tên đăng nhập</b> và <b>mã PIN</b> cô An cấp cho em.</p>' +
      '<label for="e11user">Tên đăng nhập</label>' +
      '<input id="e11user" autocomplete="username" autocapitalize="off" spellcheck="false" placeholder="VD: nguyenvanan">' +
      '<label for="e11pin">Mã PIN</label>' +
      '<input id="e11pin" class="pin" type="password" inputmode="numeric" autocomplete="current-password" maxlength="6" placeholder="••••••">' +
      '<p class="hint">Quên mã PIN? Em nhắn cô An để được cấp mã mới.</p>' +
      '<button type="submit">Vào học</button><div class="err" role="alert"></div></form>';
    var mount = function () {
      document.body.appendChild(g);
      document.documentElement.style.overflow = "hidden";
      var usr = g.querySelector("#e11user"), inp = g.querySelector("#e11pin"), btn = g.querySelector("button"), err = g.querySelector(".err");
      if (msg) err.textContent = msg;
      inp.addEventListener("input", function () { inp.value = inp.value.replace(/\D/g, "").slice(0, 6); err.textContent = ""; });
      usr.addEventListener("input", function () { err.textContent = ""; });
      try { var lastU = localStorage.getItem("e11-lastuser"); if (lastU) usr.value = lastU; } catch (x) {}
      g.querySelector("form").addEventListener("submit", function (e) {
        e.preventDefault();
        var pin = inp.value.trim(), uname = usr.value.trim();
        if (!uname) { err.textContent = "Em nhập tên đăng nhập nhé."; usr.focus(); return; }
        if (!/^\d{6}$/.test(pin)) { err.textContent = "Mã PIN gồm đúng 6 chữ số."; inp.focus(); return; }
        btn.disabled = true; btn.textContent = "Đang kiểm tra…";
        rpc("student_login", withSite({ p_username: uname, p_pin: pin })).then(function (r) {
          if (!r || !r.ok) {
            err.textContent = r && r.error === "too_many"
              ? "Nhập sai quá nhiều lần. Em chờ 10 phút rồi thử lại nhé."
              : "Tên đăng nhập hoặc mã PIN không đúng (hoặc tài khoản đã bị khoá).";
            btn.disabled = false; btn.textContent = "Vào học"; inp.select(); return;
          }
          ls.set(TK, r.token); ls.set("e11-lastuser", r.username || uname);
          ls.set(WHO, JSON.stringify({ name: r.name, cls: r.class }));
          var st = r.state;
          if (st && typeof st === "object" && Object.keys(st).length) {
            ls.set(KEY, JSON.stringify(st)); ls.set(TS, String(r.ts || Date.now()));
          } else {
            /* Chưa có điểm trên máy chủ: giữ tiến độ đang có trên máy này (nếu có) và tải lên. */
            ls.set(TS, String(Date.now()));
            pending = true;
          }
          var cur = {}; try { cur = JSON.parse(ls.get(KEY)) || {}; } catch (x) {}
          if (!cur.name && r.name) { cur.name = String(r.name).slice(0, 40); ls.set(KEY, JSON.stringify(cur)); }
          if (pending) { push(cur, false).then(reload, reload); } else reload();
        }).catch(function () {
          err.textContent = "Không kết nối được máy chủ. Em kiểm tra mạng rồi thử lại.";
          btn.disabled = false; btn.textContent = "Vào học";
        });
      });
      setTimeout(function () { (usr.value ? inp : usr).focus(); }, 50);
    };
    if (document.body) mount(); else document.addEventListener("DOMContentLoaded", mount);
  }

  function reload() { location.reload(); }

  function logout(msg) {
    var t = ls.get(TK);
    ls.del(TK); ls.del(WHO); ls.del(KEY); ls.del(TS);
    if (t) rpc("student_logout", { p_token: t }, true).catch(function () {});
    if (msg) showGate(msg); else { ls.del("e11-lastuser"); reload(); }
  }

  function showWho() {
    var who = {}; try { who = JSON.parse(ls.get(WHO)) || {}; } catch (e) {}
    var mount = function () {
      var host = document.querySelector("footer .wrap") || document.querySelector("footer") || document.body;
      if (document.getElementById("e11who")) return;
      addStyle();
      var d = document.createElement("div"); d.id = "e11who";
      d.textContent = "Đang đăng nhập: " + (who.name || "học sinh") + (who.cls ? " (" + who.cls + ")" : "");
      var b = document.createElement("button"); b.type = "button"; b.textContent = "Đăng xuất";
      b.addEventListener("click", function () {
        if (!confirm("Đăng xuất khỏi máy này? Điểm của em đã được lưu trên hệ thống.")) return;
        flush(false).then(function () { logout(); }, function () { logout(); });
      });
      d.appendChild(b); host.appendChild(d);
    };
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", mount); else mount();
  }

  /* ---------- Đồng bộ ---------- */
  var timer = null, pending = false, latest = null, busy = false;

  function push(state, keepalive) {
    var t = ls.get(TK); if (!t) return Promise.resolve();
    var ts = Number(ls.get(TS)) || Date.now();
    busy = true;
    return rpc("student_save", withSite({ p_token: t, p_state: state, p_ts: ts }), keepalive).then(function (r) {
      busy = false;
      if (r && r.ok === false && !r.error) { logout("Mã PIN của em đã được đổi hoặc tài khoản bị khoá. Em đăng nhập lại nhé."); return; }
      pending = false;
    }, function () { busy = false; pending = true; });
  }

  function flush(keepalive) {
    if (!pending || !latest) return Promise.resolve();
    clearTimeout(timer); timer = null;
    return push(latest, keepalive);
  }

  /* index.html gọi hàm này mỗi lần lưu tiến độ. */
  window.E11Sync = function (S) {
    if (!ls.get(TK)) return;
    ls.set(TS, String(Date.now()));
    try { latest = JSON.parse(JSON.stringify(S)); } catch (e) { return; }
    pending = true;
    clearTimeout(timer);
    timer = setTimeout(function () { if (!busy) flush(false); else timer = setTimeout(function () { flush(false); }, 2000); }, 1500);
  };

  document.addEventListener("visibilitychange", function () { if (document.visibilityState === "hidden") flush(true); });
  window.addEventListener("pagehide", function () { flush(true); });
  window.addEventListener("online", function () { flush(false); });

  /* ---------- Khởi động ---------- */
  var token = ls.get(TK);
  if (!token) { showGate(); return; }
  showWho();
  rpc("student_get", withSite({ p_token: token })).then(function (r) {
    if (!r || !r.ok) { logout("Phiên đăng nhập đã hết hạn, hoặc mã PIN đã được đổi/khoá. Em đăng nhập lại nhé."); return; }
    ls.set(WHO, JSON.stringify({ name: r.name, cls: r.class }));
    var localTs = Number(ls.get(TS)) || 0, serverTs = Number(r.ts) || 0;
    if (r.state && serverTs > localTs) {
      /* Máy chủ có tiến độ mới hơn (em học trên máy khác): tải về. */
      ls.set(KEY, JSON.stringify(r.state)); ls.set(TS, String(serverTs));
      if (!sessionStorage.getItem("e11-pulled")) { sessionStorage.setItem("e11-pulled", "1"); reload(); }
    } else if (localTs > serverTs) {
      try { latest = JSON.parse(ls.get(KEY)) || null; } catch (e) {}
      if (latest) { pending = true; flush(false); }
    }
  }).catch(function () { /* mất mạng: vẫn học được, sẽ đồng bộ sau */ });
})();
