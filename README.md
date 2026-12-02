# Watchlog for Hermes Agent

Luxury watch prices for [Hermes Agent](https://hermes-agent.nousresearch.com), through the [Watchlog](https://www.watchlog.dev) API.

- **Find a watch** on the watch market: models by reference number with the lowest asking price, and single listings.
- **Know if a price is good**: the price history of a reference (all conditions, or only new or pre-owned, from one region or country) with its lowest, highest and average price.
- **Watch prices for you**: add models or listings to a watchlist, set a target price, and Watchlog checks them on a schedule and emails you when the price drops or the watch is back on the market. Hermes can add, adjust, check and remove them in conversation.

Prices in USD (`com`, default), EUR (`eu`) or GBP (`co.uk`).

## Contents

- [Install](#install)
- [How it works](#how-it-works)
- [Tools](#tools)
- [Is this a good price?](#is-this-a-good-price)
- [The watchlist](#the-watchlist)
- [Example prompts](#example-prompts)
- [Credits and errors](#credits-and-errors)
- [What it does on your machine](#what-it-does-on-your-machine)

## Install

```sh
hermes plugins install watchlog
```

Hermes asks for `WATCHLOG_API_KEY` during the install. Create a key in the [Watchlog dashboard](https://www.watchlog.dev/app).

Answer yes to `Enable 'watchlog' now?`, or run `hermes plugins enable watchlog` later. The tools join the `watchlog` toolset, which is on by default; turn it on or off in `hermes tools` like any other toolset. They stay hidden from the model until the API key is set.

## How it works

Each tool is one HTTPS call to `https://www.watchlog.dev/api/v1`, authenticated with your key. Watchlog reads prices from the watch market on a schedule and keeps every price it reads. Because that history is shared, a watch someone else already tracks comes with months of prices the day you look at it.

```
Hermes  ──tool call──▶  plugin  ──/api/v1/...──▶  watchlog.dev  ──scheduled checks──▶  the watch market
        ◀──JSON──────          ◀──JSON──────────            ──email alerts──▶  you
```

Most tools only read what Watchlog already knows and are free. Each price check of a tracked product (scheduled, or `watchlog_check_now`) costs 1 credit.

## Tools

| Tool | What it does | Input | Credits |
|---|---|---|---|
| `watchlog_search_watches` | Search the watch market to find what to track: watch models matching the keywords first (watch_id is their reference number, price the lowest asking price last seen across the market), then current listings (watch_id is the listing id, price its asking price). Up to 30 searches per hour. | `query` | free |
| `watchlog_price_history` | Every price Watchlog has read for the reference number or listing id over the period (90 days by default), with the lowest, highest and average. Up to 600 reads per hour. | `watch_id` | free |
| `watchlog_track_product` | Adds a watch to the watchlist by reference number, narrowed or not to a condition and region (126610LN:used:europe), by listing id or by listing link, with an optional target price and check interval. | `product` | 1 per check |
| `watchlog_list_tracked` | The watchlist with current prices and trends. Filters: `drops`, `target`, `out_of_stock`, `attention`, `paused`. | none | free |
| `watchlog_tracked_product` | One tracked product: price, stock, target, check interval, last error and full price history. | `product_id` | free |
| `watchlog_update_tracking` | Changes the target price, drop and restock alerts, check interval, or pauses and resumes checks. | `product_id` | free |
| `watchlog_check_now` | Checks the price right away, at most once every 5 minutes. | `product_id` | 1 |
| `watchlog_stop_tracking` | Removes the product and its price history from the watchlist. | `product_id` | free |
| `watchlog_account` | Plan, credits left, tracked products and their monthly credit use, alert email cost, readable history, requests left on the free plan. | none | free |

Every tool that takes a reference number or listing id also takes `marketplace` (`com`, `eu`, `co.uk`; `com` by default).

## Is this a good price?

Ask Hermes and it combines two free calls:

1. `watchlog_search_watches` finds the reference number or listing id if you gave a name.
2. `watchlog_price_history` shows where today's price sits between the lowest, highest and average of the last months.

When the watch has no history yet, `watchlog_track_product` starts one.

## The watchlist

- **Adding:** `watchlog_track_product` adds a watch by reference number, narrowed or not to a condition and region (126610LN:used:europe), by listing id or by listing link. The first check runs within seconds; `wait: true` returns its result in the same answer.
- **Alerts:** with `target_price`, Watchlog emails the account owner when the price reaches it. With `alert_on_drop`, it emails on every drop and when the watch is back on the market. Each alert email costs credits (20 on the free plan, 10 with a pack or Starter, 3 on Pro, 1 on Business); on the free plan, only the first 5 products with an alert send emails.
- **Interval:** `interval_minutes` is 1440 (daily) by default. Faster checks need a credit pack or a paid plan: every 60 minutes with a pack or Starter, 30 with Pro, 5 with Business.
- **Cost:** each check costs 1 credit, so a product checked daily uses about 30 credits a month. Failed checks are refunded. `paused: true` stops the checks and the cost without losing the history.
- **Removing:** `watchlog_stop_tracking` deletes the product and its history; its description tells the model to ask you first.

## Example prompts

- "Is $14,500 a good price for a pre-owned Rolex Submariner Date 126610LN in Europe?"
- "Show me the price history of the Patek Philippe 5711/1A-010 over the last year, in EUR."
- "Track the 126610LN new, sold by dealers in Germany, and tell me when it drops under €13,000."
- "Track this listing until it sells: https://…"
- "Which watches on my watchlist are cheaper than when I added them?"
- "How many Watchlog credits do I have left, and how many does my watchlist use per month?"

## Credits and errors

- Searching, history, the watchlist and the account are free. Price checks cost 1 credit each, alert emails a few. The cost is in each tool's description, so the model knows it before it calls. The free plan includes 200 API requests a month and reads the last 30 days of history; a plan or a credit pack lifts both. Plans and prices: [watchlog.dev/pricing](https://www.watchlog.dev/pricing).
- Errors come back to the model as `{"error": "Watchlog: <message>"}` with the API's own message (invalid key, no credits left, rate limit), so it can fix the input instead of stopping. When a scheduled check fails, the reason is in the product's `last_error`.
- Calls time out after 60 seconds.

## What it does on your machine

- **Network:** calls `https://www.watchlog.dev/api/v1` only, with your `WATCHLOG_API_KEY`, and refuses a redirect to any other address, so the key never leaves that host. Some calls use credits on your Watchlog account.
- **Credentials:** reads the key only through Hermes's secret scope. It stores nothing.
- **Nothing else:** no files written, no processes started, no telemetry, no self-update. Standard library only, no dependencies.

## Development

```sh
python -m pytest
```

The tests mock the network and run without Hermes installed.

## Contact

- Source: https://github.com/watchlogdev/hermes-plugin-watchlog
- Watchlog: https://www.watchlog.dev
- Issues: https://github.com/watchlogdev/hermes-plugin-watchlog/issues

## License

MIT

Watch brand and model names are trademarks of their respective owners. Watchlog is an independent service, not affiliated with any watch brand, dealer or marketplace.
