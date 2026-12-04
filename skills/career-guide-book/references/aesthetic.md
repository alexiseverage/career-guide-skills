# Print styles

Offer one choice for the set when the reader has not chosen a style, even if the content brief is complete.

> Which look would you like? Warm Minimalism is the built-in default, with serif headings and a muted olive accent. Plain print is black and white for photocopying. You can also name another aesthetic or explore one with Aesthetic Frontend Skills (AFS).

A named look counts as the choice. For a no-questions brief or an unavailable reader with no stated preference, use Warm Minimalism. An explicit request for unstyled, plain, or black-and-white output selects Plain print.

## Built-in looks

Use the starter HTML with the root attribute `data-style="warm"` for Warm Minimalism or `data-style="plain"` for Plain print. Both ship with this skill and work offline. Warm Minimalism uses warm charcoal text, serif titles, and restrained olive accents on white paper. Give covers and section openings the strongest treatment. Plain print uses neutral ink and sans-serif headings. Keep deadlines visible, labels legible in grayscale, and writing space and duplex gutters usable in both versions.

## Companions and custom styles

Reuse the guide’s choice for a directory, source companion, or later reference document. Carry its heading typography, accent, and rules into a layout suited to listings or citations. Apply a document-specific override only to the named companion.

For a custom look, use the reader’s brief. If [Aesthetic Frontend Skills](https://github.com/alexiseverage/aesthetic-frontend-skills) is available, use `aesthetic-literacy` and `aesthetic-application` to adapt the style to paper. If it is missing, offer project-scope installation with permission:

```sh
npx skills add alexiseverage/aesthetic-frontend-skills
```

If installation is declined or unsupported, proceed with the available style brief and preserve the print constraints.
