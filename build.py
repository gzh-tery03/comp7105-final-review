#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble the offline COMP7105 final-review study guide (single HTML file)."""
import base64, html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "COMP7105-final-review.html")


def load(name):
    p = os.path.join(HERE, name)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def esc(s):
    if s is None:
        return ""
    return html.escape(str(s), quote=True)


def searchable(text):
    t = re.sub(r"\s+", " ", str(text)).strip().lower()
    return ' data-s="%s" class="searchable"' % esc(t)


def block(text, inner, tag="div", extra=""):
    return "<%s%s%s>%s</%s>" % (tag, searchable(text), extra, inner, tag)


def render_terms(terms):
    rows = []
    for t in terms:
        txt = " ".join([t.get("zh",""), t.get("en",""), t.get("def",""), t.get("confuse","")])
        rows.append(block(txt, "<td><b>%s</b></td><td>%s</td><td>%s</td><td class=\"muted\">%s</td>" % (
            esc(t.get("zh")), esc(t.get("en")), esc(t.get("def")), esc(t.get("confuse"))), tag="tr"))
    return "<table class=\"tbl\"><thead><tr><th>中文</th><th>English</th><th>定义与边界</th><th>易混</th></tr></thead><tbody>%s</tbody></table>" % "".join(rows)


def render_principles(ps):
    out = []
    for p in ps:
        txt = " ".join([p.get("title",""), p.get("body",""), p.get("formula",""), p.get("conditions","")])
        inner = "<h4>%s</h4><p>%s</p>" % (esc(p.get("title")), esc(p.get("body")))
        if p.get("formula") and p.get("formula") != "—":
            inner += "<pre class=\"formula\">%s</pre>" % esc(p.get("formula"))
        if p.get("conditions"):
            inner += "<p class=\"cond\"><b>适用条件 / 局限：</b>%s</p>" % esc(p.get("conditions"))
        out.append(block(txt, inner, extra=' data-kind=\"principle\"'))
    return "<div class=\"cards\">%s</div>" % "".join(out)


def render_demo(d):
    if not d:
        return ""
    steps = "".join("<li>%s</li>" % esc(s) for s in d.get("steps", []))
    txt = " ".join([d.get("title","")] + d.get("steps", []) + [d.get("note","")])
    inner = "<h4>%s</h4><ol>%s</ol>" % (esc(d.get("title")), steps)
    if d.get("note"):
        inner += "<p class=\"cond\"><b>通法：</b>%s</p>" % esc(d.get("note"))
    return block(txt, inner, extra=' data-kind=\"demo\"')


def render_pitfalls(ps):
    rows = []
    for p in ps:
        txt = " ".join([p.get("wrong",""), p.get("why",""), p.get("right","")])
        rows.append(block(txt, "<td class=\"bad\">%s</td><td>%s</td><td class=\"good\">%s</td>" % (
            esc(p.get("wrong")), esc(p.get("why")), esc(p.get("right"))), tag="tr"))
    return "<table class=\"tbl pitfalls\"><thead><tr><th>常见错误</th><th>为什么错</th><th>正确判据</th></tr></thead><tbody>%s</tbody></table>" % "".join(rows)


