#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate the study-guide content files before assembling the HTML."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ERRORS, WARNS = [], []


def err(msg):
    ERRORS.append(msg)


def warn(msg):
    WARNS.append(msg)


def load(p):
    with open(os.path.join(HERE, p), encoding="utf-8") as f:
        return json.load(f)


def check_question(q, where, seen_ids):
    qid = q.get("id")
    if not qid:
        err("%s: question without id" % where)
        return
    if qid in seen_ids:
        err("duplicate question id %s" % qid)
    seen_ids.add(qid)
    for f in ["role", "level", "kind", "prompt_en", "hint_zh"]:
        if not q.get(f):
            err("%s: missing %s" % (qid, f))
    a = q.get("answer") or {}
    for f in ["approach_zh", "answer_zh", "answer_en", "check_zh"]:
        if not a.get(f):
            err("%s: answer missing %s" % (qid, f))
    if not a.get("steps_zh"):
        err("%s: answer.steps_zh is empty" % qid)
    marks = q.get("marks")
    rubric = a.get("rubric") or []
    if marks is None:
        err("%s: missing marks" % qid)
    elif not rubric:
        warn("%s: no rubric" % qid)
    else:
        total = sum(r.get("marks", 0) for r in rubric)
        if total != marks:
            err("%s: rubric sums to %s but marks = %s" % (qid, total, marks))
    if not q.get("assessment"):
        warn("%s: no assessment" % qid)


def main():
    units = []
    for f in ["content/units-u01-u04.json", "content/units-u05-u07-u12.json",
              "content/units-u08-u11.json", "content/units-u13-u15.json"]:
        if not os.path.exists(os.path.join(HERE, f)):
            err("missing file %s" % f)
            continue
        try:
            units.extend(load(f))
        except Exception as e:
            err("%s: invalid JSON (%s)" % (f, e))
    units.sort(key=lambda u: u.get("id", ""))
    ids = [u.get("id") for u in units]
    if len(set(ids)) != len(ids):
        err("duplicate unit ids: %s" % ids)
    seen_q = set()
    for idx, u in enumerate(units):
        uid = u.get("id", "?")
        for f in ["id", "title_zh", "title_en", "scope", "lecture", "goals", "intuition",
                  "terms", "principles", "demo", "pitfalls", "questions", "mastery"]:
            if not u.get(f):
                err("%s: missing %s" % (uid, f))
        for p in u.get("prerequisites", []):
            if p not in ids:
                err("%s: prerequisite %s does not exist" % (uid, p))
            elif ids.index(p) >= idx:
                err("%s: prerequisite %s is not earlier" % (uid, p))
        if len(u.get("terms", [])) < 4:
            warn("%s: only %d terms" % (uid, len(u.get("terms", []))))
        if len(u.get("principles", [])) < 3:
            warn("%s: only %d principles" % (uid, len(u.get("principles", []))))
        if len(u.get("pitfalls", [])) < 3:
            warn("%s: only %d pitfalls" % (uid, len(u.get("pitfalls", []))))
        qs = u.get("questions", [])
        roles = [q.get("role") for q in qs]
        if roles.count("foundation") != 2 or roles.count("mother") != 1 or roles.count("variant") != 3:
            warn("%s: roles are %s (expected 2 foundation / 1 mother / 3 variant)" % (uid, roles))
        mothers = {q.get("id") for q in qs if q.get("role") == "mother"}
        for q in qs:
            check_question(q, uid, seen_q)
            if q.get("role") == "variant":
                if q.get("mother_id") not in mothers:
                    err("%s: variant mother_id %s not found in unit" % (q.get("id"), q.get("mother_id")))
                if not q.get("transformation"):
                    err("%s: variant without transformation" % q.get("id"))

    # mocks
    mp = os.path.join(HERE, "content", "mocks.json")
    if os.path.exists(mp):
        mocks = load("content/mocks.json")
        for m in mocks:
            mid = m.get("id", "?")
            total = 0
            for q in m.get("questions", []):
                check_question(q, mid, seen_q)
                if not q.get("unit_ids"):
                    err("%s: question without unit_ids" % q.get("id"))
                total += q.get("marks", 0)
            if total != m.get("total_marks"):
                err("%s: question marks sum to %s but total_marks = %s" % (mid, total, m.get("total_marks")))
            if len(m.get("questions", [])) != 9:
                warn("%s: %d questions (blueprint expects 9)" % (mid, len(m.get("questions", []))))
    else:
        warn("content/mocks.json not found")

    # sql questions
    sp = os.path.join(HERE, "sql", "questions.json")
    if os.path.exists(sp):
        sqlq = load("sql/questions.json")
        sids = set()
        for q in sqlq:
            if q.get("id") in sids:
                err("duplicate sql question id %s" % q.get("id"))
            sids.add(q.get("id"))
            for r in q.get("verified", []):
                if "error" in r:
                    err("%s: reference solution failed: %s" % (q.get("id"), r["error"]))
            if not q.get("sql"):
                err("%s: no reference sql" % q.get("id"))
    else:
        err("sql/questions.json missing")

    print("units: %d, questions: %d" % (len(units), len(seen_q)))
    print("ERRORS: %d" % len(ERRORS))
    for e in ERRORS:
        print("  [E]", e)
    print("WARNINGS: %d" % len(WARNS))
    for w in WARNS:
        print("  [W]", w)
    return 1 if ERRORS else 0


if __name__ == "__main__":
    sys.exit(main())