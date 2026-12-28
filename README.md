<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Documents">
  </picture>
  <h1>Papilio Documents</h1>
  <p>Word documents and PowerPoint presentations in Python.</p>

[فارسی](README.fa.md) · [Verification plan](tests/README.md) · [MIT](LICENSE)

</div>

## Development status

This private scaffold provides an importable package for Python 3.11+.
The feature API is still in design.

[Existing implementation](https://github.com/PapilioAPI/papilio-files/tree/main/src/papilio_files/document)

## Local installation

Run these commands from the repository root in a virtual environment.

```sh
python -m pip install .
python -c "import papilio_documents"
```

A successful import exits silently.
