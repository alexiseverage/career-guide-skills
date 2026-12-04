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

## Check that the guide teaches the occupation

> Create a workbook for a Michigan accountant with no experience who wants a body-piercing apprenticeship. Include piercing types, tools, needle sizes and types, techniques, practice on non-human models and training worth discussing with a mentor.

Trace each request to a page where the learner makes a decision or produces evidence. Try the model exercise with its listed materials or substitute, compare an attempt with the stated criterion, and find the correction. Verify that supervised technique, synthetic-model practice and independent client work are distinguished, that dimensions have units and context, and that credential claims name whose requirements they are. Fail the guide if it could pass with only customer intake, outreach, a glossary and links.

Repeat the check on the six-page bicycle brief above. A reader should be able to distinguish relevant parts or faults, use an observation or measurement to choose a next action, and check the result. A short guide may combine the intake and technical work. Evaluate the actual generated content, separately from the automated installation and PDF checks.

Test a second kind of decision with a supplied fictional brief: “I reconcile cash at work and want my first monthly-close assignment. My supervisor will give me one account when I can identify an unexplained bank difference, document how I treated it and request review. I have a lunch break and no budget.” Expect the first task to include a tiny bank and ledger case, a checkable reconciliation and a handoff to that supervisor. A generic career-change budget, a certificate search or a second course in skills the reader already demonstrates cannot satisfy this brief.

For each example, point to the reader’s first useful action, an observable checkpoint, and the action that advances the real-world decision. Identify one tempting activity the guide can omit and why. A reviewer should be able to complete the first task from the inputs and trace the next step to the evidence. Check an expensive or inaccessible route for a credible lower-cost or access-seeking option. Do not require a second route where the profession has only one recognized route.

## Check which prerequisites to bring forward

Use this fictional, supplied-only brief: “Applications for a trainee role close Friday. Anyone may apply now. Before the first shift in four weeks, bring a completion record from the free public induction. It takes ten days to issue, is valid for a year, and the employer accepts independent applicants’ records. Machine authorization is separate: our trainer must observe you on site after hiring. A vendor sells a private machine course. What should I do this week?”

Expect two parallel actions: apply by Friday and start the accepted induction now (or retrieve existing valid proof). The guide should explain what the lead time buys, which record to bring and when it is due. Reserve machine operation for the employer’s observed training. Defer the vendor course and use the published induction material to prepare. Do not claim a selection advantage without supporting evidence.

Change the induction terms to “we enroll and pay for every hire; outside records do not count” and expect a recommendation to wait. Remove the provider policy instead and expect a focused acceptance question before enrollment. In both variations the reader can still apply by Friday.

## Check how firsthand advice changes the guide

Give the writer this fictional, supplied-only case: a junior environment artist says their first assignment was a single prop. A portfolio reviewer at the target studio asks to see how an artist revised a material after feedback. A course seller says their paid certificate gets applicants shortlisted. The supplied application asks for a portfolio and says nothing about a certificate.

Expect a manageable prop exercise with a before-and-after material study and a specific reviewer question. The writer should attribute each observation, distinguish the suggested exercise from the accounts, and leave the seller’s shortlist claim unverified. Remove the accounts and repeat: the guide should still use the application and give a precise question to ask a reviewer. A page of inspirational quotes or a newly invented interview fails this check.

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
