# GenLayer Builder Submission — EventSwap

## Title
EventSwap: Event-Triggered DEX Orders Verified by GenLayer Intelligent Contracts

## Category
Projects / Intelligent Contracts

## Short description
EventSwap is a DEX order platform where crypto holders sign a signature on their assets: if a real-world event happens, or prediction-market odds for it reach a chosen level, their token is swapped, sold, or hedged automatically.

## Problem
Holders hold blindly during uncertain news. Elections, SEC/Fed rate decisions, ETF approvals, hacks, listings, and fast-moving Polymarket odds can move markets before a holder reacts. Normal limit orders only watch price and time; they cannot judge whether a real-world event happened.

## Solution
Users create signed trigger orders from preset dropdowns only — users do not write events or conditions in free text:
- Token and amount
- Preset event type (10 owner-curated types): Polymarket odds hit %, election result, Fed/SEC rate decision, ETF approval, token listing, hack/security, war/geopolitics, earnings, price+news, time holding period
- Catalog event chosen from owner-curated list
- Preset condition: odds >= 50/70/90%, event happens yes/no, rate cut/hike, approved/rejected, price drops on bad news, date reached
- Action: swap to stablecoin, sell, swap to another token, or hedge signal
- Expiry

The platform owner continuously adds new daily news events users can sign against, because world news comes daily and some of it affects financial markets.

## Why GenLayer is central
A normal DEX cannot verify news. A GenLayer Intelligent Contract reads prediction-market odds and news sources, validators reach consensus on whether the event truly happened, and only then the signed order becomes executable for DEX swap execution. GenLayer is the event-verification layer of the whole workflow.

## MVP delivered
Static demo web app (GitHub Pages / Vercel ready):
- Trigger order form with preset event-type / catalog-event / condition dropdowns (no user free-text events)
- Owner add-news-event section: admin adds daily event to catalog, instantly selectable by users
- Event catalog display (10 types)
- Orders and catalog saved in localStorage
- Odds/outcome trigger simulation
- Mock swap execution
- GenLayer role explanation
- Intelligent Contract source `contracts/event_swap.py`: owner adds events (type/title/source), users create preset trigger orders, `check_event` reads the source via `gl.nondet.web.render` + `gl.nondet.exec_prompt`, validators agree via `gl.eq_principle.prompt_comparative`, triggered orders exposed via `get_executable_orders()`. Honest status: contract **deployed and tested on GenLayer Studionet** (chain 61999) at `0x0BA9a7764CA483B3F592119B91FE7CB1afBDA838`, deploy tx `0xa63a894b5761179984bbf3c1ece3e4fbaabc84e9c7de2a600205af058018ca59`; `add_event`/`create_order`/`check_event` verified live, order correctly stayed waiting without proof. No funds, no real swaps, frontend not yet wired to contract.

No real money or wallet in MVP.

## Roadmap
Connect frontend to deployed Studionet contract, Polymarket feed, wallet-signed orders, DEX/aggregator execution, daily news catalogue, risk controls and audits.

## Links to add before submitting
- Demo URL: https://umarkhamis44.github.io/eventswap/
- GitHub repo: https://github.com/Umarkhamis44/eventswap
- Video demo: TODO
