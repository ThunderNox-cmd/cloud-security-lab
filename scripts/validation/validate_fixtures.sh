#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
echo "Validating offline JSON fixtures, Terraform brace balance, and basic secrets..."

# 1. Validate JSON fixtures
for f in "$ROOT_DIR"/assessments/configuration-review/*.json; do
  python3 -m json.tool "$f" >/dev/null
  echo "  JSON OK: ${f#$ROOT_DIR/}"
done

# 2. Basic brace balance check for .tf files (full terraform validate runs in CI)
for tf in "$ROOT_DIR"/terraform/*/*.tf; do
  python3 - "$tf" <<'PY'
import sys
txt = open(sys.argv[1], encoding="utf-8").read()
if txt.count("{") != txt.count("}"):
    print(f"  BRACE MISMATCH: {sys.argv[1]}", file=sys.stderr)
    sys.exit(1)
print(f"  TF SYNTAX SANITY OK: {sys.argv[1]}")
PY
done

# 3. Ensure no .tfstate or .tfvars (non-example) exist
bad_files=$(find "$ROOT_DIR" -type f \( -name "*.tfstate*" -o \( -name "*.tfvars" ! -name "*.tfvars.example" \) \) || true)
if [[ -n "$bad_files" ]]; then
  echo "ERROR: Forbidden Terraform state/vars file detected:" >&2
  echo "$bad_files" >&2
  exit 1
fi

echo "All offline fixture checks passed."