def render_question(q):
    a = q.get("answer", {})
    txt = " ".join([q.get("prompt_en",""), q.get("topic",""), q.get("hint_zh",""),
                    a.get("answer_en",""), a.get("answer_zh",""), " ".join(a.get("steps_zh", []))])
    role_map = {"foundation": "基础", "mother": "母题", "variant": "变式"}
    role = role_map.get(q.get("role"), q.get("role", ""))
    head = "<div class=\"qhead\"><span class=\"qid\">%s</span><span class=\"badge role-%s\">%s</span>" % (
        esc(q.get("id")), esc(q.get("role")), esc(role))
    if q.get("topic"):
        head += "<span class=\"badge topic\">%s</span>" % esc(q.get("topic"))
    if q.get("marks"):
        head += "<span class=\"badge marks\">%d 分</span>" % int(q.get("marks"))
    head += "</div>"
    body = "<p class=\"prompt\">%s</p>" % esc(q.get("prompt_en")).replace("\n", "<br>")
    if q.get("mother_id"):
        tr = q.get("transformation", {})
        body += "<p class=\"muted\">变式自 %s · 改动：%s · 目的：%s</p>" % (
            esc(q.get("mother_id")), esc(tr.get("changes")), esc(tr.get("purpose")))
    if q.get("hint_zh"):
        body += "<p class=\"hint\"><b>提示：</b>%s</p>" % esc(q.get("hint_zh"))
    steps = "".join("<li>%s</li>" % esc(s) for s in a.get("steps_zh", []))
    ans = "<p><b>思路：</b>%s</p>" % esc(a.get("approach_zh"))
    if steps:
        ans += "<ol>%s</ol>" % steps
    if a.get("answer_zh"):
        ans += "<p><b>结论：</b>%s</p>" % esc(a.get("answer_zh"))
    if a.get("answer_en"):
        ans += "<div class=\"en\"><b>可写在考卷上的英文作答：</b><p>%s</p></div>" % esc(a.get("answer_en")).replace("\n", "<br>")
    if a.get("check_zh"):
        ans += "<p class=\"cond\"><b>自检：</b>%s</p>" % esc(a.get("check_zh"))
    if a.get("rubric"):
        rb = "".join("<tr><td>%s</td><td class=\"num\">%s</td></tr>" % (esc(r.get("criterion")), esc(r.get("marks"))) for r in a["rubric"])
        ans += "<table class=\"tbl rubric\"><thead><tr><th>得分点</th><th>分值</th></tr></thead><tbody>%s</tbody></table>" % rb
    asmt = q.get("assessment")
    if asmt:
        ans += "<p class=\"muted\">难度估计（教学估计，非实测）：先修 %s · 推理 %s · 抽象 %s · 迁移 %s · 表征 %s —— %s（置信度 %s）</p>" % (
            esc(asmt.get("prerequisites")), esc(asmt.get("reasoning")), esc(asmt.get("abstraction")),
            esc(asmt.get("transfer")), esc(asmt.get("representation")), esc(asmt.get("evidence")), esc(asmt.get("confidence")))
    inner = head + body + "<details class=\"ans\"><summary>查看答案</summary><div class=\"ansbody\">%s</div></details>" % ans
    return block(txt, inner, extra=' data-kind=\"question\" id=\"%s\"' % esc(q.get("id")))


def render_unit(u):
    scope_map = {"core": "考试核心", "prerequisite": "先修补充", "supplement": "拓展"}
    head = "<div class=\"uhead\"><h3>%s %s <span class=\"en-title\">%s</span></h3>" % (
        esc(u.get("id")), esc(u.get("title_zh")), esc(u.get("title_en")))
    head += "<p class=\"meta\"><span class=\"badge scope-%s\">%s</span>" % (esc(u.get("scope")), esc(scope_map.get(u.get("scope"), u.get("scope"))))
    if u.get("lecture"):
        head += "<span class=\"badge\">%s</span>" % esc(u.get("lecture"))
    if u.get("weight"):
        head += "<span class=\"badge marks\">%s</span>" % esc(u.get("weight"))
    if u.get("prerequisites"):
        head += "<span class=\"badge\">先修：%s</span>" % esc("、".join(u.get("prerequisites")))
    head += "</p></div>"
    parts = [head]
    if u.get("goals"):
        g = "".join("<li>%s</li>" % esc(x) for x in u["goals"])
        parts.append(block(" ".join(u["goals"]), "<h4>学完能做到什么</h4><ul>%s</ul>" % g, extra=' data-kind=\"goals\"'))
    if u.get("intuition"):
        parts.append(block(u["intuition"], "<h4>先建立直觉</h4><p>%s</p>" % esc(u["intuition"]), extra=' data-kind=\"intuition\"'))
    if u.get("terms"):
        parts.append("<h4>术语与概念</h4>" + render_terms(u["terms"]))
    if u.get("principles"):
        parts.append("<h4>原理与条件</h4>" + render_principles(u["principles"]))
    if u.get("demo"):
        parts.append("<h4>从示范到通法</h4>" + render_demo(u["demo"]))
    if u.get("pitfalls"):
        parts.append("<h4>易错辨析</h4>" + render_pitfalls(u["pitfalls"]))
    if u.get("questions"):
        qs = "".join(render_question(q) for q in u["questions"])
        parts.append("<h4 id=\"%s-q\">分层题组（%d 题）</h4>%s" % (esc(u.get("id")), len(u["questions"]), qs))
    if u.get("mastery"):
        items = "".join('<li><label><input type="checkbox" data-k="%s-%d"> %s</label></li>' % (esc(u.get("id")), i, esc(m)) for i, m in enumerate(u["mastery"]))
        parts.append(block(" ".join(u["mastery"]), "<h4>掌握核对</h4><ul class=\"check\">%s</ul>" % items, extra=' data-kind=\"mastery\"'))
    return '<section class="unit container" id="%s">%s</section>' % (esc(u.get("id")), "".join(parts))


