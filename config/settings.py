# WEB SERCH INC. - Configuration Settings
# Location: /WebSerchInc/crawler/config/settings.py

# Crawler Settings
CRAWL_DELAY = 1  # Seconds between requests
MAX_PAGES_PER_SITE = 100
USER_AGENT = "WebSerchBot/1.0 (Educational Project)"

# Respect robots.txt (future feature)
RESPECT_ROBOTS = True

# Storage Settings
DATA_DIR = "../data"
LOG_DIR = "../logs"

# Allowed domains (empty = all domains)
ALLOWED_DOMAINS = []  # e.g., ['python.org', 'wikipedia.org']

# Exclude patterns
EXCLUDE_PATTERNS = [
    '.jpg', '.jpeg', '.png', '.gif', '.pdf', '.doc',
    'login', 'signup', 'mailto:', 'tel:'
]