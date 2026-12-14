#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble COMP7105-final-review.html from the content JSON files."""
import base64, html, json, os, re
from build import (esc, block, searchable, render_unit, render_question,
                   render_sql_question, render_mock, load, HERE, OUT)

SQL_GROUP_TITLES = {
    "SQL-1": "SQL-1 基础检索与建表",
    "SQL-2": "SQL-2 聚合与分组",
    "SQL-3": "SQL-3 连接",
    "SQL-4": "SQL-4 子查询",
    "SQL-5": "SQL-5 整题演练（往年 Q5 同构）",
    "SQL-6": "SQL-6 约束与数据修改",
}


def nav_html(units, mocks, sqlq):
    out = ['<h1>COMP7105 复习学案</h1><div class="sub">Business Data Analytics · 12/17 19:00 考试</div>']
    out.append('<div class="grp">开始</div>')
    out.append('<a href="#overview">概览与使用说明</a>')
    out.append('<a href="#blueprint">考试蓝图与答题策略</a>')
    out.append('<a href="#plan">6 天复习计划</a>')
    out.append('<a href="#templates">答题模板</a>')
    out.append('<a href="#routes">题干关键词检索</a>')
    out.append('<div class="grp">知识单元</div>')
    for u in units:
        out.append('<a class="sub-link" href="#%s">%s %s</a>' % (esc(u.get("id")), esc(u.get("id")), esc(u.get("title_zh"))))
    out.append('<div class="grp">SQL 实操（30 分）</div>')
    out.append('<a href="#sql">练习器与题库</a>')
    groups = []
    for q in sqlq:
        if q.get("unit") not in groups:
            groups.append(q.get("unit"))
    for g in groups:
        out.append('<a class="sub-link" href="#%s">%s</a>' % (esc(g), esc(SQL_GROUP_TITLES.get(g, g))))
    out.append('<a href="#sql-sites">课堂网站练习路线</a>')
    if mocks:
        out.append('<div class="grp">原创模拟卷</div>')
        for m in mocks:
            out.append('<a href="#%s">%s</a>' % (esc(m.get("id")), esc(m.get("title_zh"))))
    out.append('<div class="grp">附录</div>')
    out.append('<a href="#formula">公式速查</a>')
    out.append('<a href="#glossary">中英术语表</a>')
    out.append('<a href="#checklist">掌握核对表</a>')
    out.append('<a href="#errata">来源、缺口与勘误</a>')
    return "".join(out)


