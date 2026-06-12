# Scraping-Apify Agent Configuration
# Fill in all fields marked with <<<YOUR_VALUE>>>

## Apify Configuration

APIFY_API_TOKEN=<<<YOUR_APIFY_API_TOKEN>>>

### Actor 1 — Google Maps Scraper
# Recommended: compass/google-maps-scraper OR apify/google-maps-scraper
ACTOR_1_ID=compass/google-maps-scraper

### Actor 2 — Business Enrichment / Contact Info
# Recommended: apify/contact-info-scraper OR curious_coder/website-email-scraper
ACTOR_2_ID=apify/contact-info-scraper

---

## Scraping Target

KEYWORDS=restaurants, cafes, hotels
LOCATION=Ahmedabad, India
CATEGORY=Food & Drink
MAX_RESULTS_PER_KEYWORD=50
INCLUDE_NEARBY=false

---

## AI Model (for data extraction/cleaning)

# Options: openai, gemini, anthropic
AI_PROVIDER=openai
AI_API_KEY=<<<YOUR_OPENAI_OR_GEMINI_API_KEY>>>
AI_MODEL=gpt-4o-mini

---

## Google Sheets Output

GOOGLE_SHEET_ID=<<<YOUR_GOOGLE_SHEET_ID>>>
# Tab/sheet name inside the spreadsheet
SHEET_TAB_NAME=Leads

### Columns (in order they appear in the sheet)
SHEET_COLUMNS=Business Name,Category,Address,City,State,Phone,Email,Website,Instagram,Facebook,LinkedIn,Rating,Reviews,Summary,Contact Page,Latitude,Longitude,Google Maps URL,Date Scraped,Status

---

## Schedule

# Options: daily, weekly, manual
SCHEDULE_TYPE=daily
# Time in 24hr format (IST)
SCHEDULE_TIME=09:00
# Day if weekly (monday, tuesday, etc.)
SCHEDULE_DAY=monday

---

## Google Credentials

# Path to credentials.json from Google Cloud Console
GOOGLE_CREDENTIALS_FILE=credentials.json

---

## Behavior Settings

MAX_RETRIES=2
SKIP_EMPTY_WEBSITES=true
REMOVE_DUPLICATES=true
LOG_FAILED_RECORDS=true
LOG_FILE=logs/run.log
