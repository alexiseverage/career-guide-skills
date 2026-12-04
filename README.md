# Career Guide Skills

![Career Guide Skills](docs/assets/career-guide-skills-hero.webp)

What could you practice this week, and who nearby could help you take the next step? These two [Agent Skills](https://agentskills.io/specification) help career changers and the people advising them answer either question. Make a workbook you can print and write in, a directory of places to contact, or both.

[![Print preview showing a workbook cover, a milestone worksheet, and a local directory page.](docs/assets/print-preview.webp)](docs/assets/print-preview.webp)

The preview shows pages from the bundled templates. The directory entries pictured are fictional.

## Choose a print style

The same practice log is shown on US Letter in both built-in styles. Select a page for a closer look.

| Warm Minimalism (default) | Plain print |
| --- | --- |
| [![Practice log with a serif title, an olive top rule, and ruled writing space](docs/assets/worksheet-warm.webp)](docs/assets/worksheet-warm.webp) | [![The same practice log with sans-serif headings and black-and-white writing lines](docs/assets/worksheet-plain.webp)](docs/assets/worksheet-plain.webp) |

Both looks ship with each skill. For another aesthetic, name the look you want or explore [Aesthetic Frontend Skills](https://github.com/alexiseverage/aesthetic-frontend-skills).

## Try a six-page workbook

Run this in the project where you use your agent.

```sh
npx skills add alexiseverage/career-guide-skills
```

Choose `career-guide-book` and your agent when prompted. You can select both skills if you also want a local directory. Installation has been checked with Codex and Claude Code.

Paste this into your agent, or swap in a career and a first task you’re curious about.

> I’m exploring bicycle repair and have one Saturday to try it. Make me a six-page A4 beginner workbook. Walk me through a pre-ride bike check, give me a practice log I can fill in by hand, and finish with questions I could ask a mechanic.

With PDF rendering available, you’ll get a six-page PDF to print and an editable HTML copy you can adapt for another learner.

## Build a longer career guide

The workbook defaults to **50 pages**, including the cover, worksheets, and sources. Ask for a different length, or tell your agent how much time you have to practice. The guide works backward from the reader’s next goal, such as qualifying for an apprenticeship or taking on a more advanced assignment. It explains what the decision-maker looks for, gives the reader a representative task to try and shows how to check the result before investing more time or money. Worksheets can be printed again on their own.

> I work in retail and want to try bookkeeping. Build a 24-page workbook around a fictional shop’s first month. Give me sample transactions to record, a reconciliation exercise with a worked answer, and a weekly study plan.

[Explore the workbook skill](skills/career-guide-book/SKILL.md) · [View the workbook HTML template](skills/career-guide-book/assets/workbook.html)

## Find places to contact

The directory skill researches employers, shops, studios, mentors, or training providers in a named area. Each listing explains why the place is relevant, gives a public contact route and a next step, and dates the evidence. Confirmed openings are labeled so you can tell where to apply and where to make an inquiry.

> Find bicycle repair shops within 20 km of Edinburgh city centre where I could ask about work experience. Include public contact details, mark any confirmed openings, and give me a tracker I can use to follow up.

Use the directory on its own or ask for it alongside a workbook for the same career. The two come as separate documents by default, so you can update the contacts as opportunities change.

[Explore the directory skill](skills/local-opportunity-directory/SKILL.md) · [View the directory HTML template](skills/local-opportunity-directory/assets/directory.html)

## Designed for paper

Both skills produce editable HTML and, when a renderer is available, a print-ready PDF. Letter or A4 sizing follows the intended locale, with US Letter as the fallback. Low-ink layouts, margins for double-sided binding, and space to write keep the pages usable on a home printer.

Reference documents and directories inherit the guide’s style, including when you request one later. You can ask for a different look for any individual document.

## Local installation and development

- **From a checkout** — Run `npx skills add .` at the repository root, or copy a complete folder from [skills/](skills/) into your agent’s skill directory.
- **Research and export** — Give your agent web access or supply sources for current requirements and opportunities. Without sources, the directory skill can give you a blank research worksheet. Without a PDF renderer, you can still work from the editable source.
- **Contributing** — Start with the [smoke tests](tests/README.md), [glossary](GLOSSARY.md), and [decision to ship two standalone skills](docs/adr/0001-standalone-skills.md). Keep examples fictional and personal documents and machine-specific configuration out of contributions.

[MIT License](LICENSE)
