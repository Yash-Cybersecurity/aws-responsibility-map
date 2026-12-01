# AWS Shared Responsibility Reference

> **Unofficial community project. Not affiliated with or endorsed by AWS. AWS documentation and AWS Artifact are authoritative.**

A public, change-tracked reference that answers, for a given AWS service and security control: **who owns it — AWS, the customer, or (for AI services) the model provider?**

Every cell ships with a source URL, a short verbatim quote, and a retrieval date. `not_stated` is a first-class value; we never guess.

## Live site

https://yash-cybersecurity.github.io/aws-responsibility-map/

## Quick links

- Legend (responsibility vocabulary)
- Matrix (services × controls)
- By service
- What changed
- Evaluation results

## v1 scope

- Service catalog: 28 services across eight categories (Compute, Storage, Database, Container, Monitoring, Identity, Networking, AI and machine learning), named as in AWS documentation and described from a sourced quote
- 324 sourced entries covering all 28 catalog services; 260 are drafts and 64 are human-reviewed
- Human-reviewed entries cover Amazon S3, Amazon EC2, AWS IAM, Amazon RDS and Amazon Bedrock; draft entries for the other services publish with sources but do not yet count as human-reviewed
- Taxonomy: 14 control domains and 32 controls, from encryption and identity to AI model security and data residency
- New entries stay `draft` until a human review is recorded

## Stack

Data: YAML validated by JSON Schema · Site: Astro + Pagefind · Automation: GitHub Actions · Scripts: Python 3.11+

## Local setup

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
python scripts/validate.py
cd site && npm install && npm run dev
```

## Contributing

Open an issue using the error-report template, or submit a PR. Every entry must have a source URL, quote, and retrieval date.

## License

Code: MIT. Original data and text: CC BY 4.0. AWS documentation remains the property of Amazon Web Services.