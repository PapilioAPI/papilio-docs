<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Docs">
  </picture>
  <h1>Papilio Docs</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-docs/blob/main/CHANGELOG.md"><img alt="Repository version 0.1.0" src="https://img.shields.io/badge/version-0.1.0-2458B8"></a>
    <a href="https://pypi.org/project/papilio-docs/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-docs?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-docs/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-docs/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-docs/tree/main/docs">Documentation</a> ·
    <a href="https://github.com/PapilioAPI/papilio-docs/releases">Releases</a> ·
    <a href="https://github.com/PapilioAPI/papilio-docs/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/PapilioAPI/papilio-docs/blob/main/CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/PapilioAPI/papilio-docs/issues">Issues</a> ·
    <a href="https://github.com/PapilioAPI/papilio-docs/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Read and edit Word documents, presentations, worksheets and delimited files. Select format dependencies individually.

Use the CSV module directly or select the Office format you need. Row readers let the caller decide how many rows to consume.

## Installation

```sh
python -m pip install papilio-docs
```

## Quickstart

Write a CSV file and read its rows back in order. Add an Office extra only when you need that format.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from papilio_docs import csv

with TemporaryDirectory() as folder:
    path = Path(folder) / "items.csv"
    csv.create(path, [["id"], ["42"]])
    assert list(csv.rows(path)) == [["id"], ["42"]]
```

## Optional features

`docx`, `pptx`, `xlsx`, `pdf`, `all`

```sh
python -m pip install "papilio-docs[docx]"
```

## Guides

- [Office formats](https://github.com/PapilioAPI/papilio-docs/blob/main/docs/office.md)

## Related packages

[`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [`papilio-tabular`](https://github.com/PapilioAPI/papilio-tabular) · [`papilio-pdf`](https://github.com/PapilioAPI/papilio-pdf) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

## License

This project is distributed under the [MIT License](https://github.com/PapilioAPI/papilio-docs/blob/main/LICENSE).

---

[Architecture](https://github.com/PapilioAPI/papilio-docs/blob/main/ARCHITECTURE.md) · [Contributing](https://github.com/PapilioAPI/papilio-docs/blob/main/CONTRIBUTING.md) · [Security](https://github.com/PapilioAPI/papilio-docs/blob/main/SECURITY.md)
