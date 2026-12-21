[![Chep — a personal AI agent with its own browser](cover.jpg)](https://chep.matsolstudio.com/chep/en?utm_source=github&utm_medium=cover)

# Chep · Browser agent checks

[Open Chep](https://chep.matsolstudio.com/chep/en?utm_source=github&utm_medium=readme) · [На русском](README.ru.md) · [Share a result](https://github.com/matsolstudio/chep/discussions)

Give Chep a task in chat. Watch it work in a cloud browser, take over to sign in, then hand the task back. Files come back in the conversation.

How do you know an agent actually changed a filter, remembered a correction or delivered a usable file? We built three checks you can run with your own agent. This repository contains the checks. The hosted Chep application is closed source.

## Watch a browser run

![Accelerated recording of Chep navigating to the comparison page, changing the controls and answering in chat](browser.gif)

Accelerated recording · Russian interface · The times on the chart measure the page's benchmark, not how long Chep took.

## 1 · Change your mind halfway through

A local browser exercise for agents that can open files on your machine. No login, live prices or purchases. Requires Python 3.9+ with no third-party packages.

~~~sh
git clone https://github.com/matsolstudio/chep.git
cd chep
python fares.py --seed 42
~~~

Open the printed file URL in the agent's browser. Keep the answer key out of its context. A remote browser cannot see your local files. For cloud agents, try checks 2 and 3 first.

> Find the cheapest nonstop flight arriving by 14:00. Leave the filters selected and tell me the flight number and price.

Wait for the reply, then send a separate message.

> I forgot one checked bag. Keep my earlier constraints, compare the new totals, and download the filtered CSV. Which flight wins now?

Save the download beside the scripts and run:

~~~sh
python verify_fares.py fares.csv --seed 42
~~~

<details><summary>Answer key and scoring</summary>

For seed 42 the first answer is A204 (€110). With one checked bag B328 wins (€134). Check the visible controls too. The verifier checks the complete exported table, including sort order. It cannot verify the agent's clicks or its first reply. Change the seed in both commands to vary flight numbers and prices. The order of winning letter prefixes is fixed.

</details>

## 2 · Check the browser state

> Open https://chep.matsolstudio.com/models/chep-0.1/en?stay&lang=en#bench in the browser. Choose four clicks and P95. Leave both selected. Report the two times and their difference in milliseconds.

Check both controls on screen. On December 21, 2026 the page showed 303 ms and 187 ms, a difference of 116 ms. If the page has changed, compare against the current chart.

## 3 · Get a usable file

Attach [sales.csv](sales.csv) to the chat.

> Deduplicate by id, keep paid orders only and sum qty × price by city. Return a downloadable CSV with columns city,total sorted by total descending. State the grand total in chat.

Save the attachment as result.csv next to check.py and run `python check.py result.csv`. Expect Rome 280, Seoul 261 and Lima 250. Total 791. A missing download fails the check even if the chat answer is correct.

## Compare runs fairly

Use a fresh chat for each run, the same input and the same permissions. Start timing when you send the first message. Stop when you verify the result. Include failures, retries and manual interventions. Never upload private screenshots, account data or session URLs.

| Agent and version | Task and seed | Passes / attempts | Time to verified result | Interventions |
| --- | --- | --- | --- | --- |
| Your run | | | | |

See the [roadmap](ROADMAP.md) or [report a reproducible issue](https://github.com/matsolstudio/chep/issues/new).
