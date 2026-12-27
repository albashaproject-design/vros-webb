# Database

The database outlives the code. Put the important rules in it, so that a bug in one page cannot break the data.

Examples use PostgreSQL. With another database, use its equivalent.

## 1. Design the tables

- Start from the real things and events of the business, using the owner's words.
- Every table has a primary key. Every relation has a foreign key with a chosen delete rule.
- Use constraints: required, unique, allowed values, quantity above zero, end after start.
- **Money:** an exact decimal type or whole minor units, never floating point, with the currency stored.
- **Time:** store with a time zone, in UTC. Show it in the owner's time zone. Decide what "today" means for reports.
- **Text:** support every language of the site. Decide how search treats letter variants, accents and local digits.
- **Quantities and counters:** use a type large enough, and refuse a value beyond the limit with a clear message, not a crash.
- Index foreign keys and the columns that real queries filter or sort by. Confirm slow ones with the query plan on realistic data.

## 2. Money, stock and history

- Record movements and calculate the balance from them. Never keep only a number that gets overwritten.
- A confirmed document is corrected by a new entry, not by a silent edit. If editing is allowed, keep who, when, before and after.
- Copy the price and name into the order line: a later price change must not alter an old invoice.
- Prefer "archived" to deletion for anything that a record points to.

## 3. Two things at once

- Wrap steps that belong together in one transaction.
- Lock the row, or use a conditional update, before checking and changing stock or a balance.
- Give each submission a unique request number with a unique constraint, so that a double click or retry creates one record. The number must belong to the same user.
- Keep a version on records that two people may edit. Refuse the older save and show what changed.
- Never open a second connection while a request already holds one: under load, everyone waits for everyone.
- Limit how many requests may ask for a connection at once, and make them wait **without** occupying a worker. If waiting requests take every worker, those that hold a connection cannot finish and the site freezes.

## 4. Migrations

- Every change to the structure is a migration file in the repository. Never change production by hand.
- Before running one, **print the name of the target database** and its current version. A tool may read a different setting from the application's.
- Order matters. Adding something that the new code needs: migrate first, then deploy. Removing something: deploy the code that stops using it first, then migrate.
- Large tables: add the column, fill it in batches, then make it required. Avoid long locks.
- Test on an empty database and on a copy with realistic data. Write how to undo it, or say that only a restore can.
- Take a fresh backup before every production migration.

## 5. Sample data

Create a repeatable set of invented data: thousands of rows, long names, missing pictures, every status, and records near midnight. Never copy real customers' data to a developer's computer without the owner's decision and masking.

## Gate

- All migrations run from empty, and the last one runs on a copy with data.
- Tests prove that the important constraints refuse bad data and that simultaneous requests do not duplicate or oversell.
- The owner has confirmed the names, statuses and money rules in plain words.
