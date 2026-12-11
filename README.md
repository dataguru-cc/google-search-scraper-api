# Google Search Scraper API

Scrape Google Search with a JSON API. This repo has working Python examples for DataGuru's Google Search scraper APIs: Google Images, Google News, Google Search and Google Shopping.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0022 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Google Search APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Google Images](#google-images) | Search Google Images by keyword or image URL and extract image results, thumbnails, sources, and dimensions. | $0.005 | [https://dataguru.cc/apis/google-images/](https://dataguru.cc/apis/google-images/) |
| [Google News](#google-news) | Search Google News articles with headlines, publishers, links, timestamps, and images. | $0.005 | [https://dataguru.cc/apis/google-news/](https://dataguru.cc/apis/google-news/) |
| [Google Search](#google-search) | Run a Google web search and get the organic results with titles, links and snippets. | $0.0022 | [https://dataguru.cc/apis/google-search/](https://dataguru.cc/apis/google-search/) |
| [Google Shopping](#google-shopping) | Search Google Shopping for products, prices, merchants, ratings, reviews, and stock availability. | $0.005 | [https://dataguru.cc/apis/google-shopping/](https://dataguru.cc/apis/google-shopping/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/google-search-scraper-api.git
cd google-search-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py google-images
```

## Examples

Every example covers all 4 Google Search APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O google-search.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Google Images

Search Google Images by keyword or image URL and extract image results, thumbnails, sources, and dimensions.

- Endpoint: `POST https://api.dataguru.cc/api/v1/google/images`
- Price: $0.005 per successful request ($5.00 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/google-images/
- Documentation: https://dataguru.cc/documentation/google-images/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `country` | string | no | Country code to localise results, e.g. us, gb, de. Default: `us`. |
| `image_url` | string | no | Direct image URL for Google Lens visual search. |
| `language` | string | no | Interface language code, e.g. en, de, fr. Default: `en`. |
| `num_results` | integer | no | Maximum number of image results to return (1-100). Default: `20`. |
| `page` | integer | no | Page number of results. Default: `1`. |
| `query` | string | no | Search query for Google Images, e.g. "apple iphone 15". |
| `url` | string | no | Full Google Images search URL. |

**Response fields:** `total_time_taken`, `ads`, `images_results`, `pagination`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/google/images" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.google.com/search?q=golden+retriever&udm=2"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "total_time_taken": 0.0,
  "ads": [
    {
      "title": "string",
      "link": "https://example.com/..."
    }
  ],
  "images_results": [
    {
      "title": "string",
      "image": "string",
      "source": "string",
      "original": "string",
      "link": "https://example.com/...",
      "original_height": 0,
      "original_width": 0,
      "original_size": "string",
      "know_more_link": "https://example.com/...",
      "rank": 0
    }
  ],
  "pagination": {
    "current": "string",
    "next": "string",
    "page_no": {}
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Images",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Google News

Search Google News articles with headlines, publishers, links, timestamps, and images.

- Endpoint: `POST https://api.dataguru.cc/api/v1/google/news`
- Price: $0.005 per successful request ($5.00 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/google-news/
- Documentation: https://dataguru.cc/documentation/google-news/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `ceid` | string | no | Google News edition identifier (e.g. US:en, GB:en). Default: `US:en`. |
| `country` | string | no | Country code to localise results, e.g. US, GB, DE. Default: `US`. |
| `language` | string | no | Interface language code, e.g. en-US, en, fr. Default: `en-US`. |
| `num_results` | integer | no | Number of news results to return (1-100). Default: `10`. |
| `query` | string | yes | Search query for news articles, e.g. "artificial intelligence". |
| `topic` | string | no | Google News topic ID (e.g. "TECHNOLOGY", "BUSINESS"). |
| `url` | string | no | Full Google News URL to scrape directly. |

**Response fields:** `search_information`, `menu_links`, `news_results`, `articles`, `pagination`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/google/news" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "artificial intelligence"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "search_information": {
    "query_displayed": "string",
    "url": "https://example.com/..."
  },
  "menu_links": [
    {
      "title": "string",
      "topic_token": "string",
      "link": "https://example.com/..."
    }
  ],
  "news_results": [
    {
      "title": "string",
      "snippet": "string",
      "author": "string",
      "source": "string",
      "lastUpdated": "string",
      "url": "https://example.com/...",
      "link": "https://example.com/...",
      "redirect_link": "https://example.com/...",
      "imgSrc": "string",
      "thumbnail": "string",
      "favicon": "string",
      "icon": "string",
      "authors": [
        "string"
      ],
      "date": "2026-01-01T12:00:00Z",
      "rank": 0
    }
  ],
  "articles": [
    {
      "article_data": {
        "headline": "string",
        "publisher_name": "string",
        "publisher_favicon_logo": "string",
        "publication_datetime": "string",
        "original_story_url": "https://example.com/...",
        "thumbnail_image": "string",
        "author": "string",
        "topic_tags": [
          "string"
        ],
        "related_coverage_clusters": [
          "string"
        ],
        "title": "string",
        "snippet": "string",
        "source": "string",
        "lastUpdated": "string",
        "url": "https://example.com/...",
        "link": "https://example.com/...",
        "redirect_link": "https://example.com/...",
        "imgSrc": "string",
        "thumbnail": "string",
        "favicon": "string",
        "icon": "string",
        "authors": [
          "string"
        ],
        "date": "2026-01-01T12:00:00Z",
        "rank": 0
      }
    }
  ],
  "pagination": {
    "current": "string",
    "next": "string"
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google News",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Google Search

Run a Google web search and get the organic results with titles, links and snippets.

- Endpoint: `POST https://api.dataguru.cc/api/v1/google/search`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/google-search/
- Documentation: https://dataguru.cc/documentation/google-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `country` | string | no | Country code to localise results, e.g. us, gb, de. Default: `us`. |
| `language` | string | no | Interface language code, e.g. en, de, fr. Default: `en`. |
| `num_results` | integer | no | Number of organic results to return (1-50). Default: `10`. |
| `query` | string | yes | Search query, e.g. "what is dns". |
| `resolve_links` | boolean | no | Google links each result through a google.com/goto redirect. Set true to get each result's real URL instead; each link resolved is billed as one extra request at this API's price. Default: `False`. |

**Response fields:** `search_information`, `total_time_taken`, `ai_overview`, `inline_images`, `inline_videos`, `organic_results`, `related_searches`, `dmca_message`, `pagination`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/google/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "what is dns"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "search_information": {
    "time_taken": 0.0,
    "total_results": 0,
    "query_displayed": "string",
    "organic_results_state": "string",
    "original_query_yields_zero_results": false,
    "url": "https://example.com/..."
  },
  "total_time_taken": 0.0,
  "ai_overview": {
    "text_blocks": [
      {
        "type": "heading",
        "snippet": "string",
        "snippet_highlighted_words": [
          "string"
        ],
        "list": [
          {
            "snippet": "string"
          }
        ]
      }
    ],
    "references": [
      {
        "title": "string",
        "link": "https://example.com/...",
        "source": "string"
      }
    ]
  },
  "inline_images": [
    {
      "source": "string",
      "thumbnail": "string",
      "title": "string",
      "link": "https://example.com/..."
    }
  ],
  "inline_videos": [
    {
      "title": "string",
      "source": "string",
      "date": "2026-01-01T12:00:00Z",
      "thumbnail": "string",
      "platform": "string",
      "duration": "string",
      "position": 0
    }
  ],
  "organic_results": [
    {
      "title": "string",
      "link": "https://example.com/...",
      "domain": "string",
      "displayed_link": "https://example.com/...",
      "favicon": "string",
      "source": "string",
      "snippet": "string",
      "highlighted_keywords": [
        "string"
      ],
      "inline_snippet": "string",
      "rank": 0,
      "page_rank": 0,
      "redirect_link": "https://example.com/..."
    }
  ],
  "related_searches": [
    {
      "query": "string",
      "link": "https://example.com/..."
    }
  ],
  "dmca_message": {
    "text": "string",
    "links": [
      "string"
    ]
  },
  "pagination": {
    "current": "string",
    "next": "string",
    "page_no": {}
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Google Shopping

Search Google Shopping for products, prices, merchants, ratings, reviews, and stock availability.

- Endpoint: `POST https://api.dataguru.cc/api/v1/google/shopping`
- Price: $0.005 per successful request ($5.00 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/google-shopping/
- Documentation: https://dataguru.cc/documentation/google-shopping/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `country` | string | no | Country code to localise results, e.g. us, gb, de. Default: `us`. |
| `language` | string | no | Interface language code, e.g. en, de, fr. Default: `en`. |
| `num_results` | integer | no | Maximum number of products to return (1-100). Default: `20`. |
| `query` | string | yes | Search keyword for products or full Google Shopping search URL, e.g. "Sony WH-1000XM5". |
| `url` | string | no | Full Google Shopping search URL. |

**Response fields:** `product_title`, `product_id`, `thumbnail_images`, `direct_merchant_links`, `base_price`, `shipping_cost`, `total_calculated_price`, `currency`, `seller_store_name`, `merchant_rating`, `product_rating`, `stock_status`, `discount_badges`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/google/shopping" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Sony WH-1000XM5"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "data": [
    {
      "product_feed": {
        "product_title": "string",
        "product_id": "1234567890",
        "thumbnail_images": [
          "string"
        ],
        "direct_merchant_links": [
          "string"
        ],
        "base_price": "string",
        "shipping_cost": 0.0,
        "total_calculated_price": "string",
        "currency": "USD",
        "seller_store_name": "string",
        "merchant_rating": 0.0,
        "product_rating": 0.0,
        "stock_status": "In stock",
        "discount_badges": [
          "string"
        ]
      }
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Shopping",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
