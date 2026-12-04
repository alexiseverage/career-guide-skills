"""Export the starter assets and check the resulting PDF geometry and links."""

import argparse
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import time

from lxml import html as html_parser
from pypdf import PdfReader
from full_book import fixture_book, check_full_book
from rendered_checks import check_directory, check_workbook


ROOT = Path(__file__).resolve().parents[1]
ASSETS = (
    ("career-guide-book", "workbook.html", 6),
    ("local-opportunity-directory", "directory.html", 3),
)
SIZES = (
    ("Letter", 612, 792),
    ("A4", 595.28, 841.89),
)


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def export(browser, folder, name, html):
    source = folder / f"{name}.html"
    pdf = folder / f"{name}.pdf"
    source.write_text(html, encoding="utf-8")
    command = [
        browser,
        "--headless",
        "--disable-gpu",
        "--disable-background-networking",
        "--disable-component-update",
        "--no-first-run",
        "--no-default-browser-check",
        "--no-pdf-header-footer",
        f"--user-data-dir={folder / f'{name}-profile'}",
        f"--print-to-pdf={pdf}",
        source.as_uri(),
    ]
    log_file = folder / f"{name}.log"
    with log_file.open("w", encoding="utf-8") as log:
        process = subprocess.Popen(command, stdout=log, stderr=subprocess.STDOUT)
        try:
            deadline = time.monotonic() + 30
            while not pdf_is_complete(pdf):
                if process.poll() is not None or time.monotonic() >= deadline:
                    detail = log_file.read_text(encoding="utf-8", errors="replace")
                    raise RuntimeError(f"{name}: browser did not finish exporting a PDF.\n{detail}")
                time.sleep(0.2)
        finally:
            # Some Chromium builds leave the dedicated headless process running after export.
            if process.poll() is None:
                process.terminate()
                try:
                    process.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()
    return pdf


def pdf_is_complete(pdf):
    if not pdf.is_file() or pdf.stat().st_size < 12:
        return False
    with pdf.open("rb") as stream:
        stream.seek(-12, 2)
        return stream.read().rstrip().endswith(b"%%EOF")


def check_geometry(pdf, count, width, height):
    pages = PdfReader(pdf).pages
    check(len(pages) == count, f"{pdf.name}: expected {count} pages")
    for number, page in enumerate(pages, 1):
        box = page.mediabox
        matches = abs(float(box.width) - width) < 1 and abs(float(box.height) - height) < 1
        check(matches, f"{pdf.name}: incorrect paper size on page {number}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--browser", default="chromium", help="Chromium executable")
    parser.add_argument("--skills-dir", type=Path, default=ROOT / "skills", help="Root of the skill folders under test")
    parser.add_argument("--save-to", type=Path, help="Keep verified HTML and PDFs here for visual inspection")
    args = parser.parse_args()
    browser = shutil.which(args.browser)
    if not browser:
        parser.error("A Chromium browser is required.")
    with TemporaryDirectory(prefix="career-guide-print-") as temporary:
        folder = Path(temporary).resolve()
        for skill, asset, count in ASSETS:
            template = (args.skills_dir / skill / "assets" / asset).read_text(encoding="utf-8")
            for style in ("warm", "plain"):
                for size, width, height in SIZES:
                    document = html_parser.fromstring(template)
                    document.set("data-paper", size.lower())
                    document.set("data-style", style)
                    html = html_parser.tostring(document, encoding="unicode", doctype="<!doctype html>")
                    pdf = export(browser, folder, f"{skill}-{size}-{style}", html)
                    check_geometry(pdf, count, width, height)
                    label = "US Letter" if size == "Letter" else "A4"
                    cover = " ".join(PdfReader(pdf).pages[0].extract_text().split())
                    check(label in cover, f"{pdf.name}: missing visible {label} print instructions")
                    if skill == "local-opportunity-directory":
                        check_directory(html, pdf)
                    else:
                        check_workbook(html, pdf)
                    names = [str(font.get_object().get("/BaseFont")) for font in
                             PdfReader(pdf).pages[0]["/Resources"]["/Font"].get_object().values()]
                    check(any("Georgia" in name or "Serif" in name or "Times" in name for name in names) == (style == "warm"),
                          f"{pdf.name}: unexpected heading typeface {names}")
                    print(f"{pdf.name}: {count} pages, {size}, links present")
            if skill == "career-guide-book":
                html = fixture_book(template)
                pdf = export(browser, folder, "workbook-50-page-fixture", html)
                check_full_book(html, pdf)
                check_geometry(pdf, 50, 612, 792)
                reader = PdfReader(pdf)
                check("Practice log" in reader.pages[48].extract_text(), "Expected the reusable worksheet on page 49")
                print(f"{pdf.name}: 50 pages, Letter")
        if args.save_to:
            args.save_to.mkdir(parents=True, exist_ok=True)
            for artifact in folder.iterdir():
                if artifact.suffix in {".html", ".pdf"}:
                    shutil.copy2(artifact, args.save_to / artifact.name)


if __name__ == "__main__":
    main()
