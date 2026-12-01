"""Tool schemas (what the model reads) and how each tool maps to the API."""

# name: (description, JSON schema of the arguments, "METHOD /path" ("/path" alone is a GET), {argument: API parameter}, fixed parameters)
TOOLS = {
    'watchlog_search_watches': (
        'Search the watch market to find what to track: watch models matching the keywords first (watch_id is their reference number, price the lowest asking price last seen across the market), then current listings (watch_id is the listing id, price its asking price). Free, up to 30 searches per hour.',
        {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Search keywords."
                },
                "marketplace": {
                    "type": "string",
                    "enum": [
                        "com",
                        "eu",
                        "co.uk"
                    ],
                    "description": "Currency of the prices: com (USD, default), eu (EUR) or co.uk (GBP)."
                }
            },
            "required": [
                "query"
            ]
        },
        '/search',
        {'query': 'query', 'marketplace': 'marketplace'},
        {},
    ),
    'watchlog_price_history': (
        "Price history of a watch: every price Watchlog has read for a reference number or listing id in this currency, oldest first, with the lowest, highest and average over the period (90 days by default). A reference with filters (126610LN:used:europe) has its own history, apart from the whole market's (126610LN). Free, up to 600 reads per hour; the free plan reads the last 30 days. Empty when nobody tracks it yet: watchlog_track_product starts the history.",
        {
            "type": "object",
            "properties": {
                "watch_id": {
                    "type": "string",
                    "description": "Watch reference number (126610LN), optionally narrowed to a condition and sellers' region (126610LN:used:europe), or listing id (id49860660)."
                },
                "marketplace": {
                    "type": "string",
                    "enum": [
                        "com",
                        "eu",
                        "co.uk"
                    ],
                    "description": "Currency of the prices: com (USD, default), eu (EUR) or co.uk (GBP)."
                },
                "days": {
                    "type": "integer",
                    "minimum": 1,
                    "maximum": 730,
                    "description": "History period in days. Default: 90. The free plan reads the last 30."
                }
            },
            "required": [
                "watch_id"
            ]
        },
        '/history',
        {'watch_id': 'watch_id', 'marketplace': 'marketplace', 'days': 'days'},
        {},
    ),
    'watchlog_track_product': (
        "Add a watch to the watchlist so Watchlog checks its price on a schedule and emails on drops, when it is back on the market, or when it reaches a target price. A model by reference number (126610LN) is priced at the lowest asking price among the current listings that match its filters: narrow it with a condition (new or used) and a sellers' region (europe, north-america, asia-pacific, middle-east) or country (us, de, it, uk, fr, ch, es, nl, be, at, pl, jp, hk, sg, ae, ca, au), after colons, condition first: 126610LN:new, 126610LN:used:europe, 5711/1A-010:de. A listing id (id49860660) or listing link is priced at its asking price until it sells. Each check costs 1 credit (about 30 credits a month when checked daily). Each alert email costs credits too (20 on the free plan, 10 with a pack or Starter, 3 on Pro, 1 on Business); on the free plan only the first 5 products with an alert send emails. The first check runs within seconds; set wait to get its result in the answer.",
        {
            "type": "object",
            "properties": {
                "product": {
                    "type": "string",
                    "description": "Reference number (126610LN), with its filters if any (126610LN:used:europe), listing id (id49860660) or listing link."
                },
                "marketplace": {
                    "type": "string",
                    "enum": [
                        "com",
                        "eu",
                        "co.uk"
                    ],
                    "description": "Currency of the prices: com (USD, default), eu (EUR) or co.uk (GBP)."
                },
                "target_price": {
                    "type": "number",
                    "description": "Email the account owner when the price goes at or below this amount."
                },
                "interval_minutes": {
                    "type": "integer",
                    "enum": [
                        5,
                        30,
                        60,
                        360,
                        720,
                        1440
                    ],
                    "description": "Minutes between two price checks: 1440 (daily, default), 720, 360, 60, 30 or 5. Faster than daily needs a credit pack or a paid plan: 60 with a pack or Starter, 30 with Pro, 5 with Business."
                },
                "wait": {
                    "type": "boolean",
                    "description": "Answer once the first check is done (up to 45 seconds)."
                }
            },
            "required": [
                "product"
            ]
        },
        'POST /products',
        {'product': 'product', 'marketplace': 'marketplace', 'target_price': 'target_price', 'interval_minutes': 'interval_minutes', 'wait': 'wait'},
        {},
    ),
    'watchlog_list_tracked': (
        "List the products on the Watchlog watchlist, newest first, with each one's current price, stock, target and recent price trend. Filter by reference number or listing id to know whether a watch is tracked, or with filter: drops, target, out_of_stock, attention, paused. Free.",
        {
            "type": "object",
            "properties": {
                "watch_id": {
                    "type": "string",
                    "description": "Only this reference number or listing id."
                },
                "marketplace": {
                    "type": "string",
                    "enum": [
                        "com",
                        "eu",
                        "co.uk"
                    ],
                    "description": "Only watches priced in this currency."
                },
                "filter": {
                    "type": "string",
                    "enum": [
                        "all",
                        "drops",
                        "target",
                        "out_of_stock",
                        "attention",
                        "paused"
                    ],
                    "description": "Which products: all (default), drops (cheaper than when added), target (at or below the target price), out_of_stock (no offer at the last check), attention (last check failed) or paused."
                },
                "page": {
                    "type": "integer",
                    "minimum": 1,
                    "description": "Page number. Default: 1."
                },
                "limit": {
                    "type": "integer",
                    "minimum": 1,
                    "maximum": 100,
                    "description": "Products per page. Default: 20."
                }
            },
            "required": []
        },
        '/products',
        {'watch_id': 'watch_id', 'marketplace': 'marketplace', 'filter': 'filter', 'page': 'page', 'limit': 'limit'},
        {},
    ),
    'watchlog_tracked_product': (
        'Get one tracked product: its latest state (price, stock, target price, check interval, last error) and every price read over the period (90 days by default), including reads made before it was added. Free.',
        {
            "type": "object",
            "properties": {
                "product_id": {
                    "type": "string",
                    "description": "product_id of a tracked product, from watchlog_track_product or watchlog_list_tracked."
                },
                "days": {
                    "type": "integer",
                    "minimum": 1,
                    "maximum": 730,
                    "description": "History period in days. Default: 90. The free plan reads the last 30."
                }
            },
            "required": [
                "product_id"
            ]
        },
        '/products/{id}',
        {'product_id': 'id', 'days': 'days'},
        {},
    ),
    'watchlog_update_tracking': (
        'Change how a tracked product is watched: target price (or remove it), email on price drops and restocks, check interval, or pause and resume checks (a paused product uses no credits). Send only what changes. Free.',
        {
            "type": "object",
            "properties": {
                "product_id": {
                    "type": "string",
                    "description": "product_id of a tracked product, from watchlog_track_product or watchlog_list_tracked."
                },
                "target_price": {
                    "type": "number",
                    "description": "Email the account owner when the price goes at or below this amount."
                },
                "alert_on_drop": {
                    "type": "boolean",
                    "description": "Email when the price drops or the watch is back on the market."
                },
                "interval_minutes": {
                    "type": "integer",
                    "enum": [
                        5,
                        30,
                        60,
                        360,
                        720,
                        1440
                    ],
                    "description": "Minutes between two price checks: 1440 (daily, default), 720, 360, 60, 30 or 5. Faster than daily needs a credit pack or a paid plan: 60 with a pack or Starter, 30 with Pro, 5 with Business."
                },
                "paused": {
                    "type": "boolean",
                    "description": "true stops the checks for now; false resumes them."
                },
                "remove_target_price": {
                    "type": "boolean",
                    "description": "true removes the target price."
                }
            },
            "required": [
                "product_id"
            ]
        },
        'PATCH /products/{id}',
        {'product_id': 'id', 'target_price': 'target_price', 'alert_on_drop': 'alert_on_drop', 'interval_minutes': 'interval_minutes', 'paused': 'paused', 'remove_target_price': 'remove_target_price'},
        {},
    ),
    'watchlog_check_now': (
        "Check a tracked product's price right away instead of waiting for its schedule. Costs 1 credit, at most once every 5 minutes (earlier calls return the product unchanged). A paused product must be resumed first. Set wait to get the new price in the answer.",
        {
            "type": "object",
            "properties": {
                "product_id": {
                    "type": "string",
                    "description": "product_id of a tracked product, from watchlog_track_product or watchlog_list_tracked."
                },
                "wait": {
                    "type": "boolean",
                    "description": "Answer once the check is done (up to 45 seconds)."
                }
            },
            "required": [
                "product_id"
            ]
        },
        'POST /products/{id}/check',
        {'product_id': 'id', 'wait': 'query:wait'},
        {},
    ),
    'watchlog_stop_tracking': (
        'Remove a product from the watchlist, with its price history. Free. Ask the user before calling it.',
        {
            "type": "object",
            "properties": {
                "product_id": {
                    "type": "string",
                    "description": "product_id of a tracked product, from watchlog_track_product or watchlog_list_tracked."
                }
            },
            "required": [
                "product_id"
            ]
        },
        'DELETE /products/{id}',
        {'product_id': 'id'},
        {},
    ),
    'watchlog_account': (
        'Your Watchlog account: plan, credits left (monthly allowance and packs), how many products you track and the credits they use each month, the credits each alert email costs, the days of history you can read and, on the free plan (200 API requests a month), the requests left this month. Free and not counted as a request.',
        {
            "type": "object",
            "properties": {},
            "required": []
        },
        '/account',
        {},
        {},
    ),
}
