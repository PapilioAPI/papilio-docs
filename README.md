<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Documents">
  </picture>
  <h1>Papilio Documents</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Read and edit Word documents, presentations, worksheets and delimited files. Select format dependencies individually.

Use the CSV module directly or select the Office format you need. Row readers let the caller decide how many rows to consume.

## Install from source

Development build • Python >=3.11. Run in a virtual environment from the repository root.

```sh
python -m pip install "papilio-files @ git+https://github.com/PapilioAPI/papilio-files.git@main" .
```

Git installs the related packages from their main branches. Pin each reference to a commit for reproducible builds.

## Example

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from papilio_documents import csv

with TemporaryDirectory() as folder:
    path = Path(folder) / "items.csv"
    csv.create(path, [["id"], ["42"]])
    assert list(csv.rows(path)) == [["id"], ["42"]]
```

## Optional features

`docx`, `pptx`, `xlsx`, `pdf`, `all`

Example installation

```sh
python -m pip install "papilio-files @ git+https://github.com/PapilioAPI/papilio-files.git@main" ".[docx]"
```

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-documents/issues)
