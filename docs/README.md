# Papilio Documents guide

Read and edit Word documents, presentations, worksheets and delimited files. Select format dependencies individually.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from papilio_documents import csv

with TemporaryDirectory() as folder:
    path = Path(folder) / "items.csv"
    csv.create(path, [["id"], ["42"]])
    assert list(csv.rows(path)) == [["id"], ["42"]]
```

## Guides

- [Office formats](documents.md)

## Optional dependencies

- `docx` — `python-docx>=1.2,<2`
- `pptx` — `python-pptx>=1,<2`
- `xlsx` — `openpyxl>=3.1,<4`, `defusedxml>=0.7,<1`
- `pdf` — `papilio-pdf==0.1.0.dev0`
- `all` — `papilio-documents[docx,pdf,pptx,xlsx]`
