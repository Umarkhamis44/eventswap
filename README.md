# EventSwap

Event-triggered DEX orders based on prediction-market odds, real-world news, and time.

## Problem
Crypto holders often hold blindly when uncertain news comes: elections, SEC/Fed decisions, rate cuts, hacks, listings, or prediction-market odds moving fast. Price-only limit orders cannot react to real-world events.

## Idea
A user signs one order on their assets:

> If this event happens, or odds for it reach my level, swap/sell/hedge my token.

Examples:
- If Polymarket odds that a US president may lose election reach 70%, swap ETH to USDC.
- If SEC/Fed announces a rate cut or ETF decision, sell or buy.
- Sell this token after holding for two years.
- Platform owner continuously adds new daily news events users can sign against, because world news comes daily and some news affects financial markets.

## Why GenLayer
A normal DEX can check price, but cannot judge news. A GenLayer Intelligent Contract can read prediction-market odds and news sources, validators agree whether the event truly happened, and only then the order becomes executable.

Flow: `User signs order -> Intelligent Contract watches event -> validators verify -> DEX executes swap`

## MVP demo
Static web app, no backend:
- Create trigger order: token, amount, then preset dropdowns only — users do NOT write event/condition free text
- Owner-curated preset event catalog (10 types): Polymarket odds hit %, election result, Fed/SEC rate decision, ETF approval, token listing, hack/security, war/geopolitics, earnings, price+news, time holding period
- Preset conditions per type: odds >= 50/70/90%, odds <= 30%, event happens yes/no, rate cut/hike, approved/rejected, price drops on bad news, date reached
- Owner section: admin adds new daily news event (type + title) to catalog; it appears instantly in user dropdowns
- Orders and catalog saved in browser localStorage
- Simulate odds/outcome trigger
- Mock swap execution
- Explanation of GenLayer Intelligent Contract role

Open `index.html` locally, or host free on GitHub Pages / Vercel / Netlify. No domain required for MVP; a custom domain can be added later.

## Intelligent Contract
`contracts/event_swap.py` — GenLayer Intelligent Contract (written, **not deployed**):
- Owner `add_event(type, title, source)` adds daily news events with a source URL
- User `create_order(token, amount, event_id, condition, action, expiry)` signs a preset trigger order
- `check_event(event_id)` renders the source page (`gl.nondet.web.render`), an LLM judges preset conditions (`gl.nondet.exec_prompt`), validators must agree on the same triggered order set (`gl.eq_principle.prompt_comparative`) before orders become `triggered`
- `get_executable_orders()` lists triggered orders for a future DEX executor
- Holds no funds and executes no swaps itself; deployment, wallet signing, DEX execution and audit are next steps

## Roadmap
1. Deploy/test Intelligent Contract on GenLayer testnet
2. Polymarket odds feed integration
3. Wallet signing (EIP-712 style orders)
4. DEX swap execution / aggregator routing
5. Daily news event catalogue added by platform owner (owner add-event section already in MVP demo)
6. Short/hedge actions where legally and technically supported

## Safety
Demo only. No real money, no wallet, no real swaps in this MVP. Production needs audits, clear risk warnings, and legal review for derivatives/shorting.
