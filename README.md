# Document Line Revision Diff

**GOVIND AI LABS — Govind Singh Kushwah**

Compare fictional document revisions and report inserted, deleted and replaced line spans.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Offline exact line comparison using difflib with autojunk disabled. Lines are indexed from zero, half-open spans; no semantic matching. Input bounded to 500 lines per revision.

## Research Context and Attribution

- [docling-project/docling](https://github.com/docling-project/docling) — register #20, reported license: MIT; research reference only.
- [Unstructured-IO/unstructured](https://github.com/Unstructured-IO/unstructured) — register #21, reported license: Apache-2.0; research reference only.

Independently written with AI assistance. No upstream source, assets, models or datasets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

See TEST_REPORT.txt. Remote GitHub CI not verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
