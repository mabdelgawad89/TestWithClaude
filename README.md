# TestWithClaude

A tiny demo of an **automated daily update** on GitHub.

Every day, a GitHub Action runs a small Python script that picks a new quote
and rewrites the section below. Nobody has to touch anything.

## Quote of the day

<!-- QUOTE:START -->
> "The secret of getting ahead is getting started."
>
> — Mark Twain

_Last updated: (waiting for the first run)_
<!-- QUOTE:END -->

## How it works

- `scripts/update_quote.py` picks a quote based on today's date and replaces the
  text between the `QUOTE:START` and `QUOTE:END` markers in this file.
- `.github/workflows/daily-quote.yml` runs that script every day at 08:00 UTC
  and commits the change.
- To run it right away: open the **Actions** tab → **Daily quote** →
  **Run workflow**.