def overview_html(meta):
    e = meta["exam"]
    rows = "".join(block(w["topic"] + " " + w["marks"],
        "<td>%s</td><td class=\"num\">%s</td><td>%s</td>" % (esc(w["topic"]), esc(w["marks"]), esc("、".join(w["units"]))), tag="tr")
        for w in e["weights"])
    tbl = "<table class=\"tbl\"><thead><tr><th>板块</th><th>分值</th><th>对应单元</th></tr></thead><tbody>%s</tbody></table>" % rows
    inner = """
      <h2 id="overview">概览与使用说明</h2>
      <div class="disclaimer">
        <h4>AI 生成内容声明（请先读这一段）</h4>
        <p>本学案的<b>全部内容</b>——知识讲解、题目、参考答案、评分点、模拟卷、勘误分析、复习计划——均由 <b>MiniMax-M4</b> 生成，<b>仅供复习参考</b>。它<b>不能贴合、也不代表最终的期末考题</b>，不能替代课件、任课教师的说明和课堂要求。</p>
        <p>内容依据本学期课件与往年考卷整理；课程讲义、往年考卷及其标准答案的版权归原课程教师与学校所有。凡是学案与课件或教师口径不一致的地方，<b>一律以课件和教师要求为准</b>。</p>
      </div>
      <p>这份学案覆盖 COMP7105（Business Data Analytics）期末全部考点：概率与统计、数据预处理、线性回归、感知机与神经网络、SVM、KNN、无监督聚类、数据可视化，以及占 30 分的 SQL 数据管理。</p>
      <div class="note"><b>怎么用：</b>先看「考试蓝图」知道每一块考多少分，再按「6 天计划」推进。每个单元都是同一个结构：学完能做到什么 → 直觉 → 术语 → 原理 → 示范 → 易错点 → 6 道分层题（答案折叠）→ 掌握核对。题目先自己做，再展开答案对照；SQL 部分直接在内置练习器里写语句、跑结果。</div>
      <div class="ok-box"><b>配套文件（克隆仓库后可见；只下载这份 HTML 也能完整使用）：</b>
        <div class="kv">
          <div>sql/comp7105_practice.db</div><div>本地 SQLite 练习库（<b>已内嵌在这份 HTML 里</b>；需要单独文件时运行 <code>python sql/build_db.py</code> 生成，可用 DB Browser for SQLite 打开）</div>
          <div>sql/setup.sql</div><div>重建练习库用的建表与插入语句</div>
          <div>sql/questions.json</div><div>32 道 SQL 题的题干、参考答案与实际执行结果</div>
          <div>sql/make_questions.py</div><div>重新生成并校验题库（会真的执行每条参考答案）</div>
          <div>content/*.json</div><div>学案的可编辑内容源，改完重新跑 assemble.py 即可</div>
        </div>
      </div>
      <h2 id="blueprint">考试蓝图与答题策略</h2>
      <p class="meta">考试时间：%s · 形式：%s</p>
      %s
      <p class="muted">%s</p>
      <h4>考场上的三条原则</h4>
      <ol>
        <li><b>概念题先给定义再给判断。</b>课件和往年官方答案的写法都是「先写一句定义 → 再答 Yes/No 并说明理由」。只写结论拿不到满分。</li>
        <li><b>计算题写过程，不只写结果。</b>感知机、K-Means、Mann-Whitney、t 检验都按表格或步骤写；即使最后一步算错，前面的得分点仍然有效。</li>
        <li><b>SQL 先写骨架再补条件。</b>FROM/JOIN → WHERE → GROUP BY → HAVING → ORDER BY，按这个顺序写不容易漏；写完检查有没有把业务词（如「被录取」）转成 Status = 'Accepted'。</li>
      </ol>
      <div class="note"><b>关于往年官方答案：</b>2024/25 两份卷子的官方答案里有 4 处与课件规则或题目数据不一致（Mann-Whitney 的判断方向、K-Means 距离表、感知机一个中间值、ReLU 截断）。学案在对应单元和「来源、缺口与勘误」里都写明了，<b>考场上以课件规则和题目数据为准</b>。</div>
      <h2 id="plan">6 天复习计划</h2>
      %s
    """ % (esc(e["when"]), esc(e["format"]), tbl, esc(e["note"]), plan_html(meta))
    return inner


def templates_html(meta):
    out = ['<h2 id="templates">答题模板（怎么写才能拿分）</h2>',
           '<p class="muted">把每类题的作答顺序固定下来，考场上照着骨架填内容，不容易漏要点。</p>']
    for t in meta.get("templates", []):
        steps = "".join("<li>%s</li>" % esc(re.sub(r"^[①②③④⑤⑥⑦⑧]\s*", "", s)) for s in t["skeleton"])
        txt = t["name"] + " " + " ".join(t["skeleton"]) + " " + t.get("example", "")
        inner = "<h4>%s</h4><ol>%s</ol>" % (esc(t["name"]), steps)
        if t.get("example"):
            inner += "<div class=\"en\"><b>本课程示范：</b><p>%s</p></div>" % esc(t["example"]).replace("\n", "<br>")
        out.append(block(txt, inner, extra=' data-kind="template"'))
    return "".join(out)


def plan_html(meta):
    out = []
    for p in meta["plan"]:
        items = "".join("<li>%s</li>" % esc(t) for t in p["tasks"])
        txt = p["day"] + " " + p["title"] + " " + " ".join(p["tasks"])
        out.append(block(txt, "<h4>%s · %s</h4><ul>%s</ul>" % (esc(p["day"]), esc(p["title"]), items), extra=' data-kind="plan"'))
    return "".join(out)


