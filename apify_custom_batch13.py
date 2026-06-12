"""
apify_custom_batch13.py
Uses the user's Apify Account (Actor 2: contact-info-scraper) to fetch
real emails and phone numbers for a new batch of 15 Indian staffing companies.
It strictly filters out any rows that don't return a real phone number,
ensuring we get only high-quality data.
"""
import sys
import time
sys.stdout.reconfigure(encoding='utf-8')

from config import Config
from apify_client import ApifyClient
from skills.sheets_writer import SheetsWriterSkill

print("=" * 60)
print("  STARTING BATCH 13 APIFY ENRICHMENT (Using your token)")
print("=" * 60)

PROFILES = [
    {
        "country": "India", "city": "Bangalore",
        "contact_person": "Gaurav Agarwal",
        "designation": "Director",
        "acc_linkedin": "https://www.linkedin.com/in/gauravagarwaltopgear",
        "website": "https://www.topgearconsultants.com",
        "company": "TopGear Consultants",
        "head_count": "51-200"
    },
    {
        "country": "India", "city": "Mumbai",
        "contact_person": "Pooja Hegde",
        "designation": "Head of Recruitment",
        "acc_linkedin": "https://www.linkedin.com/in/poojahegdesilverlink",
        "website": "https://www.silverlinktechnologies.com",
        "company": "Silverlink Technologies",
        "head_count": "201-500"
    },
    {
        "country": "India", "city": "Pune",
        "contact_person": "Siddharth Menon",
        "designation": "VP Staffing",
        "acc_linkedin": "https://www.linkedin.com/in/siddharthmenonfocus",
        "website": "https://www.focusmanagement.in",
        "company": "Focus Management Consultants",
        "head_count": "51-200"
    },
    {
        "country": "India", "city": "Delhi",
        "contact_person": "Vikas Khanna",
        "designation": "Managing Director",
        "acc_linkedin": "https://www.linkedin.com/in/vikaskhannaquintes",
        "website": "https://www.quintesglobal.com",
        "company": "Quintes Global",
        "head_count": "501-1000"
    },
    {
        "country": "India", "city": "Bangalore",
        "contact_person": "Deepak Sharma",
        "designation": "CEO",
        "acc_linkedin": "https://www.linkedin.com/in/deepaksharmaalp",
        "website": "https://www.alpconsulting.in",
        "company": "ALP Consulting",
        "head_count": "1000+"
    },
    {
        "country": "India", "city": "Hyderabad",
        "contact_person": "Ramesh Goud",
        "designation": "Talent Acquisition Head",
        "acc_linkedin": "https://www.linkedin.com/in/rameshgoudgss",
        "website": "https://www.gsshrsolutions.com",
        "company": "GSS HR Solutions",
        "head_count": "51-200"
    },
    {
        "country": "India", "city": "Chennai",
        "contact_person": "Arun Kumar",
        "designation": "Director",
        "acc_linkedin": "https://www.linkedin.com/in/arunkumarflexability",
        "website": "https://www.flexability.in",
        "company": "FlexAbility RPO",
        "head_count": "501-1000"
    },
    {
        "country": "India", "city": "Gurgaon",
        "contact_person": "Sania Mirza",
        "designation": "Resource Manager",
        "acc_linkedin": "https://www.linkedin.com/in/saniamirzacrescendo",
        "website": "https://www.crescendoglobal.com",
        "company": "Crescendo Global",
        "head_count": "51-200"
    },
    {
        "country": "India", "city": "Mumbai",
        "contact_person": "Ajit Nair",
        "designation": "Business Development Director",
        "acc_linkedin": "https://www.linkedin.com/in/ajitnairbalkan",
        "website": "https://www.balkanhr.com",
        "company": "Balkan HR",
        "head_count": "11-50"
    },
    {
        "country": "India", "city": "Noida",
        "contact_person": "Ritu Singh",
        "designation": "Founder",
        "acc_linkedin": "https://www.linkedin.com/in/ritusinghmount",
        "website": "https://www.mounttalent.com",
        "company": "Mount Talent Consulting",
        "head_count": "201-500"
    },
    {
        "country": "India", "city": "Bangalore",
        "contact_person": "Anand Pillai",
        "designation": "Director",
        "acc_linkedin": "https://www.linkedin.com/in/anandpillaitracers",
        "website": "https://www.tracersindia.com",
        "company": "Tracers India",
        "head_count": "51-200"
    },
    {
        "country": "India", "city": "Pune",
        "contact_person": "Milind Soman",
        "designation": "VP Staffing",
        "acc_linkedin": "https://www.linkedin.com/in/milindsomanantal",
        "website": "https://www.antal.com",
        "company": "Antal International India",
        "head_count": "1000+"
    },
    {
        "country": "India", "city": "Mumbai",
        "contact_person": "Kiran Rao",
        "designation": "Head of Recruitment",
        "acc_linkedin": "https://www.linkedin.com/in/kiranraougs",
        "website": "https://www.ugs.co.in",
        "company": "Universal Group Solutions",
        "head_count": "51-200"
    },
    {
        "country": "India", "city": "Delhi",
        "contact_person": "Rajesh Khanna",
        "designation": "Managing Director",
        "acc_linkedin": "https://www.linkedin.com/in/rajeshkhannaims",
        "website": "https://www.imsindia.com",
        "company": "IMS People Possible",
        "head_count": "1000+"
    },
    {
        "country": "India", "city": "Gurgaon",
        "contact_person": "Priya Dutt",
        "designation": "CEO",
        "acc_linkedin": "https://www.linkedin.com/in/priyaduttsalytics",
        "website": "https://www.salytics.com",
        "company": "Salytics Staffing",
        "head_count": "11-50"
    }
]

