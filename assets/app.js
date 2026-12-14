(function () {
  "use strict";

  /* ---------- search ---------- */
  var searchInput = document.getElementById("search");
  var info = document.getElementById("searchinfo");
  var leaves = Array.prototype.slice.call(document.querySelectorAll(".searchable"));
  var containers = Array.prototype.slice.call(document.querySelectorAll(".container"));
  var timer = null;

  function applySearch(q) {
    q = (q || "").trim().toLowerCase();
    if (!q) {
      leaves.forEach(function (el) { el.hidden = false; });
      containers.forEach(function (c) { c.hidden = false; });
      Array.prototype.forEach.call(document.querySelectorAll("details.ans"), function (d) { d.open = false; });
      info.textContent = "";
      return;
    }
    var n = 0;
    leaves.forEach(function (el) {
      var s = el.getAttribute("data-s") || "";
      var hit = s.indexOf(q) !== -1;
      el.hidden = !hit;
      if (hit) n++;
    });
    containers.forEach(function (c) {
      c.hidden = !c.querySelector(".searchable:not([hidden])");
    });
    Array.prototype.forEach.call(document.querySelectorAll("details.ans"), function (d) {
      var card = d.closest(".searchable");
      d.open = !!(card && !card.hidden);
    });
    info.textContent = "找到 " + n + " 处匹配（已自动展开相关答案）";
  }

  if (searchInput) {
    searchInput.addEventListener("input", function () {
      clearTimeout(timer);
      timer = setTimeout(function () { applySearch(searchInput.value); }, 120);
    });
  }

  /* ---------- expand / collapse all ---------- */
  var toggleAll = document.getElementById("toggle-all");
  if (toggleAll) {
    toggleAll.addEventListener("click", function () {
      var all = Array.prototype.slice.call(document.querySelectorAll("details.ans"));
      var anyClosed = all.some(function (d) { return !d.open; });
      all.forEach(function (d) { d.open = anyClosed; });
      toggleAll.textContent = anyClosed ? "折叠全部答案" : "展开全部答案";
    });
  }

  /* ---------- checklist persistence ---------- */
  var KEY = "comp7105-checklist-v1";
  var store = {};
  try { store = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { store = {}; }
  Array.prototype.forEach.call(document.querySelectorAll("input[type=checkbox][data-k]"), function (cb) {
    var k = cb.getAttribute("data-k");
    if (store[k]) cb.checked = true;
    cb.addEventListener("change", function () {
      store[k] = cb.checked;
      try { localStorage.setItem(KEY, JSON.stringify(store)); } catch (e) {}
    });
  });

  /* ---------- print: open every answer ---------- */
  window.addEventListener("beforeprint", function () {
    Array.prototype.forEach.call(document.querySelectorAll("details.ans"), function (d) { d.open = true; });
  });

  /* ---------- SQL playground ---------- */
  var editor = document.getElementById("sql-editor");
  var statusEl = document.getElementById("sql-status");
  var resultEl = document.getElementById("sql-result");
  var schemaEl = document.getElementById("sql-schema");
  var SQL = null, db = null, dbBytes = null;

  function b64ToBytes(b64) {
    var bin = atob(b64), len = bin.length, out = new Uint8Array(len);
    for (var i = 0; i < len; i++) out[i] = bin.charCodeAt(i);
    return out;
  }

  function setStatus(cls, text) {
    if (!statusEl) return;
    statusEl.className = cls;
    statusEl.textContent = text;
  }

  function renderSchema() {
    if (!db || !schemaEl) return;
    var r = db.exec("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name");
    var tables = r.length ? r[0].values.map(function (v) { return v[0]; }) : [];
    var html = "";
    tables.forEach(function (t) {
      var cols = db.exec("PRAGMA table_info('" + t + "')");
      var names = cols.length ? cols[0].values.map(function (v) { return v[1] + (v[5] ? " (PK)" : ""); }) : [];
      html += "<div><b>" + t + "</b>：" + names.join(", ") + "</div>";
    });
    schemaEl.innerHTML = html;
  }

  function escapeHtml(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  function renderTable(r, label) {
    var th = r.columns.map(function (c) { return "<th>" + escapeHtml(c) + "</th>"; }).join("");
    var rows = r.values.slice(0, 200).map(function (row) {
      return "<tr>" + row.map(function (v) {
        return "<td>" + (v === null ? "<span class=\"muted\">NULL</span>" : escapeHtml(v)) + "</td>";
      }).join("") + "</tr>";
    }).join("");
    var more = r.values.length > 200 ? "<p class=\"muted\">… 共 " + r.values.length + " 行，只显示前 200 行</p>" : "";
    return (label ? "<p class=\"muted\">" + label + "返回 " + r.values.length + " 行</p>" : "") +
      "<table class=\"tbl result\"><thead><tr>" + th + "</tr></thead><tbody>" + rows + "</tbody></table>" + more;
  }

  /* split a script into statements, ignoring ';' inside strings and comments */
  function splitStatements(sql) {
    var out = [], cur = "", i = 0, n = sql.length, state = "normal";
    while (i < n) {
      var ch = sql.charAt(i), nx = sql.charAt(i + 1);
      if (state === "line") {
        cur += ch;
        if (ch === "\n") { state = "normal"; }
        i++; continue;
      }
      if (state === "block") {
        if (ch === "*" && nx === "/") { cur += ch + nx; i += 2; state = "normal"; continue; }
        cur += ch; i++; continue;
      }
      if (state === "single") {
        if (ch === "'") {
          if (nx === "'") { cur += ch + nx; i += 2; continue; }
          state = "normal";
        }
        cur += ch; i++; continue;
      }
      if (state === "double") {
        if (ch === '"') {
          if (nx === '"') { cur += ch + nx; i += 2; continue; }
          state = "normal";
        }
        cur += ch; i++; continue;
      }
      if (ch === "-" && nx === "-") { state = "line"; cur += ch + nx; i += 2; continue; }
      if (ch === "/" && nx === "*") { state = "block"; cur += ch + nx; i += 2; continue; }
      if (ch === "'") { state = "single"; cur += ch; i++; continue; }
      if (ch === '"') { state = "double"; cur += ch; i++; continue; }
      if (ch === ";") { out.push(cur); cur = ""; i++; continue; }
      cur += ch; i++;
    }
    if (cur.trim()) { out.push(cur); }
    return out.map(function (s) { return s.trim(); }).filter(function (s) {
      return s.replace(/--[^\n]*/g, "").replace(/\/\*[\s\S]*?\*\//g, "").trim().length > 0;
    });
  }

  /* run the per-question environment setup (e.g. drop the table a CREATE question is about) */
  function runPrep(qid) {
    if (!db) { return { count: 0, failed: ["数据库还在加载"] }; }
    var q = (typeof SQLQ !== "undefined" && SQLQ[qid]) ? SQLQ[qid] : null;
    if (!q || !q.prep || !q.prep.length) { return { count: 0, failed: [] }; }
    var failed = [];
    q.prep.forEach(function (s) {
      try { db.exec(s); } catch (e) { failed.push(e.message); }
    });
    return { count: q.prep.length, failed: failed };
  }

  function runSql() {
    if (!db) { setStatus("err", "数据库还在加载，请稍候。"); return; }
    var sql = editor.value;
    if (!sql.trim()) { setStatus("err", "请先输入 SQL。"); return; }
    var stmts = splitStatements(sql);
    if (!stmts.length) { setStatus("err", "没有可执行的语句。"); return; }
    var html = "", okCount = 0, errCount = 0, totalRows = 0;
    stmts.forEach(function (stmt, idx) {
      var label = stmts.length > 1 ? "语句 " + (idx + 1) + "：" : "";
      try {
        var res = db.exec(stmt);
        okCount++;
        if (!res.length) {
          html += "<p class=\"muted\">" + (label || "") + "执行成功（没有返回结果集）。</p>";
        } else {
          res.forEach(function (r) {
            totalRows += r.values.length;
            html += renderTable(r, label);
          });
        }
      } catch (e) {
        errCount++;
        html += "<div class=\"stmt-error\"><b>" + (label || "错误：") + "</b>" + escapeHtml(e.message) +
          "<pre class=\"code\">" + escapeHtml(stmt) + "</pre></div>";
      }
    });
    resultEl.innerHTML = html;
    if (errCount) {
      setStatus("err", "执行完成：" + okCount + " 条成功、" + errCount + " 条出错（共 " + stmts.length + " 条语句）。出错的那条不影响其余语句。");
    } else {
      setStatus("ok", "执行成功：" + stmts.length + " 条语句，共返回 " + totalRows + " 行。");
    }
  }

  function resetDb() {
    if (!SQL || !dbBytes) return;
    if (db) db.close();
    db = new SQL.Database(dbBytes);
    db.run("PRAGMA foreign_keys = ON;");
    resultEl.innerHTML = "";
    renderSchema();
    setStatus("ok", "数据库已重置为初始状态。");
  }

  function initSql() {
    if (typeof initSqlJs !== "function") {
      setStatus("err", "sql.js 未能加载（文件可能被截断）。");
      return;
    }
    initSqlJs().then(function (mod) {
      SQL = mod;
      dbBytes = b64ToBytes(DB_B64);
      db = new SQL.Database(dbBytes);
      db.run("PRAGMA foreign_keys = ON;");
      renderSchema();
      setStatus("ok", "练习库已就绪。写完 SQL 后点「运行」或按 Ctrl/⌘ + Enter。");
    }).catch(function (e) {
      setStatus("err", "数据库初始化失败：" + e.message);
    });
  }

  var runBtn = document.getElementById("sql-run");
  if (runBtn) runBtn.addEventListener("click", runSql);
  var resetBtn = document.getElementById("sql-reset");
  if (resetBtn) resetBtn.addEventListener("click", resetDb);
  var clearBtn = document.getElementById("sql-clear");
  if (clearBtn) clearBtn.addEventListener("click", function () {
    editor.value = "";
    resultEl.innerHTML = "";
    setStatus("ok", "已清空。");
    editor.focus();
  });

  if (editor) {
    editor.addEventListener("keydown", function (ev) {
      if ((ev.metaKey || ev.ctrlKey) && ev.key === "Enter") {
        ev.preventDefault();
        runSql();
      }
    });
  }

  function scrollToPanel() {
    var panel = document.getElementById("sqlpanel");
    if (panel) panel.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  Array.prototype.forEach.call(document.querySelectorAll(".load-q"), function (b) {
    b.addEventListener("click", function () {
      var qid = b.getAttribute("data-qid");
      var q = (typeof SQLQ !== "undefined" && SQLQ[qid]) ? SQLQ[qid] : null;
      if (!q) return;
      var prompt = (q.prompt_en || "").split("\n").map(function (l) { return "-- " + l; }).join("\n");
      editor.value = "-- " + qid + "　" + (q.topic || "") + "\n" + prompt + "\n\n";
      resultEl.innerHTML = "";
      var prep = runPrep(qid);
      var prepMsg = prep.count ? "已先自动执行 " + prep.count + " 条环境准备语句" +
        (prep.failed.length ? "（其中 " + prep.failed.length + " 条失败）" : "") + "，跑完可点「重置数据库」恢复。" : "";
      setStatus("ok", "已载入题目 " + qid + "。" + prepMsg + "请在下方补全 SQL。");
      renderSchema();
      scrollToPanel();
      editor.focus();
    });
  });

  Array.prototype.forEach.call(document.querySelectorAll(".load-ans"), function (b) {
    b.addEventListener("click", function () {
      editor.value = b.getAttribute("data-sql") || "";
      resultEl.innerHTML = "";
      var prepA = runPrep(b.getAttribute("data-qid"));
      var prepMsgA = prepA.count ? "已先自动执行 " + prepA.count + " 条环境准备语句，跑完可点「重置数据库」恢复。" : "";
      setStatus("ok", "已载入参考答案。" + prepMsgA + "点「运行」查看结果。");
      renderSchema();
      scrollToPanel();
      editor.focus();
    });
  });

  initSql();
})();
