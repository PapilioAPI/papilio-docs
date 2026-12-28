# Office formats

## Office formats

~~~python
from papilio_documents import docx, pptx, xlsx


def report(directory):
    docx.create(directory / "report.docx", ["One paragraph"], title="Report")
    pptx.create(directory / "report.pptx", [("Report", "Results")])
    data = directory / "report.xlsx"
    xlsx.create(data, [("count", 1)], sheet="Summary")
    xlsx.to_csv(data, directory / "report.csv", sheet="Summary")
~~~

Use `docx.paragraphs`, `docx.headings` and `docx.tables` independently.
`pptx.slides` and `pptx.notes` extract slide text and presenter notes.
`xlsx.sheets` returns sheet names. `xlsx.rows` uses read-only mode and returns
cached values by default. Pass `data_only=False` for formulas. No formula engine
runs. Sanitize untrusted spreadsheet values for your target spreadsheet application.

Office edit contexts expose native python-docx, python-pptx and openpyxl
documents for tables, images, styles and supported charts. Output is published
on successful exit. Review documents containing features the native library
cannot round-trip. DOCX and PPTX replace only match within one run. CSV
supports dialect detection, iterative rows, column counts and creation.
