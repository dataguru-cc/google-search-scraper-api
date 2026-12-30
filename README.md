# Google Search Scraper API

Scrape Google Search with a JSON API. This repo has working Python examples for DataGuru's Google Search scraper APIs: Google Images, Google News, Google Search and Google Shopping.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0021 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Google Search APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Google Images](#google-images) | Search Google Images by keyword or image URL and extract image results, thumbnails, sources, and dimensions. | $0.0021 | [https://dataguru.cc/apis/google-images/](https://dataguru.cc/apis/google-images/) |
| [Google News](#google-news) | Search Google News articles with headlines, publishers, links, timestamps, and images. | $0.0021 | [https://dataguru.cc/apis/google-news/](https://dataguru.cc/apis/google-news/) |
| [Google Search](#google-search) | Run a Google web search and get the organic results with titles, links and snippets. | $0.0024 | [https://dataguru.cc/apis/google-search/](https://dataguru.cc/apis/google-search/) |
| [Google Shopping](#google-shopping) | Search Google Shopping for products, prices, merchants, ratings, reviews, and stock availability. | $0.0021 | [https://dataguru.cc/apis/google-shopping/](https://dataguru.cc/apis/google-shopping/) |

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
- Price: $0.0021 per successful request ($2.10 per 1,000)
- Rate limit: 100 requests/minute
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
  "total_time_taken": 4.18,
  "ads": [],
  "images_results": [
    {
      "title": "Golden Retriever: Pros, Cons & Diet Guide | Ollie",
      "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSe1mLcW_M8xRI0J5UcnG6soPw9kd8XQOgz7Y4sOLFZoA&s=10",
      "source": "blog.ollie.com",
      "original": "https://blog.ollie.com/wp-content/uploads/250506_Livingroom_SHOT-10_0173_FR-scaled.jpg",
      "link": "https://blog.ollie.com/breed-deets-golden-retriever/",
      "original_height": 1707,
      "original_width": 2560,
      "original_size": "522KB",
      "know_more_link": "https://www.google.com/search/about-this-image?img=H4sIAAAAAAAA_wEYAOf_ChYIoPekj-aVpYupARD5lKqYhdv1_OQBi7fKShgAAAA%3D&q=https://blog.ollie.com/breed-deets-golden-retriever/&ctx=iv&hl=en-US",
      "rank": 1
    },
    {
      "title": "Golden Retriever - Wikipedia",
      "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSf_h7fhJjUw5NqBTiW32gyszhvIIOiJhqudMMLEgn6eQ&s=10",
      "source": "en.wikipedia.org",
      "original": "https://upload.wikimedia.org/wikipedia/commons/b/bd/Golden_Retriever_Dukedestiny01_drvd.jpg?utm_source=en.wikipedia.org&utm_campaign=index&utm_content=original",
      "link": "https://en.wikipedia.org/wiki/Golden_Retriever",
      "original_height": 515,
      "original_width": 652,
      "original_size": "162KB",
      "know_more_link": "https://www.google.com/search/about-this-image?img=H4sIAAAAAAAA_-MS4Zi4fe601ataPnkLzO9omP1216FnJQBzqlhUFgAAAA%3D%3D&q=https://en.wikipedia.org/wiki/Golden_Retriever&ctx=iv&hl=en-US",
      "rank": 2
    },
    {
      "title": "Golden Retriever Dog Breed & Adoption Info | Petfinder",
      "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTGLD7IBfZXcCciGqsdsHOzf_k4lkcbS9dAjUmtcOPgYg&s=10",
      "source": "www.petfinder.com",
      "original": "https://consumer-cms.petfinder.com/sites/default/files/images/content/Golden%20Retriever%201.jpg",
      "link": "https://www.petfinder.com/dogs-and-puppies/breeds/golden-retriever/",
      "original_height": 5394,
      "original_width": 6447,
      "original_size": "2.2MB",
      "know_more_link": "https://www.google.com/search/about-this-image?img=H4sIAAAAAAAA_-MS5ehsWfez987ODW8YBc7POLzi__vGmSEAZB0RTBcAAAA%3D&q=https://www.petfinder.com/dogs-and-puppies/breeds/golden-retriever/&ctx=iv&hl=en-US",
      "rank": 3
    }
  ],
  "pagination": {
    "current": "1",
    "next": "https://www.google.com/search?q=golden+retriever&sca_esv=735863b49be0b17d&udm=2&hl=en&gl=us&sxsrf=AKL5yDhV9C5i52MQ3SoGmQYZr57QLYcRUg:1797340009865&ei=aTsha-ulNKHVkdUP0O656Qs&start=10&sa=N",
    "page_no": {
      "2": "https://www.google.com/search?q=golden+retriever&sca_esv=735863b49be0b17d&udm=2&hl=en&gl=us&sxsrf=AKL5yDhV9C5i52MQ3SoGmQYZr57QLYcRUg:1797340009865&ei=aTsha-ulNKHVkdUP0O656Qs&start=10&sa=N"
    }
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
- Price: $0.0021 per successful request ($2.10 per 1,000)
- Rate limit: 100 requests/minute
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
    "query_displayed": "artificial intelligence",
    "url": "https://news.google.com/search?q=artificial+intelligence&hl=en-US&gl=US&ceid=US:en"
  },
  "menu_links": [
    {
      "title": "U.S.",
      "topic_token": "CAAqIggKIhxDQkFTRHdvSkwyMHZNRGxqTjNjd0VnSmxiaWdBUAE",
      "link": "https://news.google.com/topics/CAAqIggKIhxDQkFTRHdvSkwyMHZNRGxqTjNjd0VnSmxiaWdBUAE?hl=en-US&gl=US&ceid=US:en"
    },
    {
      "title": "World",
      "topic_token": "CAAqJggKIiBDQkFTRWdvSUwyMHZNRGx1YlY4U0FtVnVHZ0pWVXlnQVAB",
      "link": "https://news.google.com/topics/CAAqJggKIiBDQkFTRWdvSUwyMHZNRGx1YlY4U0FtVnVHZ0pWVXlnQVAB?hl=en-US&gl=US&ceid=US:en"
    },
    {
      "title": "Local",
      "topic_token": "CAAqHAgKIhZDQklTQ2pvSWJHOWpZV3hmZGpJb0FBUAE",
      "link": "https://news.google.com/topics/CAAqHAgKIhZDQklTQ2pvSWJHOWpZV3hmZGpJb0FBUAE?hl=en-US&gl=US&ceid=US:en"
    }
  ],
  "news_results": [
    {
      "title": "Stubb warned the G20 of a possible artificial intelligence disaster within six months",
      "snippet": "Stubb warned the G20 of a possible artificial intelligence disaster within six months Українські Національні Новини (УНН)",
      "author": "",
      "source": "Українські Національні Новини (УНН)",
      "lastUpdated": "Dec 14, 2026",
      "url": "https://unn.ua/en/news/stubb-warned-the-g20-about-a-possible-ai-catastrophe-within-six-months",
      "link": "https://unn.ua/en/news/stubb-warned-the-g20-about-a-possible-ai-catastrophe-within-six-months",
      "redirect_link": "https://news.google.com/rss/articles/CBMimAFBVV95cUxOY0hCcWhsb0N4OFA2a2JxRktnYVczek5wLVpSRFJ3NEkwaTd2dzlSRVVuMkdxdkg4SlZKVGNSbm1Wb2RGY3IzSkNmVUdkSVFOOWc2UW9pNG9ZUTJWMGpsQ2RfSEtfc1hhRDRDY1pVZjVmc1g5b3M4Mmk1QmQ2WXpBdXdyX0RyNkl2VWJHYWVRSHVfcDQ4c2hGX9IBlwFBVV95cUxOV1M1eXhGNzVvOF9nczV1OE1JejlacnF1ejBKbjM5WTVRZUNab0hqTGZGZGhXdlNRYnFJd3VENFZWWkREREpsRDZuN21Pb2tGYzNhREptdUoyQWlVY0liWXYxeVNIWld4XzJ2VkE5Y3NZUk9Vd0lod3NuVDlhQ3dsaF85T0FWX2lOaGliWFBHT2lFTzJwU1VZ?oc=5",
      "imgSrc": "",
      "thumbnail": "",
      "favicon": "https://www.google.com/s2/favicons?domain=unn.ua",
      "icon": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://unn.ua&client=NEWS_360&size=96&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
      "authors": [],
      "date": "2026-12-14T18:21:33.000Z",
      "rank": 1
    },
    {
      "title": "Even AI agents get distracted by video games, study finds",
      "snippet": "Even AI agents get distracted by video games, study finds The Guardian",
      "author": "",
      "source": "The Guardian",
      "lastUpdated": "Dec 15, 2026",
      "url": "https://www.theguardian.com/technology/2026/dec/15/ai-cyber-attacks-distracted-video-games-study-tetris-frogger-pong",
      "link": "https://www.theguardian.com/technology/2026/dec/15/ai-cyber-attacks-distracted-video-games-study-tetris-frogger-pong",
      "redirect_link": "https://news.google.com/rss/articles/CBMitwFBVV95cUxQWGN6MGJmTk5WS0gxUFVzbF9nX0NSbExYQzJKMGtYbERTUWwycGEzYWpYQzRjaHAwN1gtYXJ3SkgtZ2kzcGhVdWpkZV9wV1g4eTZJSGlDdGlfamJfNFFKR0VjVDNqY2U5Z0pNd0RiT21zaFhXajVlRmE2a1VXcnRfTC1NWXJGUmdBRXowb2EyR0o4OVJEZEEwQzc0RGtwY2U3Y0I1dmxvQ0p3dFpsM1dNNjR0cFlIM3M?oc=5",
      "imgSrc": "",
      "thumbnail": "",
      "favicon": "https://www.google.com/s2/favicons?domain=theguardian.com",
      "icon": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://theguardian.com&client=NEWS_360&size=96&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
      "authors": [],
      "date": "2026-12-15T10:00:00.000Z",
      "rank": 2
    },
    {
      "title": "Dangerous AI incident could be weeks away, warns PM",
      "snippet": "Dangerous AI incident could be weeks away, warns PM BBC",
      "author": "",
      "source": "BBC",
      "lastUpdated": "Dec 15, 2026",
      "url": "https://www.bbc.com/news/articles/cm0ev0nq0e40o",
      "link": "https://www.bbc.com/news/articles/cm0ev0nq0e40o",
      "redirect_link": "https://news.google.com/rss/articles/CBMiW0FVX3lxTE4zLTJyNWJvNldCNi0ydy1yQkV1S2VweXBSZVFuQ2thN3hMVndNNjh1SDdCekhIcEpGS3FZOUhVMEtfRllmWFhhcmpoYV9oSEVwd3E2d2pYVFpGX0U?oc=5",
      "imgSrc": "",
      "thumbnail": "",
      "favicon": "https://www.google.com/s2/favicons?domain=bbc.com",
      "icon": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://bbc.com&client=NEWS_360&size=96&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
      "authors": [],
      "date": "2026-12-15T10:49:58.000Z",
      "rank": 3
    }
  ],
  "articles": [
    {
      "article_data": {
        "headline": "Stubb warned the G20 of a possible artificial intelligence disaster within six months",
        "publisher_name": "Українські Національні Новини (УНН)",
        "publisher_favicon_logo": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://unn.ua&client=NEWS_360&size=96&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
        "publication_datetime": "2026-12-14T18:21:33Z",
        "original_story_url": "https://unn.ua/en/news/stubb-warned-the-g20-about-a-possible-ai-catastrophe-within-six-months",
        "thumbnail_image": null,
        "snippet": "Stubb warned the G20 of a possible artificial intelligence disaster within six months Українські Національні Новини (УНН)",
        "author": "",
        "topic_tags": [
          "artificial intelligence"
        ],
        "related_coverage_clusters": [],
        "title": "Stubb warned the G20 of a possible artificial intelligence disaster within six months",
        "source": "Українські Національні Новини (УНН)",
        "lastUpdated": "Dec 14, 2026",
        "url": "https://unn.ua/en/news/stubb-warned-the-g20-about-a-possible-ai-catastrophe-within-six-months",
        "link": "https://unn.ua/en/news/stubb-warned-the-g20-about-a-possible-ai-catastrophe-within-six-months",
        "redirect_link": "https://news.google.com/rss/articles/CBMimAFBVV95cUxOY0hCcWhsb0N4OFA2a2JxRktnYVczek5wLVpSRFJ3NEkwaTd2dzlSRVVuMkdxdkg4SlZKVGNSbm1Wb2RGY3IzSkNmVUdkSVFOOWc2UW9pNG9ZUTJWMGpsQ2RfSEtfc1hhRDRDY1pVZjVmc1g5b3M4Mmk1QmQ2WXpBdXdyX0RyNkl2VWJHYWVRSHVfcDQ4c2hGX9IBlwFBVV95cUxOV1M1eXhGNzVvOF9nczV1OE1JejlacnF1ejBKbjM5WTVRZUNab0hqTGZGZGhXdlNRYnFJd3VENFZWWkREREpsRDZuN21Pb2tGYzNhREptdUoyQWlVY0liWXYxeVNIWld4XzJ2VkE5Y3NZUk9Vd0lod3NuVDlhQ3dsaF85T0FWX2lOaGliWFBHT2lFTzJwU1VZ?oc=5",
        "imgSrc": "",
        "thumbnail": "",
        "favicon": "https://www.google.com/s2/favicons?domain=unn.ua",
        "icon": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://unn.ua&client=NEWS_360&size=96&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
        "authors": [],
        "date": "2026-12-14T18:21:33.000Z",
        "rank": 1
      }
    },
    {
      "article_data": {
        "headline": "Even AI agents get distracted by video games, study finds",
        "publisher_name": "The Guardian",
        "publisher_favicon_logo": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://theguardian.com&client=NEWS_360&size=96&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
        "publication_datetime": "2026-12-15T10:00:00Z",
        "original_story_url": "https://www.theguardian.com/technology/2026/dec/15/ai-cyber-attacks-distracted-video-games-study-tetris-frogger-pong",
        "thumbnail_image": null,
        "snippet": "Even AI agents get distracted by video games, study finds The Guardian",
        "author": "",
        "topic_tags": [
          "artificial intelligence"
        ],
        "related_coverage_clusters": [],
        "title": "Even AI agents get distracted by video games, study finds",
        "source": "The Guardian",
        "lastUpdated": "Dec 15, 2026",
        "url": "https://www.theguardian.com/technology/2026/dec/15/ai-cyber-attacks-distracted-video-games-study-tetris-frogger-pong",
        "link": "https://www.theguardian.com/technology/2026/dec/15/ai-cyber-attacks-distracted-video-games-study-tetris-frogger-pong",
        "redirect_link": "https://news.google.com/rss/articles/CBMitwFBVV95cUxQWGN6MGJmTk5WS0gxUFVzbF9nX0NSbExYQzJKMGtYbERTUWwycGEzYWpYQzRjaHAwN1gtYXJ3SkgtZ2kzcGhVdWpkZV9wV1g4eTZJSGlDdGlfamJfNFFKR0VjVDNqY2U5Z0pNd0RiT21zaFhXajVlRmE2a1VXcnRfTC1NWXJGUmdBRXowb2EyR0o4OVJEZEEwQzc0RGtwY2U3Y0I1dmxvQ0p3dFpsM1dNNjR0cFlIM3M?oc=5",
        "imgSrc": "",
        "thumbnail": "",
        "favicon": "https://www.google.com/s2/favicons?domain=theguardian.com",
        "icon": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://theguardian.com&client=NEWS_360&size=96&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
        "authors": [],
        "date": "2026-12-15T10:00:00.000Z",
        "rank": 2
      }
    },
    {
      "article_data": {
        "headline": "Dangerous AI incident could be weeks away, warns PM",
        "publisher_name": "BBC",
        "publisher_favicon_logo": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://bbc.com&client=NEWS_360&size=96&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
        "publication_datetime": "2026-12-15T10:49:58Z",
        "original_story_url": "https://www.bbc.com/news/articles/cm0ev0nq0e40o",
        "thumbnail_image": null,
        "snippet": "Dangerous AI incident could be weeks away, warns PM BBC",
        "author": "",
        "topic_tags": [
          "artificial intelligence"
        ],
        "related_coverage_clusters": [],
        "title": "Dangerous AI incident could be weeks away, warns PM",
        "source": "BBC",
        "lastUpdated": "Dec 15, 2026",
        "url": "https://www.bbc.com/news/articles/cm0ev0nq0e40o",
        "link": "https://www.bbc.com/news/articles/cm0ev0nq0e40o",
        "redirect_link": "https://news.google.com/rss/articles/CBMiW0FVX3lxTE4zLTJyNWJvNldCNi0ydy1yQkV1S2VweXBSZVFuQ2thN3hMVndNNjh1SDdCekhIcEpGS3FZOUhVMEtfRllmWFhhcmpoYV9oSEVwd3E2d2pYVFpGX0U?oc=5",
        "imgSrc": "",
        "thumbnail": "",
        "favicon": "https://www.google.com/s2/favicons?domain=bbc.com",
        "icon": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://bbc.com&client=NEWS_360&size=96&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
        "authors": [],
        "date": "2026-12-15T10:49:58.000Z",
        "rank": 3
      }
    }
  ],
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
- Price: $0.0024 per request ($2.40 per 1,000)
- Rate limit: 100 requests/minute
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
    "time_taken": 0.25,
    "total_results": 0,
    "query_displayed": "eiffel tower",
    "organic_results_state": "Results for exact spelling",
    "original_query_yields_zero_results": false,
    "url": "https://www.google.com/search?q=eiffel+tower&oq=eiffel+tower&gl=us&hl=en"
  },
  "total_time_taken": 19.53,
  "inline_videos": [
    {
      "title": "The Tower Paris Tried to Destroy | How Was It Built? YouTube · Diversity FL 1 week ago",
      "source": "YouTube",
      "date": "1 week ago",
      "thumbnail": "data:image/gif;base64,R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==",
      "platform": "YouTube",
      "duration": "10:51",
      "position": 1
    },
    {
      "title": "Eiffel Tower — Full History | Paris, France YouTube · Param Kaur 1 month ago",
      "source": "YouTube",
      "date": "1 month ago",
      "thumbnail": "data:image/gif;base64,R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==",
      "platform": "YouTube",
      "duration": "3:49",
      "position": 2
    },
    {
      "title": "The Eiffel Tower: The Entire History in 10 Minutes YouTube · History in Minutes 1 week ago",
      "source": "YouTube",
      "date": "1 week ago",
      "thumbnail": "data:image/gif;base64,R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==",
      "platform": "YouTube",
      "duration": "8:09",
      "position": 3
    }
  ],
  "organic_results": [
    {
      "title": "The Eiffel Tower: A Globally Recognized Parisian Icon",
      "link": "https://www.google.com/goto?url=CAESkQEBxCJF11Kg3wW8wHNWnPXammNNeot1GlJeUXAYlXP7V1du58PHPqMBr9fX_eatyHzg8dZEwaTXhzKWbc2Rizwr40XdpXYN-R41VL2dqkmgxn0f1APsqNmBX1SGAILaNU69IFrTImITOgd7CDOmbFxfo4P_tD4Fu8rajsuiLkSFKhFGHFTBrPTR7U84TZw8_h_p&gsessionid=aSuCZlMhQSMswTsfNSap3Er9i0-rFSdrDfeYvtRucWtuYdZnqOWRTw",
      "domain": "jetsetteralerts.com",
      "displayed_link": "https://www.jetsetteralerts.com",
      "favicon": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://jetsetteralerts.com&client=AIM&size=128&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
      "source": "Jetsetter Alerts",
      "snippet": "Built for the 1889 World's Fair , this marvel of engineering offers stunning views, unique dining experiences, and seasonal displays that captivate tourists",
      "highlighted_keywords": [
        "Built for the 1889 World's Fair"
      ],
      "inline_snippet": null,
      "rank": 1,
      "page_rank": 1,
      "redirect_link": "https://www.google.com/goto?url=CAESkQEBxCJF11Kg3wW8wHNWnPXammNNeot1GlJeUXAYlXP7V1du58PHPqMBr9fX_eatyHzg8dZEwaTXhzKWbc2Rizwr40XdpXYN-R41VL2dqkmgxn0f1APsqNmBX1SGAILaNU69IFrTImITOgd7CDOmbFxfo4P_tD4Fu8rajsuiLkSFKhFGHFTBrPTR7U84TZw8_h_p&gsessionid=aSuCZlMhQSMswTsfNSap3Er9i0-rFSdrDfeYvtRucWtuYdZnqOWRTw"
    },
    {
      "title": "Eiffel Tower: The Ultimate Visitor's Guide",
      "link": "https://www.google.com/goto?url=CAESbAHEIkXXjli8G22iOgvILJrxkHqHr5pH39OAnqSZmE68_-z6dPjGriUZxKS1FZ1FWWrYqTNYY-kIi1UmOSwhfq_pl3C6vX7ecXcFWYJn72r0O8AX66k7_07tnDowp4ekOeZnidGftG5qAXDoGA&gsessionid=aSuCZlMhQSMswTsfNSap3Er9i0-rFSdrDfeYvtRucWtuYdZnqOWRTw",
      "domain": "headout.com",
      "displayed_link": "https://www.headout.com",
      "favicon": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://headout.com&client=AIM&size=128&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
      "source": "Headout",
      "snippet": "Mar 5, 2020 — You can scale the Tower in almost 20-30 minutes , The stairs are open from 9:30 AM to 6:30 PM. Tower is open until 12:45 am. climb 328 steps to",
      "highlighted_keywords": [
        "You can scale the Tower in almost 20-30 minutes"
      ],
      "inline_snippet": null,
      "rank": 3,
      "page_rank": 3,
      "redirect_link": "https://www.google.com/goto?url=CAESbAHEIkXXjli8G22iOgvILJrxkHqHr5pH39OAnqSZmE68_-z6dPjGriUZxKS1FZ1FWWrYqTNYY-kIi1UmOSwhfq_pl3C6vX7ecXcFWYJn72r0O8AX66k7_07tnDowp4ekOeZnidGftG5qAXDoGA&gsessionid=aSuCZlMhQSMswTsfNSap3Er9i0-rFSdrDfeYvtRucWtuYdZnqOWRTw"
    },
    {
      "title": "Eiffel Tower Paris: Tickets, Opening Hours & Tips",
      "link": "https://www.google.com/goto?url=CAESegHEIkXXTRwEiq6P0tyhDelBrqDa59ysB4xoQ3oiWxlwPVILN7Hslo8VUYxpEmOgjvlsVekc_8kEjGFnKCDofWLEXeLyFs-EiLHISmuZvq856JqeyEtBdcaL_ufHbirXnHU3YfEHmKoRr-AiIdthzj5PHzUaWgFwmqob&gsessionid=aSuCZlMhQSMswTsfNSap3Er9i0-rFSdrDfeYvtRucWtuYdZnqOWRTw",
      "domain": "discoverparis.info",
      "displayed_link": "https://www.discoverparis.info",
      "favicon": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://discoverparis.info&client=AIM&size=128&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
      "source": "discoverparis.info",
      "snippet": "The Eiffel Tower is the tallest structure in Paris and the city's most visited paid attraction, drawing nearly seven million visitors a year. Read more",
      "highlighted_keywords": [
        "The Eiffel Tower is the tallest structure in Paris"
      ],
      "inline_snippet": "4.2",
      "rank": 7,
      "page_rank": 7,
      "redirect_link": "https://www.google.com/goto?url=CAESegHEIkXXTRwEiq6P0tyhDelBrqDa59ysB4xoQ3oiWxlwPVILN7Hslo8VUYxpEmOgjvlsVekc_8kEjGFnKCDofWLEXeLyFs-EiLHISmuZvq856JqeyEtBdcaL_ufHbirXnHU3YfEHmKoRr-AiIdthzj5PHzUaWgFwmqob&gsessionid=aSuCZlMhQSMswTsfNSap3Er9i0-rFSdrDfeYvtRucWtuYdZnqOWRTw"
    }
  ],
  "dmca_message": {
    "text": "",
    "links": []
  },
  "pagination": {
    "current": "1",
    "next": "https://www.google.com/search?q=eiffel+tower&sca_esv=735863b49be0b17d&hl=en&gl=us&sxsrf=AKL5yDi0r1pp83rYswsb9wHjd301vJlIuw:1797340831161&ei=nz4ha6n4CMLKkPIPt820uAg&start=10&sa=N&sstk=AYl2yk8oYFfKmF2tT43_vIYcxNsk2iXJbIF2ydO6XAA0nxi93B0DBgmJAp3B9W5HvxozH-c__rjd9utm25o8fR93GQfKOmJ0BQuxNw&ved=2ahUKEwjpw5-uwNWYAxVCJUQIHbcmDYcQ8NMDegQIZRAU",
    "page_no": {
      "2": "https://www.google.com/search?q=eiffel+tower&sca_esv=735863b49be0b17d&hl=en&gl=us&sxsrf=AKL5yDi0r1pp83rYswsb9wHjd301vJlIuw:1797340831161&ei=nz4ha6n4CMLKkPIPt820uAg&start=10&sa=N&sstk=AYl2yk8oYFfKmF2tT43_vIYcxNsk2iXJbIF2ydO6XAA0nxi93B0DBgmJAp3B9W5HvxozH-c__rjd9utm25o8fR93GQfKOmJ0BQuxNw&ved=2ahUKEwjpw5-uwNWYAxVCJUQIHbcmDYcQ8tMDegQIZRAE",
      "3": "https://www.google.com/search?q=eiffel+tower&sca_esv=735863b49be0b17d&hl=en&gl=us&sxsrf=AKL5yDi0r1pp83rYswsb9wHjd301vJlIuw:1797340831161&ei=nz4ha6n4CMLKkPIPt820uAg&start=20&sa=N&sstk=AYl2yk8oYFfKmF2tT43_vIYcxNsk2iXJbIF2ydO6XAA0nxi93B0DBgmJAp3B9W5HvxozH-c__rjd9utm25o8fR93GQfKOmJ0BQuxNw&ved=2ahUKEwjpw5-uwNWYAxVCJUQIHbcmDYcQ8tMDegQIZRAG",
      "4": "https://www.google.com/search?q=eiffel+tower&sca_esv=735863b49be0b17d&hl=en&gl=us&sxsrf=AKL5yDi0r1pp83rYswsb9wHjd301vJlIuw:1797340831161&ei=nz4ha6n4CMLKkPIPt820uAg&start=30&sa=N&sstk=AYl2yk8oYFfKmF2tT43_vIYcxNsk2iXJbIF2ydO6XAA0nxi93B0DBgmJAp3B9W5HvxozH-c__rjd9utm25o8fR93GQfKOmJ0BQuxNw&ved=2ahUKEwjpw5-uwNWYAxVCJUQIHbcmDYcQ8tMDegQIZRAI",
      "5": "https://www.google.com/search?q=eiffel+tower&sca_esv=735863b49be0b17d&hl=en&gl=us&sxsrf=AKL5yDi0r1pp83rYswsb9wHjd301vJlIuw:1797340831161&ei=nz4ha6n4CMLKkPIPt820uAg&start=40&sa=N&sstk=AYl2yk8oYFfKmF2tT43_vIYcxNsk2iXJbIF2ydO6XAA0nxi93B0DBgmJAp3B9W5HvxozH-c__rjd9utm25o8fR93GQfKOmJ0BQuxNw&ved=2ahUKEwjpw5-uwNWYAxVCJUQIHbcmDYcQ8tMDegQIZRAK",
      "6": "https://www.google.com/search?q=eiffel+tower&sca_esv=735863b49be0b17d&hl=en&gl=us&sxsrf=AKL5yDi0r1pp83rYswsb9wHjd301vJlIuw:1797340831161&ei=nz4ha6n4CMLKkPIPt820uAg&start=50&sa=N&sstk=AYl2yk8oYFfKmF2tT43_vIYcxNsk2iXJbIF2ydO6XAA0nxi93B0DBgmJAp3B9W5HvxozH-c__rjd9utm25o8fR93GQfKOmJ0BQuxNw&ved=2ahUKEwjpw5-uwNWYAxVCJUQIHbcmDYcQ8tMDegQIZRAM",
      "7": "https://www.google.com/search?q=eiffel+tower&sca_esv=735863b49be0b17d&hl=en&gl=us&sxsrf=AKL5yDi0r1pp83rYswsb9wHjd301vJlIuw:1797340831161&ei=nz4ha6n4CMLKkPIPt820uAg&start=60&sa=N&sstk=AYl2yk8oYFfKmF2tT43_vIYcxNsk2iXJbIF2ydO6XAA0nxi93B0DBgmJAp3B9W5HvxozH-c__rjd9utm25o8fR93GQfKOmJ0BQuxNw&ved=2ahUKEwjpw5-uwNWYAxVCJUQIHbcmDYcQ8tMDegQIZRAO",
      "8": "https://www.google.com/search?q=eiffel+tower&sca_esv=735863b49be0b17d&hl=en&gl=us&sxsrf=AKL5yDi0r1pp83rYswsb9wHjd301vJlIuw:1797340831161&ei=nz4ha6n4CMLKkPIPt820uAg&start=70&sa=N&sstk=AYl2yk8oYFfKmF2tT43_vIYcxNsk2iXJbIF2ydO6XAA0nxi93B0DBgmJAp3B9W5HvxozH-c__rjd9utm25o8fR93GQfKOmJ0BQuxNw&ved=2ahUKEwjpw5-uwNWYAxVCJUQIHbcmDYcQ8tMDegQIZRAQ",
      "9": "https://www.google.com/search?q=eiffel+tower&sca_esv=735863b49be0b17d&hl=en&gl=us&sxsrf=AKL5yDi0r1pp83rYswsb9wHjd301vJlIuw:1797340831161&ei=nz4ha6n4CMLKkPIPt820uAg&start=80&sa=N&sstk=AYl2yk8oYFfKmF2tT43_vIYcxNsk2iXJbIF2ydO6XAA0nxi93B0DBgmJAp3B9W5HvxozH-c__rjd9utm25o8fR93GQfKOmJ0BQuxNw&ved=2ahUKEwjpw5-uwNWYAxVCJUQIHbcmDYcQ8tMDegQIZRAS"
    }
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
- Price: $0.0021 per successful request ($2.10 per 1,000)
- Rate limit: 100 requests/minute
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
        "product_title": "Sony WH-1000XM5SA Wireless Noise-Cancelling Headphones",
        "product_id": null,
        "thumbnail_images": [
          "https://encrypted-tbn1.gstatic.com/shopping?q=tbn:ANd9GcQkO9AZPWL1MOE0Q6owCXai09uBoOAA4UXexE71JWPrndCqqvvfrOcaJxcSV16W4WiF_8nbINKfRKcuAxTxqTVyQbEc2HcwGu_2KEf0yrGqydC1idAwub5M9A"
        ],
        "direct_merchant_links": [],
        "base_price": "$241.08",
        "shipping_cost": 0.0,
        "total_calculated_price": "$241.08",
        "currency": "USD",
        "seller_store_name": "eBay - super000170",
        "merchant_rating": null,
        "product_rating": 4.4,
        "stock_status": null,
        "discount_badges": [
          "5% OFF"
        ]
      }
    },
    {
      "product_feed": {
        "product_title": "Sony headphones wh1000xm5",
        "product_id": null,
        "thumbnail_images": [
          "https://encrypted-tbn3.gstatic.com/shopping?q=tbn:ANd9GcQtYZmsYO4Wpaw_pSjecDxGFuRg6i3RgLFZN5lGMqdISMVX7cUugb4f8Lv7nNiSw_J743cMicyW3HWToVgfRktiXi49BpKIw2EXE6e_0OBCagViqSRt4aGi"
        ],
        "direct_merchant_links": [],
        "base_price": "$200.00",
        "shipping_cost": 0.0,
        "total_calculated_price": "$200.00",
        "currency": "USD",
        "seller_store_name": "Poshmark",
        "merchant_rating": null,
        "product_rating": 4.6,
        "stock_status": null,
        "discount_badges": [
          "36% OFF"
        ]
      }
    },
    {
      "product_feed": {
        "product_title": "Sony WH-1000XM5 Wireless Noise-Canceling Over-the-Ear Headphones - Silver - Electronics | Size: s",
        "product_id": null,
        "thumbnail_images": [
          "https://encrypted-tbn2.gstatic.com/shopping?q=tbn:ANd9GcSMsAJ_W2hsmoWNT2SnUijxzTqYURfv3bE_FP7r6pIUTavxLdPIYFVFCPz-ifHbd9U4KDbS9ZijtmiDlpluPRnKT4eMyeZ6"
        ],
        "direct_merchant_links": [],
        "base_price": "$119.00",
        "shipping_cost": 0.0,
        "total_calculated_price": "$119.00",
        "currency": "USD",
        "seller_store_name": "Mercari",
        "merchant_rating": null,
        "product_rating": 4.6,
        "stock_status": null,
        "discount_badges": [
          "7% OFF"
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