def render_sql_question(q):
    a = q.get("verified", [])
    txt = " ".join([q.get("prompt_en",""), q.get("topic",""), q.get("hint_zh",""), q.get("sql",""), q.get("pitfalls_zh","")])
    role_map = {"foundation": "基础", "mother": "母题", "variant": "变式"}
    head = "<div class=\"qhead\"><span class=\"qid\">%s</span><span class=\"badge role-%s\">%s</span><span class=\"badge topic\">%s</span>" % (
        esc(q.get("id")), esc(q.get("role")), esc(role_map.get(q.get("role"), "")), esc(q.get("topic")))
    if q.get("marks"):
        head += "<span class=\"badge marks\">%d 分</span>" % int(q.get("marks"))
    head += "</div>"
    body = "<p class=\"prompt\">%s</p>" % esc(q.get("prompt_en")).replace("\n", "<br>")
    if q.get("hint_zh"):
        body += "<p class=\"hint\"><b>提示：</b>%s</p>" % esc(q.get("hint_zh"))
    if q.get("note_zh"):
        body += "<p class=\"cond\"><b>在练习器里怎么跑：</b>%s</p>" % esc(q.get("note_zh"))
    if q.get("dialect_note_zh"):
        body += "<p class=\"cond\"><b>方言提醒：</b>%s</p>" % esc(q.get("dialect_note_zh"))
    body += '<button class="btn load-q" data-qid="%s">在练习器中打开</button>' % esc(q.get("id"))
    ans = "<pre class=\"code\">%s</pre>" % esc(q.get("sql"))
    if q.get("pitfalls_zh"):
        ans += "<p class=\"cond\"><b>常见失分：</b>%s</p>" % esc(q.get("pitfalls_zh"))
    if a:
        res = []
        for r in a:
            if "error" in r:
                res.append("<p class=\"bad\">执行出错：%s</p>" % esc(r["error"]))
                continue
            if r.get("note"):
                res.append("<p class=\"muted\">%s</p>" % esc(r["note"]))
                continue
            if not r.get("columns"):
                res.append("<p class=\"muted\">（无返回行）</p>")
                continue
            th = "".join("<th>%s</th>" % esc(c) for c in r["columns"])
            trs = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % esc("" if v is None else v) for v in row) for row in r["rows"][:12])
            more = "" if len(r["rows"]) <= 12 else "<p class=\"muted\">… 共 %d 行</p>" % len(r["rows"])
            res.append("<table class=\"tbl result\"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>%s" % (th, trs, more))
        ans += "<p><b>参考答案在练习库上的实际结果：</b></p>" + "".join(res)
    ans += '<button class="btn load-ans" data-qid="%s" data-sql="%s">把参考答案载入练习器</button>' % (esc(q.get("id")), esc(q.get("sql")))
    inner = head + body + "<details class=\"ans\"><summary>查看参考答案与结果</summary><div class=\"ansbody\">%s</div></details>" % ans
    return block(txt, inner, extra=' data-kind=\"sqlq\" id=\"%s\"' % esc(q.get("id")))


