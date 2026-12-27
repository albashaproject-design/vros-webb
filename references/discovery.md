# Discovery: the interview

The site can only be as good as what you know about the project. Ask thoroughly, but never waste the owner's time.

## How to ask

- Ask in rounds of up to four related questions, with a question tool if there is one. Finish a round, then choose the next one from the answers.
- Give two to four concrete options with their effect, the recommended one first. Always allow "you decide" and a free answer.
- Skip what the owner already said, what the existing code shows, and what cannot apply. Never ask the same thing twice.
- For a non-technical owner, ask about needs and turn the answers into technical choices yourself. Ask technical owners about tools directly.
- When an answer is vague ("something modern"), ask for an example or show two options.
- When two answers conflict (a tiny budget and a large feature list), say so and settle it now.
- Tell the owner which round this is and how many are left. If they want to stop early, choose sensible defaults and mark them **assumed** in `PROJECT.md`.

## Round 1: purpose

- What is the business or idea, in one sentence?
- Who visits, on which device, and in what situation?
- What is the one action a visitor should take (buy, book, call, sign up, read)?
- How will the owner know that the site works: which number should rise?

## Round 2: scope and content

- Which pages and features must exist on day one? Which can wait?
- Which languages? Is any written right to left? Which is the default?
- Who supplies the text and photos, and what is ready now?
- Which sites do they like and dislike, and what exactly about them?

## Round 3: identity and look

- Is there a logo, colours, a typeface or packaging to respect?
- Three words for how it should feel, and one word for what it must never feel like.
- Dark mode: yes, no, or follow the device?
- How much motion: none, subtle, or expressive?

## Round 4: people and data

- Who signs in? List each role, what it may see and what it may change.
- How do accounts start: self sign-up, invitation, or approval by an admin?
- What data is stored? Which of it is personal, financial or medical?
- How long is it kept, and who may export or delete it? Which country's rules apply?
- What must never happen (one customer seeing another's orders, an invoice changed silently)?

## Round 5: dashboard

First ask whether they want one, and explain it: a private area to run the site without a programmer. If yes:

- **Who uses it**, and what does each person do there every day? The daily task goes on the first screen.
- **What to manage:** page text, products, orders, bookings, users, messages, files, settings.
- **What to see at a glance:** at most a handful of numbers that lead to an action. For each: which decision does it support?
- **Reports:** which period, filters, export format and printing?
- **Alerts:** what deserves a message now, by which channel, and to whom?
- **Permissions:** who can view, edit, approve and delete? Is a record of who changed what needed?
- **Approval steps:** what must a second person confirm?
- **Corrections:** can a mistake be undone, and must history be kept (money always needs it)?
- **Device:** desktop, phone or both? How many records are expected in a year?
- **Access:** open on the internet with two-step sign-in, or only on a private network?

## Round 6: money and outside services

Only when it applies:

- Payment: which providers work in the owner's country? Cash on delivery? Refunds? Taxes?
- Prices: who sets them, and are there several price lists?
- Messages, maps, delivery, accounting or other systems to connect? Do accounts already exist?

## Round 7: architecture and tools

For a technical owner, ask. Otherwise propose, with a reason:

- Languages, frameworks or tools they already use, want or refuse.
- Who maintains the code later, and what do they know?
- Code structure: one application, or separate parts? Default to one well-divided application; split only for a stated need.
- Server-rendered pages or a browser application? Prefer server-rendered for content sites and forms.
- Repository, automated checks, and who approves changes.

## Round 8: hosting, safety and money

- Is there a domain, a server or a hosting account? What monthly budget?
- Expected visitors on a normal day and on the busiest day.
- How long may the site be down? How much data may be lost: a day, an hour, nothing? These two answers decide the backup plan.
- Where may the data be stored? Who receives an alert at night?
- Any deadline that cannot move?

## Close the interview

Write `PROJECT.md` and show the owner a summary they can read in a minute:

1. Goal, audience and the main action
2. Pages and features: now, and later
3. Roles and permissions, as a table
4. Dashboard: screens, numbers and alerts
5. Look and feel
6. Stack, structure and hosting, each with its reason and monthly cost
7. Security, encryption and backup targets
8. Assumptions, risks and open questions

Ask for approval or corrections. Do not write code before the yes.