def routes_html(meta):
    rows = []
    for r in meta["routes"]:
        txt = " ".join([r["kw_zh"], r["kw_en"], r["family"], r["distinguish"], r["first_step"]])
        links = " ".join('<a href="#%s">%s</a>' % (esc(t), esc(t)) for t in r["targets"])
        rows.append(block(txt, "<td><b>%s</b><div class=\"muted\">%s</div></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td>" % (
            esc(r["kw_zh"]), esc(r["kw_en"]), esc(r["family"]), esc(r["distinguish"]), esc(r["first_step"]), links), tag="tr"))
    return """
      <h2 id="routes">题干关键词检索</h2>
      <p class="muted">看到题目里的这些词，先判断属于哪一类题、怎么排除相似题、第一步做什么。点最后一列可以跳到对应单元。</p>
      <table class="tbl"><thead><tr><th>题干关键词</th><th>题型</th><th>如何排除相似题</th><th>第一步</th><th>去这里</th></tr></thead><tbody>%s</tbody></table>
    """ % "".join(rows)


def sql_section_html(sqlq, meta):
    groups = {}
    for q in sqlq:
        groups.setdefault(q.get("unit"), []).append(q)
    parts = ["""
      <h2 id="sql">SQL 实操（30 分）</h2>
      <p>这一部分是全卷最重的板块。下面的练习器把本地 SQLite 练习库直接装进了这份 HTML：<b>不用安装任何东西</b>，双击文件就能写 SQL、跑结果、展开参考答案。练习器在浏览器里运行，Windows / macOS / Linux 的 Chrome、Edge、Firefox、Safari 都可以用。库里的表和往年卷 Q5 完全同名同结构（prischools / secschools / students / applications），另外还有课件 L10/L11 用过的 HR 表（Department / Employee / Skill / EmployeeSkill / Project）。</p>
      <div id="sqlpanel">
        <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-bottom:8px">
          <button class="btn primary" id="sql-run">运行（Ctrl/⌘ + Enter）</button>
          <button class="btn" id="sql-reset">重置数据库</button>
          <button class="btn" id="sql-clear">清空</button>
          <span class="muted">练习器是 SQLite 方言；课件里的写法在 MySQL / PostgreSQL 同样通用。</span>
        </div>
        <textarea id="sql-editor" spellcheck="false">-- 在这里写 SQL，然后点「运行」
SELECT * FROM secschools;</textarea>
        <div id="sql-status"></div>
        <div id="sql-result"></div>
        <h4>库里的表</h4>
        <div class="schema" id="sql-schema">加载中…</div>
      </div>
      <div class="note"><b>做题方式：</b>每道题下面有「在练习器中打开」——点它会把题目载入上面的编辑框，你补全 SQL 后运行；做不出来再展开「查看参考答案与结果」。<b>先自己写，再看答案</b>，SQL 靠看是学不会的。</div>
      <div class="note"><b>方言差异（重要）：</b>练习器用的是 SQLite。课件和考卷用的是标准 SQL（老师上课用的 playground 是 PostgreSQL），两者绝大多数写法一致，但有三点要注意：
        <ul>
          <li><code>ALTER TABLE ... ADD CONSTRAINT</code>：SQLite <b>不支持</b>，标准 SQL / PostgreSQL / MySQL 支持。涉及它的题（SQL6-Q02、SQL6-Q05(a)）只能写、不能跑。</li>
          <li><code>FULL OUTER JOIN</code> / <code>RIGHT JOIN</code>：新版 SQLite（3.39+）支持，旧版本不支持；课件讲过，考试可能会考概念。</li>
          <li>字符串拼接：SQLite / PostgreSQL 用 <code>||</code>，MySQL 用 <code>CONCAT()</code>；课件和考卷没有用到拼接。</li>
        </ul>
      </div>
    """]
    for g in sorted(groups.keys()):
        qs = "".join(render_sql_question(q) for q in groups[g])
        parts.append('<h3 id="%s" class="container">%s</h3>%s' % (esc(g), esc(SQL_GROUP_TITLES.get(g, g)), qs))
    sites = meta["sql_sites"]
    cf = sites["casefiles"]
    rows = "".join(block(s["title"] + " " + s["concepts"],
        "<td class=\"num\">%d</td><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td>" % (
            s["no"], esc(s["title"]), esc(s["tables"]), esc(s["concepts"]), esc(s["verdict"])), tag="tr")
        for s in cf["seasons"])
    pg = sites["playground"]
    use = "".join("<li>%s</li>" % esc(x) for x in pg["use"])
    parts.append("""
      <h2 id="sql-sites">课堂网站练习路线</h2>
      <p>老师上课用的两个网站都能继续用，但要知道<b>哪些部分在考纲内</b>。</p>
      <h3>%s</h3>
      <p>%s（%s）</p>
      <table class="tbl"><thead><tr><th>#</th><th>赛季</th><th>用到的表</th><th>训练内容</th><th>是否必做</th></tr></thead><tbody>%s</tbody></table>
      <p class="cond"><b>路线建议：</b>%s</p>
      <h3>%s</h3>
      <p>%s（%s）</p>
      <ul>%s</ul>
      <p class="cond"><b>注意：</b>%s</p>
    """ % (esc(cf["name"]), esc(cf["note"]), esc(cf["engine"]), rows, esc(cf["route"]),
           esc(pg["name"]), esc(pg["note"]), esc(pg["engine"]), use, esc(pg["caution"])))
    return "".join(parts)


