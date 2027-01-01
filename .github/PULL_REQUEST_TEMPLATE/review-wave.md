## Review wave

- **Wave:** 
- **Services:** 
- **Entries covered:** X / Y
- **Signed off in this PR (`draft` → `human_reviewed`):** N
- **Left draft:** N — reasons:
- **`overall` changes:** none / list below (each needs explicit reviewer attention)
- **Evidence changes:** none

## Checklist

- [ ] Every covered entry checked against its source quote (verbatim, ≤200 chars, supports the sentences)
- [ ] Ownership matches who performs the action
- [ ] `shared` entries name a distinct part for AWS and for the customer
- [ ] Style matches the agreed voice (provider: provides/operates; operator: configures/manages/maintains)
- [ ] No source URL, quote, retrieval date or framework mapping changed
- [ ] `scripts/validate.py` and `pytest -q` pass; `site/public/data/export.csv` regenerated
- [ ] Signed-off entries set `review.reviewed_on` to the review date

Track progress with `python scripts/review_queue.py`. See `docs/review-guide.md`.
