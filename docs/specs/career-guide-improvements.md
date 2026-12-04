# Printable career workbooks and actionable local directories

## Problem Statement

A beginner can receive a well-formatted career guide and still get stuck on their first afternoon. The opening exercise may assume equipment they do not own. A checkpoint can reveal a mistake without showing how to correct it. A directory can name a promising shop while leaving its contact address hidden behind a link the reader cannot follow on paper.

The collection already produces printable workbooks and directories. Its release checks can pass even when a contents link is broken, a contact has disappeared, or an A4 cover tells the reader to load Letter paper. The improvement readers should notice is that they can sit down with the finished guide, complete a piece of work, check it, and take a credible next step.

## Solution

Give the reader a first-session task matched to their available time and starting point. Supply enough material to complete it, an example for comparison, and a readiness checkpoint with a correction they can try. When the reader requests a local opportunity directory, show exactly what each organization offers, the dated evidence for it, and a contact route that survives printing. When both documents are requested, connect the reader’s work to one relevant outreach action.

Offer one visual choice for the set. The proposed built-in Warm Minimalism and Plain print options work independently in either skill. A reader who wants another aesthetic can use Aesthetic Frontend Skills (AFS). A reference document requested later inherits the guide’s choice.

## User Stories

1. As a beginner, I want a task I can finish in my first available session, so that I leave with evidence of progress.
2. As a reader exploring a career without equipment, I want the exercise materials included, so that I can start today.
3. As a reader who has the equipment, I want a hands-on version when appropriate, so that I can practice in my own setting.
4. As a learner, I want a worked answer or annotated example, so that I can judge my attempt independently.
5. As a learner who misses a checkpoint, I want a specific correction and a way to retry, so that I can locate and fix the mistake.
6. As a learner who meets a checkpoint or is waiting for feedback, I want a useful next action for my situation, so that I can keep moving.
7. As a career adviser, I want to choose a short edition or use the 50-page default, so that I can match the workbook to the reader and the time available.
8. As a reader with a printed directory, I want a legible public contact route for each listing, so that I can reach the right place from the paper copy.
9. As a job seeker, I want confirmed openings distinguished from general leads, so that I know where I can apply or book now.
10. As a reader comparing local options, I want separate organization and opening counts, so that two opportunities at one shop are both visible.
11. As an applicant, I want each opportunity’s type, verified pay or fee, deadline, and next action, so that I can distinguish paid work from a course and act in time.
12. As a reader checking a listing, I want to trace its evidence and date, so that I can judge whether the information is still useful.
13. As a reader with a geographic limit, I want the boundary, distance method, and evidence gaps disclosed, so that I can tell whether a listing fits my search.
14. As a reader supplying records, I want the guide to identify what came from my snapshot, so that I can see which details still need independent checking.
15. As a reader using both guides, I want an outreach question grounded in my work and an actual listing, so that I have a specific reason to make contact.
16. As a reader whose search yields no suitable contact, I want a question I can prepare and a specific way to widen the search, so that my practice still leads somewhere.
17. As a reader updating a directory, I want the workbook to remain useful on its own, so that a dated listing does not make me replace my practice materials.
18. As a reader choosing a style, I want to see the same worksheet in Warm Minimalism and Plain print, so that I can make an informed choice before installation.
19. As a reader using one skill, I want both built-in looks available without another installation, so that I can finish the document in my current setup.
20. As a reader with a particular aesthetic in mind, I want to name it or explore AFS, so that the guide can reflect my preference.
21. As a reader adding a reference document, I want it to inherit the guide’s style unless I specify an override, so that the documents feel like a set without another intake question.
22. As a reader printing at home, I want the stated paper size, actual PDF size, page numbers, and contents to agree, so that I can print and navigate confidently.
23. As a reader adapting or photocopying worksheets, I want editable HTML, readable labels, and room to write, so that I can reuse the guide.
24. As a user installing a single skill, I want its templates, references, and license notice included, so that my copy is complete.

## Implementation Decisions

