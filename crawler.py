# WEB SERCH INC. - Main Crawler
# Location: /WebSerchInc/crawler/crawler.py

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time
import json
import os
from datetime import datetime

class WebSerchCrawler:
    def __init__(self):
        self.visited = set()
        self.to_visit = []
        self.results = []
        self.data_dir = "../data/crawled_pages"
        
        # Create data directory if it doesn't exist
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
    
    def save_page(self, url, title, content):
        """Save crawled page to file"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{self.data_dir}/page_{timestamp}.json"
        
        page_data = {
            'url': url,
            'title': title,
            'content': content,
            'crawled_at': str(datetime.now())
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(page_data, f, indent=2)
        
        print(f"Saved: {filename}")
    
    def crawl(self, start_url, max_pages=10):
        """Main crawling function"""
        self.to_visit.append(start_url)
        
        while self.to_visit and len(self.visited) < max_pages:
            url = self.to_visit.pop(0)
            
            if url in self.visited:
                continue
                
            try:
                print(f"\n🌐 Crawling: {url}")
                
                # Add headers to identify your bot
                headers = {
                    'User-Agent': 'WebSerchBot/1.0 (Educational Project)'
                }
                
                response = requests.get(url, timeout=5, headers=headers)
                self.visited.add(url)
                
                if 'text/html' in response.headers.get('Content-Type', ''):
                    soup = BeautifulSoup(response.text, 'html.parser')
                    
                    # Get title
                    title = soup.title.string if soup.title else 'No title'
                    
                    # Get main content (simplified)
                    content = soup.get_text()[:1000]  # First 1000 chars
                    
                    # Store the page
                    self.results.append({
                        'url': url,
                        'title': title,
                        'content': content
                    })
                    
                    # Save to file
                    self.save_page(url, title, content)
                    
                    # Find new links
                    for link in soup.find_all('a'):
                        new_url = urljoin(url, link.get('href'))
                        # Only follow http/https links
                        if new_url and new_url.startswith('http'):
                            if new_url not in self.visited:
                                self.to_visit.append(new_url)
                    
                    print(f"   Found {len(soup.find_all('a'))} links")
                    print(f"   Queue size: {len(self.to_visit)}")
                    
                time.sleep(1)  # Be polite
                
            except Exception as e:
                print(f"❌ Error crawling {url}: {e}")
        
        print(f"\n✅ Crawling complete! Visited {len(self.visited)} pages")
        return self.results

# Run the crawler
if __name__ == "__main__":
    crawler = WebSerchCrawler()
    
    # Start with a few test sites
    start_urls = [
        'https://example.com',
        'https://httpbin.org/html',
        'https://www.python.org'
    ]
    
    for url in start_urls:
        print(f"\n🚀 Starting crawl of: {url}")
        pages = crawler.crawl(url, max_pages=3)
        print(f"📊 Crawled {len(pages)} pages from {url}")