# P30 (10 Dec 2026) — Dividend record/ex-date history + announcement date (PREEX test ke liye)

ROLE: You are a careful Indian-market data researcher. Research only — no buy/sell advice.

GOAL: Build a CSV of dividend corporate actions for NSE-listed companies (start with Nifty 200 names; more if possible), 2015–2026, so that a study can check whether the "pre-ex-dividend run-up" (buy ~7 trading days before ex-date, sell the day before) still works when we only use information known at the ANNOUNCEMENT date.

For each dividend event give these columns:
symbol, company, dividend_type (final/interim/special), amount_per_share_rs, announcement_date (date the board/company first disclosed the record date to the exchange), record_date, ex_date, source_url, label (CONFIRMED = seen on BSE/NSE/company filing; REPORTED = from a secondary site like Moneycontrol/Tickertape/Trendlyne; UNSURE).

Rules:
- Think from all sides: announcement_date is the hard part. Use BSE corporate announcements ("Record Date" / "Outcome of Board Meeting" filings) or the board-meeting outcome date. If you can only find the ex-date, leave announcement_date empty and say so — never guess.
- Also list: which free sources give the full history in bulk (BSE corporate actions download? Trendlyne? any GitHub/Kaggle dataset?), with exact URLs and whether they need login.
- Output: (1) the CSV (as many rows as you can, quality first), (2) a short table of sources (URL, coverage years, bulk download yes/no, login yes/no), (3) any caveats (SEBI LODR notice period for record dates, changes over time).
- Keep the reply under ~300 lines.