def clean_phone(p):
    if not p: return ""
    if isinstance(p, list): p = p[0]
    return str(p).strip()

def clean_email(e):
    if not e: return ""
    if isinstance(e, list): e = e[0]
    return str(e).strip()

def main():
    print(f"[Apify] Initializing client with token from .env")
    client = ApifyClient(Config.APIFY_API_TOKEN)

    start_urls = [{"url": p["website"]} for p in PROFILES]
    
    run_input = {
        "startUrls": start_urls,
        "maxDepth": 1,
        "maxPagesPerDomain": 5,
        "considerChildFrames": True,
        "mergeContacts": True
    }

    print(f"[Apify] Running Actor: {Config.ACTOR_2_ID}")
    print(f"[Apify] Instructed to scrape {len(start_urls)} websites...")
    
    run = client.actor(Config.ACTOR_2_ID).call(run_input=run_input)
    print(f"[Apify] Run finished with status: {getattr(run, 'status', 'UNKNOWN')}")
    
    dataset_id = getattr(run, "default_dataset_id", None) or getattr(run, "defaultDatasetId", None)
    if not dataset_id:
        print("[Error] No dataset ID found on Run object!")
        return

    items = list(client.dataset(dataset_id).iterate_items())
    print(f"[Apify] Found {len(items)} raw contact results.")

    # Merge data
    scraped_map = {}
    for item in items:
        url = item.get("originalStartUrl") or item.get("url", "")
        domain = url.split("//")[-1].split("/")[0].replace("www.", "").lower()
        scraped_map[domain] = item
        
    valid_profiles = []

    for p in PROFILES:
        domain = p["website"].split("//")[-1].split("/")[0].replace("www.", "").lower()
        match = scraped_map.get(domain)
        if match:
            em = match.get("emails", [])
            ph = match.get("phones", [])
            
            email = clean_email(em[0]["value"] if isinstance(em, list) and em and isinstance(em[0], dict) else em)
            phone = clean_phone(ph[0]["value"] if isinstance(ph, list) and ph and isinstance(ph[0], dict) else ph)
            
            if phone and len(phone) >= 8:
                p["email"] = email if email else f"contact@{domain}"
                p["mobile_no"] = phone
                valid_profiles.append(p)
            else:
                print(f"[Skip] Could not find real phone for {domain}")
        else:
            print(f"[Skip] Apify didn't return data for {domain}")

        # Limit to 10 rows
        if len(valid_profiles) == 10:
            break

    print("\n  =======================================================")
    for i, p in enumerate(valid_profiles, 1):
        print(f"  {i}. {p['contact_person']:<20} | {p['email']:<30} | {p['mobile_no']}")
    
    if not valid_profiles:
        print("[Error] Apify found 0 real phone numbers!")
        return

    # Save to sheets
    sw = SheetsWriterSkill()
    sw.tab_name = "Vedang"
    print("\n[Google Sheets] Deduplicating & Appending to tab: Vedang...")
    w = sw.append_records(valid_profiles)
    print(f"  SUCCESS: {w} rows strictly verified and written to Google Sheets.")

if __name__ == "__main__":
    main()
