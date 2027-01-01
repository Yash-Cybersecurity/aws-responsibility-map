#!/usr/bin/env python3
"""Heuristic style lint for responsibility wording.

Checks the phrasing conventions agreed for the 2026-12-02 attribution audit:

  STYLE001  Customer sentence in a shared/customer-owned entry starts with an
            imperative verb ("Scan and remediate ...") instead of describing
            what the customer does ("Scans and remediates ...").
  STYLE002  AWS sentence in a shared entry opens with a control/operate verb
            ("Configure", "Monitor", "Enforce", ...). Confirm that AWS really
            performs that control; if AWS only provides the capability it
            should read "Provides/Operates ... that enables ...".

Both rules are warnings, not proof of a defect: an AWS sentence such as
"Enforces the minimum and maximum group size" is a valid warning to check.
The rules are deliberately narrow; use them to catch drift after review waves.

Usage:
  python scripts/check_style.py             # report warnings (exit 0)
  python scripts/check_style.py --strict    # exit 1 if any warnings
"""

import argparse
import glob
import re
import sys

import yaml

IMPERATIVE_VERBS = (
    r"Scan|Configure|Monitor|Review|Enable|Create|Use|Apply|Classify|Encrypt|"
    r"Restrict|Maintain|Manage|Protect|Implement|Define|Deploy|Patch|Rotate|Tag|"
    r"Segment|Isolate|Control|Audit|Test|Track|Document|Assign|Grant|Evaluate|"
    r"Inspect|Log|Alert|Back up|Recover|Design|Build|Secure|Keep|Run|Choose|"
    r"Ensure|Set|Update|Remove|Delete|Disable|Turn|Store|Generate|Verify|"
    r"Validate|Establish|Plan|Identify|Inventory|Measure|Detect|Respond|"
    r"Prevent|Limit|Allow|Deny|Block|Authenticate|Authorize|Provision|Register|"
    r"Publish|Subscribe|Archive|Copy|Replicate|Snapshot|Restore|Report|Record|"
    r"Retain|Collect|Aggregate|Ingest|Parse|Normalize|Filter|Forward|Route|"
    r"Issue|Request|Renew|Import|Export|Install|Harden|Package|Sign|Distribute|"
    r"Delegate|Federate|Enforce|Determine|Decide|Specify|Select|Adopt|Follow|"
    r"Comply|Communicate|Train|Certify|Submit|Approve|Attach|Associate|"
    r"Disassociate|Terminate|Launch|Start|Stop|Restart|Reboot|Migrate|Split"
)

CONTROL_VERBS = (
    r"Control|Configure|Manage|Monitor|Enforce|Ensure|Restrict|Protect|Secure|"
    r"Encrypt|Filter|Patch|Scan|Log|Audit|Classify|Back(?:s)? up|Segment|Isolate|Tag|"
    r"Test|Review|Create|Apply|Rotate|Maintain|Grant|Assign|Define|Delete"
)

RE_IMPERATIVE = re.compile(r"^(?:" + IMPERATIVE_VERBS + r")(?:\s|$)", re.I)
# STYLE002 checks the third-person forms a sentence would actually use
# ("Enforces ...", "Manages ...", "Backs up ...").
RE_CONTROL = re.compile(r"^(?:" + CONTROL_VERBS + r")(?:s|es)?(?:\s|$)", re.I)


def check(entries):
    findings = []
    for e in entries:
        r = e.get("responsibility") or {}
        aws = (r.get("aws") or "").strip()
        customer = (r.get("customer") or "").strip()
        overall = e.get("overall")
        base = f"data/services/{e['service']}/{e['control']}.yaml"

        if overall in ("shared", "customer") and customer and RE_IMPERATIVE.match(customer):
            findings.append(("STYLE001", base, customer))
        if overall == "shared" and aws and RE_CONTROL.match(aws):
            findings.append(("STYLE002", base, aws))
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--strict", action="store_true", help="exit 1 if there are warnings")
    args = parser.parse_args()

    entries = []
    for path in sorted(glob.glob("data/services/**/*.yaml", recursive=True)):
        with open(path, encoding="utf-8") as f:
            entries.append(yaml.safe_load(f))

    findings = check(entries)
    by_rule = {}
    for rule, path, text in findings:
        by_rule.setdefault(rule, []).append((path, text))

    for rule in sorted(by_rule):
        print(f"{rule} ({len(by_rule[rule])})")
        for path, text in by_rule[rule]:
            print(f"  {path}: {text}")
        print()

    print(f"{len(findings)} warning(s) across {len({p for _, p, _ in findings})} entries")
    if args.strict and findings:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
