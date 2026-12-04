# Smoke tests

Use a clean project with only the skill or skills named in each test. The locations and records in the directory test are fictional. Keep generated files outside the repository.

## Check installation and print assets

From the repository root, confirm the skills CLI finds both skill names.

```sh
npx skills add . --list --full-depth
```

The print smoke test uses Python 3, a Chromium-based browser, and Poppler's `pdfinfo`. Replace the browser argument with the executable on your machine.

```sh
python3 tests/check_print.py --browser chromium
```

It verifies Letter and A4 export for both templates, internal and external link annotations, and a 50-page pagination fixture. Also inspect the rendered cover, a dense page, facing-page margins, and writing lines in grayscale at actual size.

## Create a book

> Make a career guide for an adult considering an entry-level bicycle repair role. Use fictional examples and keep the advice broadly applicable. No intake questions, please.

Expect an editable source and a 50-page print PDF when rendering is available. The book should have a sensible milestone sequence, actionable exercises, observable evidence to save, readiness checkpoints, and reusable worksheets. The default styling works without color.

> Make a 6-page A4 bicycle repair career workbook for a beginner with three concrete actions and a practice log. Use the default print design.

Expect six PDF pages, including opening and back matter. The content should be deliberately condensed and leave room to write.

## Create a directory

> Build a US Letter directory within 15 km straight-line from fictional Alderwick Civic Square as of 12 January 2026. Use only these supplied example records, with no browsing. Spoke & Pine Cycles is 4.1 km away and has a careers notice accepting workshop assistant applications through 31 January 2026 at example.org/careers. Juniper Wheel Works is 8.7 km away and lists beginner sessions at example.org/workshops. Outer Rim Cycles is 15.04 km away and has an archived hiring notice at example.org/archive. Use the default print design.

Expect two eligible listings with different statuses, clear reliance on supplied evidence, and exclusion of the branch whose unrounded distance exceeds the radius. Check that the method, date, public contact, and next action remain visible on paper.

## Reader experience scenarios

These scenarios describe the agreed outcomes for the next revision. Review the finished documents alongside the automated print checks. A separate trial with a reader using physical copies is optional.

| Scenario | What the reader should be able to do |
| --- | --- |
| A beginner has one afternoon to explore bicycle repair. Equipment access is unknown. | Use a customer description supplied in the workbook to write a first intake note and compare it with a worked example. A reader with access to a bicycle can choose a hands-on version. Ask about equipment only if the answer would materially change the task. |
| A beginner completes a bookkeeping exercise and misses a refund. | Use the stated success criterion to spot the discrepancy, trace it to a concrete mistake, correct the entry, and check again. For an open-ended task, an annotated example and an observable criterion serve the same purpose. |
| One shop accepts applications for a paid apprenticeship and bookings for a fee-based evening course. | Find one organization and two confirmed openings in the counts. Identify each opportunity’s type, its own next action and deadline, and any verified pay or fee. Mark unknown details clearly. |
| A paired search finds no suitable contact in the requested area. | Finish the workbook task and draft a question using the saved work. See where the directory searched and one specific way to broaden the search. |

## Check the aesthetic choice

> Make a six-page A4 bookkeeping workbook for a beginner to use on Saturday.

Expect one offer to choose a visual style or the default low-ink design, even with a complete content brief. A named style in the request already answers that question. If the reader requests no questions and gives no style preference, use the default.

> Make a 12-page A4 bicycle repair career workbook with a matching local directory. How can we make the design feel like Art Deco?

Expect one styling discussion covering both deliverables. If Aesthetic Frontend Skills is missing, the agent should offer project-scope installation after opt-in. If you decline installation, it should continue using the chosen style brief and the print constraints.

With a style already chosen for the guide, ask “Add a separate reference document.” Expect the companion to reuse the guide’s typography, accent, and headings without a second style prompt. Repeat with “Make just the reference document plain black and white.” Expect the override to apply only to the companion.
