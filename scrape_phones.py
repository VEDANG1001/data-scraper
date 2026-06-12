import urllib.request
import re

urls = [
    'https://www.cielhr.com/contact-us/',
    'https://www.sutrahr.com/contact-us/',
    'https://www.talentcorner.in/contact-us/',
    'https://www.abcconsultants.in/contact-us/',
    'https://www.husys.com/contact-us/',
    'https://www.pipal.in/contact-us/',
    'https://www.geniusconsultant.com/contact',
    'https://www.tminetwork.com/contact-us/',
    'https://www.innovsource.com/contact-us',
    'https://www.antal.com'
]

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml',
    'Accept-Language': 'en-US,en;q=0.9',
}

for url in urls:
    try:
        req = urllib.request.Request(url, headers=headers)
        html = urllib.request.urlopen(req, timeout=10).read().decode('utf-8', errors='ignore')
        
        # Look for tel: links first
        tels = re.findall(r'href=[\"\']?tel:([^\"\'>\s]+)', html)
        valid_tels = [t for t in tels if len(re.sub(r'\D', '', t)) >= 8]
        if valid_tels:
            print(f"{url} -> TEL: {list(set(valid_tels))[:2]}")
            continue
            
        # Fallback to text regex
        phones = re.findall(r'(?:\+?91[\s-]?)?(?:0)?[\s-]?(?:\d{3,4}[\s-]?){2}\d{3,4}', html)
        valid_phones = [p for p in phones if len(re.sub(r'\D', '', p)) >= 8]
        if valid_phones:
            print(f"{url} -> Regex: {list(set(valid_phones))[:2]}")
        else:
            print(f"{url} -> NO PHONE")
    except Exception as e:
        print(f"{url} FAILED {type(e).__name__}")