def formula_html(meta):
    out = ['<h2 id="formula">公式速查</h2>',
           '<p class="muted">前四组是考卷公式表上的内容（2024/25 A 卷附录），最后一组是课件补充、公式表没有但可能用得上的。</p>']
    for g in meta["formulas"]:
        rows = "".join(block(i["name"] + " " + i["f"],
            "<td>%s</td><td><code>%s</code></td>" % (esc(i["name"]), esc(i["f"])), tag="tr") for i in g["items"])
        out.append('<h4>%s</h4><table class="tbl"><thead><tr><th>名称</th><th>公式</th></tr></thead><tbody>%s</tbody></table>' % (esc(g["group"]), rows))
    return "".join(out)


def glossary_html(units):
    seen = set()
    rows = []
    for u in units:
        for t in u.get("terms", []):
            key = (t.get("zh"), t.get("en"))
            if key in seen:
                continue
            seen.add(key)
            txt = " ".join([t.get("zh",""), t.get("en",""), t.get("def",""), t.get("confuse","")])
            rows.append(block(txt, "<td><b>%s</b></td><td>%s</td><td>%s</td><td class=\"muted\">%s</td><td><a href=\"#%s\">%s</a></td>" % (
                esc(t.get("zh")), esc(t.get("en")), esc(t.get("def")), esc(t.get("confuse")), esc(u.get("id")), esc(u.get("id"))), tag="tr"))
    return """
      <h2 id="glossary">中英术语表</h2>
      <p class="muted">按单元整理的术语汇总；考试是英文卷，英文列要能默写。</p>
      <table class="tbl"><thead><tr><th>中文</th><th>English</th><th>定义</th><th>易混</th><th>单元</th></tr></thead><tbody>%s</tbody></table>
    """ % "".join(rows)


def checklist_html(units):
    out = ['<h2 id="checklist">掌握核对表</h2>',
           '<p class="muted">勾选状态保存在本机浏览器里（换电脑或清缓存会丢）。每一条都对应一个能自测的行为，不是「看过了」。</p>']
    for u in units:
        items = "".join('<li><label><input type="checkbox" data-k="g-%s-%d"> %s</label></li>' % (esc(u.get("id")), i, esc(m))
                        for i, m in enumerate(u.get("mastery", [])))
        if not items:
            continue
        txt = " ".join(u.get("mastery", []))
        out.append(block(txt, "<h4>%s %s</h4><ul class=\"check\">%s</ul>" % (esc(u.get("id")), esc(u.get("title_zh")), items), extra=' data-kind="mastery"'
                        ))
    return "".join(out)


def errata_html(meta):
    out = ['<h2 id="errata">来源、缺口与勘误</h2>',
           '<p class="muted">这一节说明学案的内容从哪来、哪些地方课件没讲、以及往年官方答案里我核对出的问题。</p>',
           '<h4>资料来源</h4>',
           '<ul><li>讲义：L1 概率、L2–L4 统计、L5 数据预处理与线性回归、L6 多元回归/感知机/神经网络、L8 SVM 与 k-NN、L9 无监督学习、L10–L11 数据管理、L12 可视化（均为本学期课件）。</li>',
           '<li>往年卷：2024/25 期末 A 卷与 B 卷（含官方答案）、2026/27 期中测验（含答案）。</li>',
           '<li>公式表：2024/25 A 卷附录（统计 + 数据挖掘两部分）。</li></ul>']
    for e in meta["errata"]:
        txt = " ".join([e["title"], e["detail"], e["advice"]])
        out.append(block(txt, "<h4>%s</h4><p>%s</p><p class=\"cond\"><b>考场应对：</b>%s</p>" % (esc(e["title"]), esc(e["detail"]), esc(e["advice"])),
                        extra=' data-kind="errata"'))
    return "".join(out)


