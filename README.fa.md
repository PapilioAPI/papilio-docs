<div align="center" dir="rtl">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Docs">
  </picture>
  <h1>Papilio Docs</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-docs/blob/main/CHANGELOG.md"><img alt="Repository version 0.0.1" src="https://img.shields.io/badge/version-0.0.1-2458B8"></a>
    <a href="https://pypi.org/project/papilio-docs/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-docs?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-docs/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-docs/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-docs/tree/main/docs">مستندات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-docs/releases">انتشارها</a> ·
    <a href="https://github.com/PapilioAPI/papilio-docs/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-docs/blob/main/CONTRIBUTING.md">مشارکت</a> ·
    <a href="https://github.com/PapilioAPI/papilio-docs/issues">گزارش مشکل</a> ·
    <a href="https://github.com/PapilioAPI/papilio-docs/blob/main/README.md">English</a>
  </p>
</div>

<div dir="rtl">

خواندن و ویرایش سند، اسلاید، صفحه‌گسترده و CSV با انتخاب وابستگی هر قالب.

CSV آماده است. برای فرمت‌های Office افزونهٔ همان فرمت را نصب کنید. تعداد ردیف‌های خوانده‌شده در اختیار مصرف‌کننده است.

## نصب

<div dir="ltr">

```sh
python -m pip install papilio-docs
```

</div>

## نمونهٔ استفاده

یک فایل CSV بسازید و سطرها را به‌ترتیب بخوانید. برای قالب‌های آفیس افزونهٔ همان قالب را نصب کنید.

<div dir="ltr">

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from papilio_docs import csv

with TemporaryDirectory() as folder:
    path = Path(folder) / "items.csv"
    csv.create(path, [["id"], ["42"]])
    assert list(csv.rows(path)) == [["id"], ["42"]]
```

</div>

## امکانات اختیاری

`docx`, `pptx`, `xlsx`, `pdf`, `all`

<div dir="ltr">

```sh
python -m pip install "papilio-docs[docx]"
```

</div>

## راهنماهای کاربردی

- [Office formats](https://github.com/PapilioAPI/papilio-docs/blob/main/docs/office.md)

## بسته‌های مرتبط

[`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [`papilio-tabular`](https://github.com/PapilioAPI/papilio-tabular) · [`papilio-pdf`](https://github.com/PapilioAPI/papilio-pdf) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

## مجوز

کد این پروژه با [مجوز MIT](https://github.com/PapilioAPI/papilio-docs/blob/main/LICENSE) منتشر می‌شود.

---

[معماری](https://github.com/PapilioAPI/papilio-docs/blob/main/ARCHITECTURE.md) · [مشارکت](https://github.com/PapilioAPI/papilio-docs/blob/main/CONTRIBUTING.md) · [امنیت](https://github.com/PapilioAPI/papilio-docs/blob/main/SECURITY.md)

</div>
