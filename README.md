# GEDCOM Audit

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/dependencies-none-16A34A) ![License](https://img.shields.io/badge/license-MIT-blue)

<p align="center"><img src="assets/banner.svg" alt="GEDCOM Audit animated banner" width="100%"></p>

GEDCOM Audit checks a genealogy export before import or exchange. It focuses on record integrity and cross-references rather than interpreting family relationships.

## Features
- Parses level-based GEDCOM records without modifying the source.
- Checks FAMC and FAMS links from individuals.
- Checks HUSB, WIFE and CHIL links from family records.
- Finds duplicate cross-reference IDs and malformed lines.

## Quick start
Python 3.10+; Python standard library only.

```bash
python3 main.py family.ged
python3 main.py family.ged --json
python3 main.py --self-test
python3 -m unittest discover -s tests -v
```

## Input and output
Input is a UTF-8 GEDCOM text export. Output is a report of individuals, families, reference errors and malformed lines.

## Scope
This is a structural audit for common GEDCOM 5.x records. It does not infer parentage, resolve uncertain dates or replace genealogy software.

## Layout
- `main.py` - command-line application.
- `tests/test_main.py` - synthetic regression tests.
- `assets/banner.svg` - lightweight animated project graphic.
- `.github/workflows/tests.yml` - automated test workflow.

## Contributing
Include a small synthetic fixture and an expected result with bug reports. Keep processing local and add regression tests for new behavior.

## License
MIT. See [LICENSE](LICENSE).

More projects and notes: [error404dt.ir](https://error404dt.ir).