def main():
    meta = load("content/meta.json")
    units = []
    for f in ["content/units-u01-u04.json", "content/units-u05-u07-u12.json",
              "content/units-u08-u11.json", "content/units-u13-u15.json"]:
        d = load(f)
        if d:
            units.extend(d)
    units.sort(key=lambda u: u.get("id", ""))
    sqlq = load("sql/questions.json") or []
    mocks = load("content/mocks.json") or []

    db_path = os.path.join(HERE, "sql", "comp7105_practice.db")
    if not os.path.exists(db_path):
        raise SystemExit("找不到 sql/comp7105_practice.db：请先运行 python3 sql/build_db.py 生成练习库")
    with open(db_path, "rb") as f:
        db_b64 = base64.b64encode(f.read()).decode("ascii")
    sqljs_candidates = [
        os.path.join(HERE, ".build", "node_modules", "sql.js", "dist", "sql-wasm-inline.js"),
        os.path.join(HERE, "node_modules", "sql.js", "dist", "sql-wasm-inline.js"),
    ]
    sqljs_path = next((p for p in sqljs_candidates if os.path.exists(p)), None)
    if sqljs_path is None:
        raise SystemExit("找不到 sql.js：请先运行 npm install sql.js@1（或 npm install --prefix .build sql.js@1）")
    with open(sqljs_path, encoding="utf-8") as f:
        sqljs = f.read()
    with open(os.path.join(HERE, "assets", "style.css"), encoding="utf-8") as f:
        css = f.read()
    with open(os.path.join(HERE, "assets", "app.js"), encoding="utf-8") as f:
        appjs = f.read()

    sqlq_map = {q["id"]: {"topic": q.get("topic"), "prompt_en": q.get("prompt_en"),
                           "prep": q.get("prep_sql", [])} for q in sqlq}

    body = []
    body.append(overview_html(meta))
    body.append(templates_html(meta))
    body.append(routes_html(meta))
    body.append("<h2 id=\"units\">知识单元</h2>")
    body.append("<p class=\"muted\">按先修顺序排列：概率与统计 → 数据预处理 → 回归 → 感知机与神经网络 → SVM / KNN / 聚类 → 可视化 → 数据库与 SQL。每个单元 6 道题（2 基础 + 1 母题 + 3 变式）。</p>")
    for u in units:
        body.append(render_unit(u))
    body.append(sql_section_html(sqlq, meta))
    if mocks:
        body.append('<h2 id="mocks">原创模拟卷</h2><p class="muted">以下两套卷是按你提供的分值分布原创的练习卷，不是真实考题，也不代表今年一定会这样考。每套先限时做完，再展开答案对照评分点。</p>')
        for m in mocks:
            body.append(render_mock(m))
    body.append(formula_html(meta))
    body.append(glossary_html(units))
    body.append(checklist_html(units))
    body.append(errata_html(meta))

    doc = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>COMP7105 期末复习学案 · Business Data Analytics</title>
<style>%s</style>
</head>
<body>
<div id="app">
<nav id="nav">%s</nav>
<main id="main">
<div id="top">
  <input id="search" type="search" placeholder="搜索知识点、英文术语、题号、答案里的关键词（例如 Mann-Whitney、HAVING、代价函数、U07-Q03）">
  <div style="display:flex;justify-content:space-between;align-items:center">
    <div id="searchinfo"></div>
    <button class="btn" id="toggle-all">展开全部答案</button>
  </div>
</div>
%s
</main>
</div>
<a id="toc-top" href="#overview" title="回到顶部">↑</a>
<script>%s</script>
<script>var DB_B64="%s"; var SQLQ=%s;</script>
<script>%s</script>
</body>
</html>""" % (css, nav_html(units, mocks, sqlq), "".join(body), sqljs, db_b64,
                 json.dumps(sqlq_map, ensure_ascii=False), appjs)

    with open(OUT, "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", OUT, "%.1f MB" % (os.path.getsize(OUT) / 1024 / 1024))
    print("units", len(units), "questions", sum(len(u.get("questions", [])) for u in units),
          "sql", len(sqlq), "mocks", len(mocks))


if __name__ == "__main__":
    main()