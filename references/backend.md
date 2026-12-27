# Back end

Build one complete journey at a time: table, rule, route, page, test. A finished small part is worth more than ten half-built ones.

Read section 1 and 2 of [infrastructure.md](infrastructure.md) first: those security rules belong in the code from the first route.

## 1. Every route

In this order: who is asking, may they do this, may they do it **to this record**, is the input valid, then act.

- Refuse by default. A new route without a permission rule must fail a test.
- Validate type, length, range and allowed values. Handle empty, very long, negative and unreadable input with a clear refusal, never a crash.
- Reading never changes data. Actions that change data do not use links.
- Return the right status: not signed in, not allowed, not found, conflict, invalid, too many attempts.
- After a successful form, redirect, so that a refresh does not send it again.

## 2. Business rules

- Keep each rule in one function, with tests for the normal case, the limits and the refusal.
- Recalculate on the server everything the browser sends about prices, totals, discounts or ownership.
- Save only what the user changed. A value missing from a list (a suspended supplier, an archived category) must not be cleared by saving.
- Tell the user the truth: never show "saved" before the data is really stored. Check when the framework commits: some do it **after** the answer is sent. Test it with a rule that fails only at commit; the visitor must see an error.

## 3. Payments

- Use the provider's hosted page or components: card numbers never touch the site.
- The order is paid only after the provider's signed message is verified, not because the visitor returned to a page.
- Handle the same message arriving twice, late, or in the wrong order.
- Test in the provider's test mode: success, refusal, cancellation, refund and a lost connection.

## 4. Slow and outside work

- Give every outside call a time limit. Retry only what is safe to repeat.
- Move slow work (email, large pictures, reports) out of the visitor's request when it makes them wait.
- A failed job is recorded, visible to an administrator, and can be run again.

## 5. Lists and speed

- Page, search and sort on the server. Order by a unique column last, so that no record appears twice.
- Do not run one query per row. Count the queries on list pages.
- For anything cached, write how long it lives and what clears it. The owner's edit must appear at once.
- On start, load saved settings before serving visitors, so that they never see the defaults.

## 6. Errors and logs

- Visitors get a designed error page with a way back. Technical details go to the log only.
- Each request has an identifier that appears in the log and on the error page.
- Never log passwords, codes, tokens or full personal data.
- Provide a health address that says whether the application and its database really work.

## 7. When something breaks

1. Reproduce it and write down the exact steps.
2. Find the cause. Do not patch the symptom.
3. Write the test that fails because of it.
4. Search for every caller and every similar place, then fix the shared code once.
5. Run all tests and add the lesson to `LESSONS.md`.

After three failed attempts, stop and question the design instead of trying a fourth patch.

## Gate

- Every row of the role table has a test, including the refusals and another user's records.
- Money, stock and double submissions have tests.
- All tests ran, and the numbers are in `PROJECT.md`. A coverage percentage alone proves nothing: break one rule on purpose and confirm that a test notices.
