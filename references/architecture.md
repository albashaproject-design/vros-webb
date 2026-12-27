# Architecture

Choose the simplest structure that meets the approved `PROJECT.md`, and that the owner can afford and maintain.

## 1. Choose the shape

| The owner needs | Start with |
|---|---|
| A few pages that rarely change | static pages, no database |
| Pages the owner edits, forms, listings | one server-rendered application and one database |
| Accounts, orders, a dashboard | the same, divided into clear modules |
| A screen that works like a desktop program (live editing, drag and drop) | a browser application for that part only |
| A mobile app or partners that use the same data | add a documented API to the same application |

One well-divided application is the default. Separate services only for a stated need, such as a different security zone or a job that would slow visitors down.

## 2. Choose the tools

Order of preference: what the project already uses, what the owner or their team knows, then a popular and maintained option.

Common strong choices: Python (FastAPI or Django), TypeScript (Next.js or a Node server), PHP (Laravel); PostgreSQL; Docker. These are examples, not requirements.

For each choice record: what it is for, why this one, the monthly cost, and what leaving it would take. Check its current version, support period and price in the official documentation.

Do not add a cache, queue, search engine or second database until a measurement shows the need.

## 3. Divide the code

- Group by business area (orders, products, accounts), not only by file type.
- Keep three concerns apart: receiving a request, the business rule, and storing data.
- One place for each rule. A price is calculated in one function that every page uses.
- Split a file when it holds several unrelated subjects, before it becomes the file that everyone fears to touch.
- Settings come from the environment and are checked at start.

## 4. Roles, routes and zones

Write a table of every page and action against every role: view, create, change, approve, delete. This table becomes the permission tests.

Decide which parts the public can reach. Where the risk justifies it, run the public site and the administration as separate copies of the application, each with its own secrets and database login, so that a break-in on one does not open the other.

## 5. Plan for failure

For every outside service (payment, email, maps), write: the time limit, what the visitor sees when it is down, and how the work is retried without happening twice.

## 6. Local setup

One documented command starts the whole project on a new computer, with sample data and no real customer data. Automated checks run the tests, a secret scan and a dependency scan on every change.

## Gate

The owner has approved: the shape, the tools with reasons and costs, the folder layout, the role table and the page list. Write them in `PROJECT.md`.
