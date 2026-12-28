<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Documents">
  </picture>
  <h1>Papilio Documents</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

خواندن و ویرایش سند، اسلاید، صفحه‌گسترده و CSV با انتخاب وابستگی هر قالب.

CSV آماده است. برای فرمت‌های Office افزونهٔ همان فرمت را نصب کنید. تعداد ردیف‌های خوانده‌شده در اختیار مصرف‌کننده است.

## نصب از سورس

نسخهٔ توسعه • پایتون >=3.11. در محیط مجازی و از ریشهٔ مخزن اجرا کنید.

```sh
python -m pip install "papilio-files @ git+https://github.com/PapilioAPI/papilio-files.git@main" .
```

وابستگی‌های خانواده از شاخهٔ اصلی دریافت می‌شوند. برای نصب تکرارپذیر، شناسهٔ کامیت را جایگزین `main` کنید.

## نمونه

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from papilio_documents import csv

with TemporaryDirectory() as folder:
    path = Path(folder) / "items.csv"
    csv.create(path, [["id"], ["42"]])
    assert list(csv.rows(path)) == [["id"], ["42"]]
```

## امکانات اختیاری

`docx`, `pptx`, `xlsx`, `pdf`, `all`

نمونهٔ نصب

```sh
python -m pip install "papilio-files @ git+https://github.com/PapilioAPI/papilio-files.git@main" ".[docx]"
```

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-documents/issues)
