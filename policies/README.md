# Policy as Code (OPA 1.9.0 / Rego v1)

- [AWS policy](opa/aws_security.rego) and [Azure policy](opa/azure_security.rego) check selected synthetic export fields.
- [Policy unit tests](opa/policy_test.rego) cover clean, missing and malformed input shapes.
- [`validate_policies.py`](../scripts/validation/validate_policies.py) checks actual baseline/hardened fixture denial counts: AWS 5/0 and Azure 4/0.

```bash
opa check policies/opa/
opa test policies/opa/ -v
python3 scripts/validation/validate_policies.py
```

Policies cover only listed fields in exported JSON. They do not query cloud accounts or prove cloud compliance.
