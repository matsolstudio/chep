# Chep by Matsol Studio

[Try Chep](https://chep.matsolstudio.com/chep/en?utm_source=github&utm_medium=readme) · [На русском](README.ru.md)

Watch Chep work in a cloud browser, take over when you need to, and get files back in chat.

## Test the result

Two small tasks for testing a browser agent. Run them with [Chep](https://chep.matsolstudio.com/chep/en) or another agent. These are public test fixtures, not the Chep application source.

## 1. Check what the agent clicked

> Open https://chep.matsolstudio.com/models/chep-0.1/en?stay&lang=en#bench in the browser. Select four clicks and P95. Leave both selected. Report the two times and their difference in milliseconds.

Check the selected controls on screen as well as the answer. The December 21, 2026 page shows 303 ms and 187 ms, a difference of 116 ms. These are page values, not the agent's response time.

## 2. Verify a downloaded file

Attach sales.csv and ask:

> Deduplicate on id, keep paid orders only and sum qty multiplied by price by city. Return a downloadable CSV with columns city,total sorted by total descending. State the grand total in chat.

Download the result and run python check.py result.csv with Python 3. No dependencies or network access required.

Expected rows in order: Rome 280, Seoul 261, Lima 250. Total 791. A missing attachment counts as an incomplete task.

For feedback include the failing step, browser and language. Never post account details, session URLs or private files.

