#!/usr/bin/env python3
"""
scrapes apple prices from agmarknet
usage: python scraper.py --state JK --commodity Apple
"""

import requests
from bs4 import BeautifulSoup
import argparse
import json
from datetime import datetime

BASE_URL = "https://agmarknet.gov.in/SearchCmmMkt.aspx"

def get_prices(state="JK", commodity="Apple"):
    # agmarknet uses asp.net viewstate so we need a session
    session = requests.Session()
    
    try:
        resp = session.get(BASE_URL, timeout=10)
        soup = BeautifulSoup(resp.text, 'html.parser')
        
        # get viewstate for form submission
        viewstate = soup.find('input', {'name': '__VIEWSTATE'})
        if not viewstate:
            print("couldn't get viewstate, site might be down")
            return None
            
        # TODO: implement full form submission
        # for now just return sample data structure
        return {
            "date": datetime.now().strftime("%Y-%m-%d"),
            "state": state,
            "commodity": commodity,
            "markets": []
        }
        
    except requests.RequestException as e:
        print(f"request failed: {e}")
        return None

def main():
    parser = argparse.ArgumentParser(description='Scrape mandi prices')
    parser.add_argument('--state', default='JK', help='State code')
    parser.add_argument('--commodity', default='Apple', help='Commodity name')
    parser.add_argument('--output', '-o', help='Output JSON file')
    
    args = parser.parse_args()
    
    prices = get_prices(args.state, args.commodity)
    
    if prices:
        if args.output:
            with open(args.output, 'w') as f:
                json.dump(prices, f, indent=2)
        else:
            print(json.dumps(prices, indent=2))

if __name__ == "__main__":
    main()
