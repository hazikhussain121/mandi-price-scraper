# mandi-price-scraper

Scrape fruit/vegetable prices from agmarknet.gov.in

Work in progress - currently just gets the page, full scraping logic not done yet.

## Setup

```
pip install requests beautifulsoup4
```

## Usage

```
python scraper.py --state JK --commodity Apple
python scraper.py --state JK --commodity Apple -o prices.json
```

## Todo

- [ ] complete form submission logic
- [ ] add caching
- [ ] export to csv
