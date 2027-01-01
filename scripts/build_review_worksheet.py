#!/usr/bin/env python3
"""Generate docs/review-worksheet.md from data/services/.

One block per entry, grouped by review wave and service, with the current
responsibility sentences and the evidence quotes. Tick boxes by hand while
reviewing; sign-off is recorded in the YAML (`review.status` and
`review.reviewed_on`) and should never be edited from this worksheet.

Usage:
  python scripts/build_review_worksheet.py
"""

import datetime
import glob

import yaml

from review_queue import RECONFIRM, WAVES

OUTPUT = "docs/review-worksheet.md"

OVERALL_LABEL = {
    "aws": "AWS-owned",
    "customer": "Customer-owned",
    "shared": "Shared Responsibility",
    "not_stated": "Not stated",
    "model_provider": "Model provider",
}


def load_entries():
    entries = []
    for path in glob.glob("data/services/**/*.yaml", recursive=True):
        with open(path, encoding="utf-8") as f:
            entries.append(yaml.safe_load(f))
    return entries


def clean(text):
    return " ".join((text or "").split())


def render_entry(e):
    lines = []
    status = e["review"]["status"]
    checked = "x" if status == "human_reviewed" else " "
    meta = f"{OVERALL_LABEL.get(e['overall'], e['overall'])} · `{status}`"
    reviewed_on = e["review"].get("reviewed_on")
    if reviewed_on and status == "human_reviewed":
        meta += f" (reviewed {reviewed_on})"
    lines.append(f"- [{checked}] **`{e['service']}/{e['control']}`** — {meta}")
    r = e.get("responsibility") or {}
    if r.get("aws"):
        lines.append(f"  - **AWS:** {clean(r['aws'])}")
    if r.get("customer"):
        lines.append(f"  - **Customer:** {clean(r['customer'])}")
    for s in e.get("sources", []):
        lines.append(f"  - **Source:** <{s['url']}> — \"{clean(s.get('quote'))}\"")
    lines.append("")
    return lines


def render_wave(entries, wave):
    lines = []
    if wave == 0:
        want = set(RECONFIRM)
        sel = [e for e in entries if (e["service"], e["control"]) in want]
        title = "Re-confirm audit-changed entries"
        note = (
            "These entries were already `human_reviewed` before the 2026-12-02 "
            "attribution audit changed their wording (see "
            "`docs/responsibility-attribution-audit-2026-12-02.md`). They also "
            "appear in wave 7. Re-confirm the updated wording against the quotes "
            "before ticking."
        )
    else:
        services = set(WAVES[wave][1])
        sel = [e for e in entries if e["service"] in services]
        title = WAVES[wave][0]
        note = None

    lines.append(f"## Wave {wave} — {title} ({len(sel)} entries)")
    lines.append("")
    if note:
        lines.append(note)
        lines.append("")
    for e in sorted(sel, key=lambda x: (x["service"], x["control"])):
        lines.extend(render_entry(e))
    return lines


def main():
    entries = load_entries()
    today = datetime.date.today().isoformat()
    lines = [
        "# Review worksheet",
        "",
        f"Generated from `data/services/` on {today}. Regenerate with "
        "`python scripts/build_review_worksheet.py`.",
        "",
        "Use this as the reading checklist for the service pass. Review the "
        "rendered page for each service (`site` build: `/services/<id>/`), then "
        "record sign-off in the YAML by setting `review.status: human_reviewed` "
        "and `review.reviewed_on`. Never mark an entry reviewed without checking "
        "the quote and the ownership split. See `docs/review-guide.md`.",
        "",
        "Rubric per entry:",
        "",
        "1. **Quote** — verbatim, at most 200 characters, from the linked source, and it supports both sentences.",
        "2. **Actor** — who performs the action? AWS as provider must not claim a control the customer operates.",
        "3. **Owner type** — `shared` only when both sentences name a distinct part; otherwise the sole owner or `not_stated`.",
        "4. **Specificity** — names the concrete mechanism for this service.",
        "5. **Style** — AWS `provides/operates ... that enables ...`; customer `configures/manages/maintains ...`.",
        "6. **Sign-off** — only after 1–5 pass; do not change sources or quotes in a review PR.",
        "",
        "Legend: `[x]` = currently `human_reviewed`, `[ ]` = `draft`. Wave 0 entries are checked because they were reviewed before the audit; re-confirm them first.",
        "",
    ]
    for wave in [0] + sorted(WAVES):
        lines.extend(render_wave(entries, wave))

    with open(OUTPUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines).rstrip() + "\n")
    print(f"wrote {OUTPUT} ({len(entries)} entries)")


if __name__ == "__main__":
    main()
