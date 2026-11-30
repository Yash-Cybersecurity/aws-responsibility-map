import sys, glob, json, yaml, os
from jsonschema import Draft202012Validator

schema = json.load(open("schema/entry.schema.json"))
v = Draft202012Validator(schema)
catalog_schema = json.load(open("schema/catalog.schema.json"))
cv = Draft202012Validator(catalog_schema)
bad = 0
AI_DOMAINS = {"prompt-and-data-handling", "guardrails-and-output-filtering"}

# --- service catalog and categories ---
categories = yaml.safe_load(open("data/categories.yaml")) or []
category_ids = set()
for cat in categories:
    for field in ("id", "order", "label"):
        if cat.get(field) is None:
            print(f"data/categories.yaml: category missing {field}: {cat}")
            bad += 1
    if cat.get("id") in category_ids:
        print(f"data/categories.yaml: duplicate category id '{cat.get('id')}'")
        bad += 1
    category_ids.add(cat.get("id"))

catalog = yaml.safe_load(open("data/catalog.yaml")) or []
catalog_ids = set()
for svc in catalog:
    for err in cv.iter_errors(svc):
        print(f"data/catalog.yaml[{svc.get('id', '?')}]: {err.message}")
        bad += 1
    sid = svc.get("id")
    if sid in catalog_ids:
        print(f"data/catalog.yaml: duplicate service id '{sid}'")
        bad += 1
    catalog_ids.add(sid)
    if svc.get("category") not in category_ids:
        print(f"data/catalog.yaml[{sid}]: unknown category '{svc.get('category')}'")
        bad += 1

# --- entries ---
entry_services = set()
for path in glob.glob("data/services/**/*.yaml", recursive=True):
    try:
        entry = yaml.safe_load(open(path))
    except Exception as e:
        print(f"{path}: YAML parse error: {e}")
        bad += 1
        continue
    for err in v.iter_errors(entry):
        print(f"{path}: {err.message}")
        bad += 1
    # service folder matches service field
    folder = os.path.basename(os.path.dirname(path))
    if entry.get("service") != folder:
        print(f"{path}: service folder '{folder}' != service '{entry.get('service')}'")
        bad += 1
    if not entry.get("sources"):
        print(f"{path}: no sources")
        bad += 1
    if not entry.get("review", {}).get("reviewed_on"):
        print(f"{path}: no review date")
        bad += 1
    # every entry's service must be described in the catalog
    entry_services.add(folder)
    if folder not in catalog_ids:
        print(f"{path}: service '{folder}' is missing from data/catalog.yaml")
        bad += 1
    # AI entries must carry deployment_scope, sub_feature, layer
    if entry.get("control_domain") in AI_DOMAINS or entry.get("deployment_scope"):
        for f in ("deployment_scope", "sub_feature", "layer"):
            if entry.get(f) is None and entry.get("control_domain") in AI_DOMAINS:
                print(f"{path}: AI entry missing {f}")
                bad += 1
    # non-null model_provider requires quote + source_type
    mp = entry.get("responsibility", {}).get("model_provider")
    if mp:
        for s in entry.get("sources", []):
            if not s.get("quote") or not s.get("source_type"):
                print(f"{path}: model_provider set but source lacks quote/source_type")
                bad += 1
    # contractual entries must link a terms page (url containing terms)
    if entry.get("contractual"):
        if not any("terms" in (s.get("url") or "").lower() for s in entry.get("sources", [])):
            print(f"{path}: contractual entry must link a terms page")
            bad += 1

# --- coverage summary (informational) ---
print(f"catalog: {len(catalog)} services in {len(category_ids)} categories; entries cover {len(entry_services)} services")

sys.exit(1 if bad else 0)
