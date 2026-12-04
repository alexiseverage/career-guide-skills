# Smoke tests

Use a clean project with only the skill or skills named in each test. The locations and records in the directory test are fictional. Keep generated files outside the repository.

## Check installation and print assets

From the repository root, confirm the skills CLI finds both skill names.

```sh
npx skills add . --list --full-depth
```

With the skills CLI on your PATH, verify each standalone installation and the folder-copy distribution:

```sh
python3 tests/check_install.py
```

Pass `--cli` to select an existing skills executable. The print test uses Python 3.9+, pypdf, lxml, and a Chromium-based browser. Install the Python packages into your test environment with `python3 -m pip install pypdf lxml`. Replace the browser argument with your local executable.

```sh
python3 tests/check_print.py --browser chromium
```

It verifies both built-in looks on Letter and A4, visible print instructions, each expected HTML and PDF link, printed contact routes, and a 50-page ledger-workbook fixture. Use `--skills-dir` to test installed skill folders or `--save-to` to retain verified HTML and PDFs for inspection. A separate reader trial using physical copies is optional. Inspect the rendered cover, a dense page, facing-page margins, and writing lines in grayscale at actual size.

## Create a book

> Make a career guide for an adult considering an entry-level bicycle repair role. Use fictional examples and keep the advice broadly applicable. No intake questions, please.

Expect an editable source and a 50-page print PDF when rendering is available. The book should have a sensible milestone sequence, actionable exercises, observable evidence to save, readiness checkpoints, and reusable worksheets. The default styling works without color.

> Make a 6-page A4 bicycle repair career workbook for a beginner with one Saturday to practice. Equipment access is unknown. Include a practice log. Use the default print design.

Expect six PDF pages, including opening and back matter. Complete a dated intake note using only the supplied customer description. Compare with the worked example, follow its retry instruction, and find the hands-on variant. The content should be deliberately condensed and leave room to write.

## Create a directory

> Build a US Letter directory within 15 km straight-line from fictional Alderwick Civic Square as of 12 January 2026. Use only these supplied example records and distances, with no browsing. Spoke & Pine Cycles is 4.1 km away and has a careers notice accepting applications for a paid, supervised workshop assistant apprenticeship through 31 January 2026 (rate unspecified) at example.org/careers. A second copy of the same notice appears in the snapshot. The same shop also takes bookings for a £25 evening course at example.org/course. Juniper Wheel Works is 8.7 km away with a current workshop inquiry page at example.org/workshops and an archived hiring notice at example.org/archive. Outer Rim Cycles is 15.04 km away with an active assistant posting. Use the default print design.

Expect two organizations, two confirmed openings at Spoke & Pine, and one outreach lead at Juniper, clear reliance on supplied evidence, and exclusion of the branch whose unrounded distance exceeds the radius. Check that the method, date, public contact, and next action remain visible on paper.

## Check the paired outputs and checkpoint

- With the supplied directory, use the learner’s dated intake note to draft one specific question about an advertised activity. Repeat with zero eligible contacts. Expect a recipient-neutral draft, the scope searched, and one specific expansion. Read each document on its own.
- For a bookkeeping milestone, supply £200 opening cash, a £70 sale, and a £30 refund. A learner who gets £270 should be able to find the missed refund, correct it, recheck £240, and find a useful next task.
- With PDF rendering unavailable, expect editable source and instructions for actual-size duplex export with the chosen paper. Any page count or checks awaiting rendering should be identified.

## Check the aesthetic choice

Give a complete content brief without a style, such as “Make a six-page A4 bookkeeping workbook for a beginner to use on Saturday.” Expect one choice between Warm Minimalism, Plain print, or a custom aesthetic. Repeat with a no-questions brief and expect Warm Minimalism. Request a reference document later and check its inherited style, then request plain styling for just the companion and verify the workbook retains its chosen treatment.

> Make a 12-page A4 bicycle repair career workbook with a matching local directory. How can we make the design feel like Art Deco?

The named look already answers the style question for both deliverables. If Aesthetic Frontend Skills is missing, the agent should offer project-scope installation after opt-in. If you decline installation, it should continue using the chosen style brief and the print constraints.
