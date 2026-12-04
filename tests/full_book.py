"""A full-size pagination specimen using fictional daily reconciliation exercises."""

from lxml import html

from rendered_checks import check_links

SOURCE = "https://example.org/training/independent-retail/reconciliation/receipts-and-refunds/worked-daily-ledgers"


def fixture_book(template):
    document = html.fromstring(template)
    document.find(".//title").text = "Practice a month of daily reconciliations"
    main = document.find(".//main")
    main.clear()

    def sheet(number, heading, content):
        section = html.fragment_fromstring(
            f'<section class="page" id="p{number}"><div><h2>{heading}</h2>{content}</div>'
            f'<footer><a href="#p2">Contents</a><span>{number} / 50</span></footer></section>'
        )
        main.append(section)

    sheet(1, "Practice a month of daily reconciliations",
          "<p>Use a pencil and the supplied fictional shop records. Start with one day and save your closing note.</p>")
    sheet(2, "Contents", '<p><a href="#p3">First trading day · 3</a></p>'
          '<p><a href="#p48">Final reconciliation · 48</a></p>'
          '<p><a href="#p49">Practice log · 49</a></p><p><a href="#p50">Source register · 50</a></p>')
    for day in range(1, 24):
        lesson = 2 * day + 1
        sales = 60 + 10 * day
        refunds = 29 + day
        close = 200 + sales - refunds
        # The final lesson stresses a dense paper page with a second reconciliation.
        detail = ""
        if day == 23:
            receipts = [("09:15", 52), ("10:05", 68), ("11:40", 31), ("13:20", 49),
                        ("14:15", 29), ("15:45", 61)]
            rows = "".join(f"<tr><td>{at}</td><td>Sale</td><td>£{amount}</td></tr>"
                           for at, amount in receipts)
            detail = ('<h3>Check the batch against the till roll</h3>'
                      '<table><thead><tr><th>Time</th><th>Entry</th><th>Money in</th></tr></thead>'
                      f'<tbody>{rows}</tbody></table><p>Match each sales slip to one row. '
                      'The six sales total £290. The £52 return has its own receipt. '
                      'A returned purchase and a missing slip have different effects on cash. '
                      'Mark the receipt that explains the difference and save the marked copy.</p>')
        sheet(lesson, f"Count the till · Day {day}",
              f"<p>The shop opened with £200. The sales slips total £{sales}. A customer returned "
              f"a purchase for £{refunds}. The refund receipt is filed separately from the sales slips.</p>"
              "<h3>Build the record</h3><ol><li>Record the opening float.</li>"
              "<li>Enter the sale as money received.</li><li>Cross-reference the return and deduct it once.</li></ol>"
              f"<h3>Worked example</h3><p>£200 + £{sales} − £{refunds} = £{close}. "
              "A receipt documents why the balance changed. File it next to the entry so a second reader can trace the amount.</p>"
              f'{detail}<p><a href="#p{lesson + 1}">Check the day’s work</a></p>')
        sheet(lesson + 1, f"Reconcile the receipts · Day {day}",
              '<div class="write"><h3>Record the sale and refund</h3><div class="write-line"></div>'
              '<div class="write-line"></div><h3>Closing balance</h3><div class="write-line"></div></div>'
              f"<h3>Readiness checkpoint</h3><p>The cash count is £{close}. If your total is £{200 + sales}, "
              f"find the £{refunds} refund, enter it as money out, and total the record again. "
              "When the amounts agree, initial the entry and save the day’s record.</p>")
    sheet(49, "Practice log", '<p>Copy this worksheet for another day.</p>' + "".join(
        f'<div class="write"><h3>{field}</h3><div class="write-line"></div><div class="write-line"></div></div>'
        for field in ("Date and float", "Sales and returns", "Discrepancy and correction", "Closing balance")
    ))
    sheet(50, "Source register", "<p>The exercises use fictional supplied records. "
          f'D01 · Fictional daily ledger collection · <a href="{SOURCE}">{SOURCE}</a></p>')
    return html.tostring(document, encoding="unicode", doctype="<!doctype html>")


def check_full_book(source, pdf):
    expected = [["#p2"], ["#p3", "#p48", "#p49", "#p50", "#p2"]]
    for number in range(3, 49, 2):
        expected.extend([[f"#p{number + 1}", "#p2"], ["#p2"]])
    check_links(source, pdf, expected + [["#p2"], [SOURCE, "#p2"]])