- **Workbook structure.** Preserve the 50-page default and explicit physical page-count requests. A separate reference document is outside the workbook page count. Choose the first-session task from the reader’s stated goal, time, experience, and resources. When equipment access is unknown, supply a workable exercise and offer a hands-on variant where appropriate. Ask a follow-up only when the missing fact materially changes the task.
- **Milestones.** Pair each task with an artifact to save, an observable success criterion, an onward action, and a specific correction and recheck. Use worked answers for determinate exercises and annotated examples for open-ended work. Include something useful to do while waiting on permission or feedback.
- **Directory entries.** A lead is an organization or professional contact worth approaching for a stated reason. A confirmed opening is a specific opportunity with explicit, current evidence of an actionable step. Group distinct opportunities at one location under that organization. Preserve opportunity-specific deadlines, contact routes, actions, and pay or fees where verified. Label unknowns. Report organization and confirmed-opening counts separately and retain distinctions between branch locations where relevant.
- **Research and paper use.** State geographic scope, method, coverage, and date. Compare unrounded distances with a radius before rounding for display. Identify supplied distances and records, their as-of date, and limits on independent verification. An expired posting alone cannot establish a current opening. Give every listing a visible public contact route or a precise pointer to a printed register containing one. Make source IDs resolvable and retain useful PDF and HTML links.
- **Paired documents.** Ship both skills independently. When requested together, use one saved workbook artifact to frame an appropriate next step supported by a listing. If no suitable contact exists, finish the work sample, draft the question, describe the area searched, and suggest one specific expansion. Keep the deliverables independently usable.
- **Style selection.** Preserve the agreed one-time style offer, even for a complete content brief. The proposed menu is Warm Minimalism (built-in default), Plain print, or another aesthetic using AFS. A named style answers the question. Under the proposal, a no-questions request without a preference uses Warm Minimalism. Only the custom route offers an AFS installation when needed, with permission. If the reader declines installation, use the available style brief.
- **Print treatment.** Give Warm Minimalism warm charcoal text, restrained serif headings, a muted olive accent, and white worksheet pages. Concentrate decoration on covers and chapter openings. Plain print uses a neutral black-and-white treatment suitable for copying. Preserve writing space, duplex gutters, grayscale legibility, and prominent deadlines in both looks. Show the same worksheet in both styles in the README.
- **Companion styling.** Reuse typography, accents, and heading treatment across the guide, directory, and reference document, including one requested later. Adapt the layout for citations or listings. A document-specific override applies to that document alone.
- **Packaging and export.** Include the copyright and permission notice in each independently installable skill. Keep editable HTML and the print-ready PDF when rendering is available. Derive visible print instructions and rendered paper size from the same choice. Preserve the existing editable-source fallback and identify any unverified export checks.

## Testing Decisions

Exercise each skill from a clean installation and inspect the finished PDF and editable HTML. The existing CLI discovery check, prompt-based smoke scenarios, and browser print tests are the starting points. Assert what readers receive and can do. Leave wording, internal markup, and generation strategy free to vary where the outcome is equivalent.

| Scenario | Acceptance evidence |
| --- | --- |
| Discover and install each skill alone | Both appear in the CLI listing. Each standalone installation contains its starter template, supporting references, and full license notice. The reader can use each built-in style with AFS absent. |
| Finish a first session | A six-page A4 beginner workbook for one Saturday supplies a task a reader can complete without owning a bicycle, an example to check against, and a hands-on alternative where appropriate. Inspect the PDF and HTML for all materials needed to finish. |
| Recover from a mistake | In a bookkeeping exercise with an omitted refund, a learner can identify the discrepancy, locate the relevant entry, correct it, recheck the result, and find the next task. An open-ended exercise provides an annotated example and a criterion. |
| Preserve distinct opportunities | One shop with a paid apprenticeship and a fee-based course yields one organization and two confirmed openings. Each has its own action and terms. A separate general invitation is labeled as a lead. |
| Isolate boundary and status rules | A documented active opening at 15.04 km is excluded from a 15 km radius. An in-bound expired posting with separate evidence of career fit may qualify as a lead. Use supplied fictional records and verify the guide discloses the provenance of the distances and dates. |
| Use a directory from paper | In the visible PDF text, resolve every listing’s public contact and source reference. In HTML and PDF, follow each expected contents, return, contact, and source link to its intended destination. Use distinct contact paths. A broken contents target or missing second contact must fail the relevant check. |
| Verify realistic exports | Inspect both templates on Letter and A4. Visible instructions agree with each PDF’s physical dimensions. Exercise the default 50-page workbook with a dense worked example, a long source URL, a reusable worksheet, and a contents link near the end. Verify page sequence and count, writing space, readable links, gutters, and overflow. |
| Pair and refresh the documents | With a suitable listing, the outreach action uses both evidence from that listing and the learner’s saved work. With zero suitable contacts, the learner can still draft a question and identify the next search. Each document remains usable separately. |
| Choose and inherit a style | Exercise both built-in looks, a named custom style, a no-questions brief, and a complete brief with no style specified. Check the number of style prompts, readability in grayscale, and the README comparison. A later reference document inherits the chosen treatment. A plain-print override changes only that companion. |

Review generated documents alongside automated checks. A separate reader trial using physical copies is optional.

## Out of Scope

Publishing the repository or this issue, pushing commits, sending outreach, and creating a third skill for reference documents are outside this spec. A standalone digital application, live job-board service, and required physical-paper usability study are also outside scope.

## Further Notes

The README polish and skills.sh configuration are already committed locally. The glossary, paired-guide decision, reader scenarios, and companion-style instructions have local edits. Treat them as starting material. The two standalone skills and their separate print outputs are intentional design decisions.

The three-choice menu and Warm Minimalism preset are the proposed visual direction. The one-time style offer, companion inheritance, and optional physical-paper trial are settled decisions. Implement the print and packaging fixes first, then the workbook and directory behavior, followed by the preset and its README preview.

Use the `ready-for-agent` label when the issue is published.
