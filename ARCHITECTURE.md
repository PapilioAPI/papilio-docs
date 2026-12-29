# Papilio Docs architecture

Read and edit Word documents, presentations, worksheets and delimited files. Select format dependencies individually.

## Usage boundary

Use the CSV module directly or select the Office format you need. Row readers let the caller decide how many rows to consume.

## Package boundary

The repository builds `papilio_docs` from the directory of the same name at the repository root. Start at [the public API](papilio_docs/__init__.py).

The package groups its public code under `conversion.py`, `csv`, `docx`, `pptx`, `xlsx`.

## Family dependencies

```mermaid
graph LR
    papilio-docs --> papilio-files
    papilio-docs -. optional .-> papilio-pdf
```

## Import migration

This project owns the `document` functionality extracted from `papilio-files`. Import it through `papilio_docs`. [See usage](docs/README.md).
