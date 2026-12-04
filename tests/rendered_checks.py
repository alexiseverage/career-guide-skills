"""Check the visible pages and link destinations of the HTML and PDF editions."""

from itertools import groupby
import re

from lxml import html as html_parser
from pypdf import PdfReader


def page_text(page):
    return " ".join(page.extract_text().split())


def check_links(source, pdf, expected):
    """Each list is the expected reading-order links on one physical page."""
    tree = html_parser.fromstring(source)
    sections = tree.xpath("//main/section")
    reader = PdfReader(pdf)
    assert len(sections) == len(reader.pages) == len(expected), pdf
    ids = [section.get("id") for section in sections]
    is_directory = len(expected) == 3
    planned = ["overview", "evidence", "follow-up"] if is_directory else [
        f"p{number}" for number in range(1, len(expected) + 1)
    ]
    assert ids == planned, (pdf.name, ids, planned)
    for number, (section, page, targets) in enumerate(zip(sections, reader.pages, expected), 1):
        text = page_text(page)
        for anchor in section.xpath(".//a[starts-with(@href, '#p')]"):
            target = anchor.get("href")[2:]
            item = anchor.getparent() if anchor.getparent().tag == "li" else anchor
            label = " ".join(item.text_content().split())
            if " · " in label:
                assert re.search(r" · " + re.escape(target) + r"$", label), (pdf.name, label, target)
                assert label in text, (pdf.name, label)
        anchors = section.xpath(".//a/@href")
        assert anchors == targets, (pdf.name, number, anchors, targets)
        actual = []
        for annotation in page.get("/Annots", []):
            link = annotation.get_object()
            if link.get("/Subtype") != "/Link":
                continue
            if "/Dest" in link:
                name = str(link["/Dest"])
                target = name.lstrip("/")
                dest_page = reader.get_destination_page_number(reader.named_destinations[name])
                matches = tree.xpath("//*[@id=$target]", target=target)
                assert len(matches) == 1, (pdf.name, target)
                sheet = matches[0].xpath("ancestor-or-self::section[parent::main]")[0]
                assert sections.index(sheet) == dest_page, (pdf.name, name, dest_page)
                actual.append("#" + target)
            else:
                actual.append(str(link["/A"]["/URI"]))
        # Chromium may emit one annotation per line of a wrapped anchor.
        assert [key for key, _ in groupby(actual)] == [key for key, _ in groupby(targets)], (
            pdf.name, number, actual, targets
        )
        footer = f"{number} / {len(sections)}"
        assert footer in section.xpath("string(footer)") and footer in page_text(page), (pdf.name, footer)


CAREERS = "https://example.org/careers"
COURSE = "https://example.org/course"
WORKSHOPS = "https://example.org/workshops"
ARCHIVE = "https://example.org/archive"
DIRECTORY_LINKS = [
    [CAREERS, "#d01", COURSE, "#d02", "#evidence"],
    [WORKSHOPS, "#d03", CAREERS, COURSE, WORKSHOPS, ARCHIVE, "#follow-up"],
    ["#overview"],
]


def check_directory(source, pdf):
    check_links(source, pdf, DIRECTORY_LINKS)
    pages = PdfReader(pdf).pages
    for page, routes in [(pages[0], [CAREERS, COURSE]), (pages[1], [WORKSHOPS])]:
        for route in routes:
            assert route.removeprefix("https://") in page_text(page), (pdf.name, route)
    tree = html_parser.fromstring(source)
    for target, printed in [("d01", "D01 · Careers notice, p. 2"),
                            ("d02", "D02 · Booking notice, p. 2"),
                            ("d03", "D03 · Workshop information, below")]:
        anchor, = tree.xpath("//a[@href=$href]", href="#" + target)
        assert anchor.text_content() == printed, (pdf.name, printed)
        page_index = 1 if target == "d03" else 0
        assert printed in page_text(pages[page_index]), (pdf.name, printed)
    register = page_text(pages[1])
    for entry in ("D01 · Spoke & Pine", "D02 · Spoke & Pine", "D03 · Juniper"):
        assert entry in register, (pdf.name, entry)
    opening_page = page_text(pages[0])
    for detail in ("2 organizations", "2 confirmed openings", "1 outreach lead",
                   "31 January 2026", "Fee £25", "Pay rate is unspecified"):
        assert detail in opening_page, (pdf.name, detail)
    for detail in ("15.04 km", "supplied straight-line figures", "archived vacancy"):
        assert detail in register, (pdf.name, detail)

WORKBOOK_LINKS = [["#p2"], ["#p3", "#p4", "#p5", "#p6"], ["#p4", "#p2"],
                  ["#p5", "#p2"], ["#p2"], ["#p2"]]


def check_workbook(source, pdf):
    check_links(source, pdf, WORKBOOK_LINKS)
    pages = PdfReader(pdf).pages
    for page, phrases in [(0, ["20-minute intake note"]), (2, ["Fictional customer report", "front basket"]),
                          (3, ["If a detail is missing", "If all three match"])]:
        for phrase in phrases:
            assert phrase in page_text(pages[page]), (pdf.name, phrase)
