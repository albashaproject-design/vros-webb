# Design: a site that does not look AI-made

A site looks machine-made when nothing in it belongs to this owner. The cure is a decision for every element, taken from the business itself: its product, place, materials, words and customers.

What the owner explicitly asks for wins over any rule here. Tell them the trade-off once, then do it well.

## 1. Find a direction before drawing

1. Collect real material: product photos, packaging, the shop, old signs, how customers talk.
2. Write one sentence that could describe only this site.
3. Choose one memorable idea (a photo treatment, a layout, a typeface, an interaction) and keep everything else quiet.
4. Offer two or three truly different directions with small samples, not three colours of one layout. Build the chosen one.

**The cover test:** hide the logo and the name. If the page would suit any company, start again.

## 2. Write the design system first

Record it in `PROJECT.md` and define it once in code as variables. Every page uses it, including sign-in, errors, emails and the dashboard.

| Part | Limit |
|---|---|
| Type families | 2 at most, and they must fully support every language of the site |
| Type sizes | 8 at most |
| Text colours | 8 at most, each with a role |
| Corner radii | 2 or 3 |
| Spacing | multiples of 8, with 4 for small gaps |
| Buttons | one family: main, secondary, quiet, dangerous |
| Shadows | 1 or 2, only where something really floats |

Define light and dark values together if both exist.

## 3. The 18 checks

A number over a limit is a question, not a verdict. Look at the page and decide.

| # | Check | It fails when |
|---|---|---|
| 1 | Generic template | it fails the cover test; three identical cards; a small label above every heading; filler sentences |
| 2 | Gradients | more than one on a page |
| 3 | Glass effects | blurred translucent panels used as decoration |
| 4 | Type | over the limits; letter spacing on Arabic or another joined script, because it breaks the letters apart |
| 5 | Visual order | with half-closed eyes, no single thing comes first; more than one main button in a section |
| 6 | One system | a field or button looks different on two pages |
| 7 | Colour | colours without a role; colour as the only sign of a state |
| 8 | Spacing | section edges do not line up; content touches the footer |
| 9 | Icons | emoji used as icons; mixed icon families; icons that explain nothing |
| 10 | Images | stock or generated pictures passed off as the owner's product, team or place |
| 11 | Small interactions | a button without hover, press, focus or busy state; a form that can be sent twice |
| 12 | Motion | sections that fade in on every scroll; cards that tilt; endless movement; anything that ignores `prefers-reduced-motion` |
| 13 | Responsive | sideways scrolling; form text under 16 px, which makes iPhones zoom in; hover-only instructions on a phone |
| 14 | Accessibility | weak contrast, missing labels, invisible focus, or a task that the keyboard cannot finish |
| 15 | Speed | the page is heavier or slower after the design than before it |
| 16 | Visitor's journey | more than three taps from the home page to the main goal |
| 17 | Conversion | the main action is not visible on a phone without scrolling; the form asks for more than it needs |
| 18 | Full review | any page type not viewed at about 390 and 1280 px, in every language and theme |

Automated accessibility tools miss things. Check contrast by eye on numbers, on text over pictures and inside dialogs. Do not promise a conversion rate; only real visitors show it.

## 4. Words

- Write as the owner speaks to a customer: concrete, short, specific.
- Remove empty claims ("innovative solutions", "seamless experience"). Replace them with a fact, or with nothing.
- A button names its result: "Book a table", not "Submit". Read it aloud for a second meaning ("Book today" is not "Book this day").
- A title that states a status must change when the status changes.
- An error says what happened and what to do next, and keeps what the visitor typed.
- Once the owner edits a text, their wording is the approved one. Never restore the default.

## 5. Right-to-left and mixed text

- Set `lang` and `dir` on the page, and use logical CSS (`margin-inline`, `inset-inline`), not left and right.
- Mirror arrows and progress; do not mirror logos, photos, phone numbers or media controls.
- Check phone numbers, prices and Latin names inside right-to-left sentences.
- Test with the longest real names in each language.

## 6. Every state, not only the perfect one

For each screen, design: empty, loading, error, no permission, one item, thousands of items, very long text, missing picture, slow or lost connection, and expired session.

## 7. Dashboard

- It is a work tool. Clarity and speed come before decoration.
- The first screen answers "what needs me now?" and links to the action.
- Show a number only with its period, unit and comparison. Use a chart only when the shape matters.
- Tables: search, filter, sort and page on the server; keep the filters after going back.
- Do not render an edit form for every row: open one at a time.
- Show the owner's local time and currency format everywhere.
- Confirm dangerous actions by naming what will be affected. Offer undo where possible.
- When two people edit the same record, tell the second one. The last save must never win silently.
- Save only the fields that changed, and never clear a value because its option was missing from a list.

## 8. Before the gate

1. View screenshots of every page type at phone and desktop width. Do not trust the code alone.
2. Go through the 18 checks and record each one as pass, fail or not checked.
3. Try the main journey on a real phone if the owner can; a small window is not a phone.
4. Show the owner the result, and "before and after" for a redesign, on a copy and not on the live site.
