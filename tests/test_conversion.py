
import pytest
from papilio_pdf import metadata


def test_document(tmp_path):
    pypdf = pytest.importorskip("pypdf")
    from papilio_documents import conversion as document

    src = tmp_path / "a.pdf"
    dst = tmp_path / "merged.pdf"
    writer = pypdf.PdfWriter()
    writer.add_blank_page(150, 150)
    writer.write(src)
    import papilio_pdf as pdf

    pdf.merge([src, src], dst)
    assert (metadata.pdf(dst)).pages == 2
    document.text(dst, tmp_path / "pages.txt")
    assert (tmp_path / "pages.txt").read_bytes() == b"\n\n"