def render_mock(m):
    qs = []
    for q in m.get("questions", []):
        a = q.get("answer", {})
        txt = " ".join([q.get("prompt_en",""), a.get("answer_en",""), a.get("answer_zh",""), " ".join(a.get("steps_zh", []))])
        head = "<div class=\"qhead\"><span class=\"qid\">%s</span><span class=\"badge marks\">%d 分</span><span class=\"badge\">%s</span></div>" % (
            esc(q.get("id")), int(q.get("marks", 0)), esc("、".join(q.get("unit_ids", []))))
        body = "<p class=\"prompt\">%s</p>" % esc(q.get("prompt_en")).replace("\n", "<br>")
        steps = "".join("<li>%s</li>" % esc(s) for s in a.get("steps_zh", []))
        ans = "<p><b>思路：</b>%s</p>" % esc(a.get("approach_zh"))
        if steps:
            ans += "<ol>%s</ol>" % steps
        if a.get("answer_zh"):
            ans += "<p><b>结论：</b>%s</p>" % esc(a.get("answer_zh"))
        if a.get("answer_en"):
            ans += "<div class=\"en\"><b>英文作答：</b><p>%s</p></div>" % esc(a.get("answer_en")).replace("\n", "<br>")
        if a.get("check_zh"):
            ans += "<p class=\"cond\"><b>自检：</b>%s</p>" % esc(a.get("check_zh"))
        if a.get("rubric"):
            rb = "".join("<tr><td>%s</td><td class=\"num\">%s</td></tr>" % (esc(r.get("criterion")), esc(r.get("marks"))) for r in a["rubric"])
            ans += "<table class=\"tbl rubric\"><thead><tr><th>得分点</th><th>分值</th></tr></thead><tbody>%s</tbody></table>" % rb
        qs.append(block(txt, head + body + "<details class=\"ans\"><summary>查看答案与评分点</summary><div class=\"ansbody\">%s</div></details>" % ans,
                        extra=' data-kind=\"mockq\"'))
    head = "<h3>%s</h3><p class=\"meta\">%s · %d 分钟 · %d 分</p><p class=\"muted\">%s</p>" % (
        esc(m.get("title_zh")), esc(m.get("title_en", "")), int(m.get("minutes", 120)), int(m.get("total_marks", 100)), esc(m.get("basis_zh")))
    return '<section class="unit container" id="%s">%s<h4>题目</h4>%s</section>' % (esc(m.get("id")), head, "".join(qs))


def main():
    meta = load("content/meta.json")
    units = []
    for f in ["content/units-u01-u04.json", "content/units-u05-u07-u12.json", "content/units-u08-u11.json", "content/units-u13-u15.json"]:
        d = load(f)
        if d:
            units.extend(d)
    units.sort(key=lambda u: u.get("id", ""))
    sqlq = load("sql/questions.json") or []
    mocks = load("content/mocks.json") or []

    db_path = os.path.join(HERE, "sql", "comp7105_practice.db")
    with open(db_path, "rb") as f:
        db_b64 = base64.b64encode(f.read()).decode("ascii")
    sqljs_path = os.path.join(HERE, ".build", "node_modules", "sql.js", "dist", "sql-wasm-inline.js")
    with open(sqljs_path, encoding="utf-8") as f:
        sqljs = f.read()

    print("units:", len(units), "sql questions:", len(sqlq), "mocks:", len(mocks))
    with open(os.path.join(HERE, "build_report.json"), "w", encoding="utf-8") as f:
        json.dump({"units": [u.get("id") for u in units],
                   "questions": sum(len(u.get("questions", [])) for u in units),
                   "sql_questions": len(sqlq),
                   "mocks": [m.get("id") for m in mocks]}, f, ensure_ascii=False, indent=1)

    return meta, units, sqlq, mocks, db_b64, sqljs


if __name__ == "__main__":
    main()