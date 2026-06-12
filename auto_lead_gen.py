import os
import sys
import json
import argparse
import time
import requests
from bs4 import BeautifulSoup
from duckduckgo_search import DDGS
import google.generativeai as genai

# Import the existing SheetsWriterSkill from your project
from skills.sheets_writer import SheetsWriterSkill

def scrape_webpage(url):
    """Fetches text content from a URL."""
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36"
        }
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Remove scripts and styles
        for script in soup(["script", "style"]):
            script.decompose()
            
        text = soup.get_text(separator=' ', strip=True)
        # Limit text length to avoid token limits in Gemini
        return text[:8000]
    except Exception as e:
        return ""

def extract_lead_via_gemini(text, industry, location):
    """Uses Google Gemini API to extract strict B2B lead info from text."""
    prompt = f"""
You are an expert B2B lead researcher. Extract a highly specific business lead from the following webpage text.

TARGET: Find a decision-maker (CEO, Founder, Managing Director, Director, Head of Recruitment, VP Staffing) 
for a "{industry}" company located in "{location}, India".

RULES FOR DATA EXTRACTION:
1. Mobile number MUST be a strictly valid Indian mobile number format starting with +91 (e.g., +91 9876543210).
2. Email MUST be a professional business email.
3. If ANY of the required fields are missing or if the person is NOT a top executive for an Indian staffing/recruitment company, return an EMPTY JSON object: {{}}

Return ONLY a valid JSON object with the following keys, with no markdown formatting around it:
{{
    "country": "India",
    "city": "City Name",
    "contact_person": "Full Name",
    "designation": "Job Title",
    "acc_linkedin": "LinkedIn URL (or generate a search URL if exact is missing but person exists)",
    "email": "email@company.com",
    "website": "https://company.com",
    "company": "Company Name",
    "head_count": "51-200",
    "mobile_no": "'+91 XXXXXXXXXX"
}}

Webpage Text:
{text}
"""
    try:
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(prompt)
        content = response.text.strip()
        
        # Clean markdown if present
        if content.startswith("```json"):
            content = content[7:]
        if content.endswith("```"):
            content = content[:-3]
            
        data = json.loads(content.strip())
        
        # Validation checks
        required_keys = ["country", "city", "contact_person", "designation", "acc_linkedin", "email", "website", "company", "head_count", "mobile_no"]
        
        if not data or not all(data.get(k) for k in required_keys):
            return None
            
        # Basic mobile number check
        mob = data["mobile_no"]
        if "91" not in mob or len(mob) < 10:
            return None
            
        return data

    except Exception as e:
        return None

def main():
    parser = argparse.ArgumentParser(description="Automated AI B2B Lead Generator")
    parser.add_argument("--industry", type=str, default="Staffing", help="Target industry (e.g., 'Staffing', 'IT Recruitment')")
    parser.add_argument("--location", type=str, default="Mumbai", help="Target city in India")
    parser.add_argument("--count", type=int, default=5, help="Number of leads to generate")
    args = parser.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("\n❌ GEMINI_API_KEY set nahi hai.")
        print("\nSetup Instructions:")
        print("1. Get a free API key from Google AI Studio: https://aistudio.google.com/app/apikey")
        print("2. Set it in your terminal:")
        print('   Windows (CMD): set GEMINI_API_KEY="your-key-here"')
        print('   Windows (PowerShell): $env:GEMINI_API_KEY="your-key-here"')
        sys.exit(1)

    genai.configure(api_key=api_key)
    sw = SheetsWriterSkill()

    collected_leads = []
    
    # Generate varied queries to get wider results
    queries = [
        f"Top {args.industry} agencies in {args.location} CEO contact email phone",
        f"List of {args.industry} firms in {args.location} Managing Director mobile number",
        f"Best {args.industry} consultants {args.location} founder contact details"
    ]

    print(f"\n🚀 Starting Automated Lead Generation for {args.industry} in {args.location} (Target: {args.count} leads)")
    
    try:
        with DDGS() as ddgs:
            for query in queries:
                if len(collected_leads) >= args.count:
                    break
                    
                print(f"🔎 Searching Web: '{query}'")
                results = ddgs.text(query, max_results=15)
                
                for r in results:
                    if len(collected_leads) >= args.count:
                        break
                        
                    url = r.get("href")
                    print(f"   [Reading] {url} ...")
                    text_content = scrape_webpage(url)
                    
                    if len(text_content) > 200:
                        print("   [Brain] Analyzing with Google Gemini...")
                        lead = extract_lead_via_gemini(text_content, args.industry, args.location)
                        
                        if lead:
                            print(f"   ✅ [FOUND] {lead['contact_person']} - {lead['designation']} at {lead['company']}")
                            collected_leads.append(lead)
                        else:
                            print("   ❌ [REJECTED] Incomplete or irrelevant data.")
                            
                    time.sleep(1) # Prevent rate limiting

    except Exception as e:
        print(f"Search failed: {e}")

    # Final Step: Push to Google Sheets
    if collected_leads:
        print(f"\n💾 Appending {len(collected_leads)} verified leads to Google Sheets...")
        sw.append_records(collected_leads)
        print("🎉 Automation Complete!")
    else:
        print("\n⚠️ No complete verified leads found in this run. Try running again or changing the location.")

if __name__ == "__main__":
    main()
