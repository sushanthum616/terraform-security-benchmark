# Final submission guide

This repository contains the final static benchmark implementation for evaluating Checkov, Trivy, and KICS on AWS Terraform security misconfigurations.

## Included evidence

- Twelve vulnerable/corrected Terraform case pairs.
- Case metadata with expected findings, CWE identifiers, and defensible CIS AWS Foundations mappings.
- Pinned tool versions and container image digests in `docs/tool-versions.txt`.
- Raw scanner output, scan metadata, normalized findings, and the generated comparison summary under `results/`.
- Reproducible normalization and summary scripts under `scripts/`.

## Pre-submission validation

Run from the repository root:

```text
python scripts/validate_benchmark.py
python scripts/normalize_results.py
python scripts/summarize_results.py
python -m compileall scripts
```

The validator checks the case structure, matrix schema, raw evidence files, and normalized output. The summary reports observed scanner output; its heuristic classifications still require manual review before being treated as definitive research results.

## Safety and scope

This is a static source-code benchmark. Do not deploy it or run Terraform plan, apply, destroy, import, or refresh. No AWS account, credentials, backend, or live cloud resource is required.

The benchmark measures detection of the documented ground-truth cases. Scanner versions, rule packs, parser behavior, and provider schemas can change results, so the recorded tool versions and command metadata should accompany any submitted analysis.

