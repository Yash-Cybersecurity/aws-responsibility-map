# Review guide

How to review every entry in `data/services/` and record human sign-off. New and
unreviewed entries are `draft`; an entry counts as human-reviewed only when
`review.status` is `human_reviewed` and `review.reviewed_on` is set.

- Baseline after #16: **324 entries**, 64 `human_reviewed`, 260 `draft` (28 services, 32 controls).
- Reading checklist: [`review-worksheet.md`](review-worksheet.md) (generated).
- Audit that preceded review: [`responsibility-attribution-audit-2026-12-02.md`](responsibility-attribution-audit-2026-12-02.md).

## Two passes

| Pass | Question | Unit | Covers |
|---|---|---|---|
| **Service pass** | Do the source quotes support these sentences, and is the owner right? | One service, all its controls | All 28 services / 324 entries |
| **Control pass** | Does the same control read consistently across services? | One of the 32 controls | All 32 controls / 324 entries |

The service pass is the sign-off gate. The control pass is a read-only
consistency sweep and the place to finish normalising voice.

## Waves

Risk-ordered; one branch and one PR per wave. Wave 0 is a subset of wave 7
and is done first because those entries were already `human_reviewed` when the
audit reworded them.

| Wave | Theme | Services | Entries |
|---|---|---|---|
| 0 | Re-confirm audit-changed | 17 reviewed entries in bedrock, ec2, iam, rds, s3 | 17 |
| 1 | Network and edge | vpc, elb, route53, waf, shield | 41 |
| 2 | Identity and audit | iam-identity-center, iam-access-analyzer, cloudtrail, cloudwatch | 35 |
| 3 | Storage and data | ebs, efs, dynamodb, elasticache | 44 |
| 4 | Containers and images | eks, ecs, fargate, ecr | 45 |
| 5 | Compute and scaling | ec2-auto-scaling, ec2-spot, elastic-beanstalk | 43 |
| 6 | Databases | aurora, aurora-dsql, aurora-postgresql-limitless | 43 |
| 7 | Previously reviewed services | bedrock, ec2, rds, iam, s3 | 73 |

The wave definitions live in `scripts/review_queue.py` (`WAVES`, `RECONFIRM`).

## Per-entry rubric

1. **Quote** — open the source; the quote is verbatim, at most 200 characters,
   and actually supports both sentences.
2. **Actor** — ask who performs the action. If AWS only provides the mechanism,
   the AWS sentence must not claim the control; the customer sentence must say
   what the customer configures, manages or maintains.
3. **Owner type** — `shared` only when both sentences name a distinct part;
   otherwise the sole owner, or `not_stated`. Never guess.
4. **Specificity** — sentence names the concrete mechanism for this service
   (security groups, bucket policy, KMS key, log destination).
5. **Style** — AWS: "Provides/Operates … that enables …" (or an active verb when
   AWS really operates the control, e.g. "Encrypts its global network");
   customer: "Configures/Manages/Maintains …".
6. **Sign-off** — only after 1–5 pass, set `review.status: human_reviewed` and
   `review.reviewed_on` to the review date. Do not change sources, quotes,
   mappings or `overall` in the same commit.

If an entry fails: either fix the wording, re-run the rubric, then sign off;
or leave it `draft` and record the blocker in `review.rationale`. Never flip
status to move the count.

Changing `overall` is a classification change and must be called out in the
PR description. It needs a second look, because it changes what the site
reports to readers and auditors.

## Commands

Run from the repository root:

```powershell
.\.venv\Scripts\python.exe scripts\review_queue.py                # progress by wave
.\.venv\Scripts\python.exe scripts\review_queue.py --wave 1       # entries in a wave
.\.venv\Scripts\python.exe scripts\review_queue.py --service s3   # entries for one service
.\.venv\Scripts\python.exe scripts\review_queue.py --drafts       # everything still draft
.\.venv\Scripts\python.exe scripts\build_review_worksheet.py      # regenerate the worksheet
.\.venv\Scripts\python.exe scripts\check_style.py                 # style warnings
.\.venv\Scripts\python.exe scripts\validate.py                    # required check
.\.venv\Scripts\python.exe scripts\check_staleness.py             # 90-day staleness report
```

`check_style.py` reports two heuristics: **STYLE001** customer sentences in
imperative voice, and **STYLE002** shared AWS sentences that open with a
control verb and need a human look. Both are warnings; the current baseline has
known STYLE001 findings. Do not wire `--strict` into CI until the control pass
is finished, then enable it so the agreed voice cannot drift back.

## Sign-off mechanics

- Branch name: `review/wave-N-<theme>`.
- Update only `review.status` / `review.reviewed_on` for entries that pass.
- PR body uses `.github/PULL_REQUEST_TEMPLATE/review-wave.md`; include counts of
  covered, signed off and left draft entries, and list any `overall` change.
- CI runs `scripts/validate.py`. Run `pytest -q` and `build_index.py` locally;
  regenerate `site/public/data/export.csv` before committing.
- Reviews are valid for 90 days (`scripts/check_staleness.py`). Signing off
  resets that clock. The original Nov 2026 reviews reach 90 days in Feb 2027,
  which is why wave 0 and wave 7 cover those services.
