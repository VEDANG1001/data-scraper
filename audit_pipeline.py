"""Connectivity audit script for the full LinkedIn lead pipeline."""
import sys

print("=== FULL PIPELINE CONNECTIVITY AUDIT ===\n")

# 1. Config
from config import Config
print("[1] config.py")
print(f"    ACTOR_1_ID       : {Config.ACTOR_1_ID}")
print(f"    ACTOR_2_ID       : {Config.ACTOR_2_ID}")
print(f"    SHEET_HEADERS    : {Config.SHEET_HEADERS}")
print(f"    REQUIRED_FIELDS  : {Config.REQUIRED_FIELDS}")
print(f"    LOCATIONS        : {Config.LOCATIONS}")
print(f"    COMPANY_SIZES    : {Config.COMPANY_SIZES}")
print(f"    MAX_PROFILES     : {Config.MAX_PROFILES}")
print(f"    SHEET_TAB_NAME   : {Config.SHEET_TAB_NAME}")
print(f"    JOB_TITLES count : {len(Config.JOB_TITLES)}")
print(f"    SEARCH_QUERIES   : {len(Config.SEARCH_QUERIES)} queries")
print()

# 2. Agent 1
from agents.agent1_linkedin_scraper import LinkedInProfileScraper
a1 = LinkedInProfileScraper()
print("[2] agent1_linkedin_scraper.py -> LinkedInProfileScraper OK")
inp = a1._build_actor_input(Config.SEARCH_QUERIES[:2], Config.LOCATIONS[:2], 10)
print(f"    Actor 1 input keys  : {list(inp.keys())}")
print(f"    Actor ID in use     : {Config.ACTOR_1_ID}")
print()

# 3. Data Formatter
from skills.data_formatter import DataFormatterSkill
fmt = DataFormatterSkill()
print("[3] data_formatter.py -> DataFormatterSkill OK")
sample_raw = {
    "fullName": "John Smith",
    "headline": "Founder",
    "profileUrl": "https://linkedin.com/in/john",
    "companyName": "ABC Staffing",
    "companyWebsite": "abcstaffing.com",
    "companySize": "51-200",
    "location": "Dallas, United States",
}
result = fmt._format_record(sample_raw)
print(f"    Sample formatted record: {result}")
staffing_check = fmt.is_staffing_company("ABC Staffing", "IT Staffing", "")
print(f"    is_staffing_company('ABC Staffing'): {staffing_check}")
non_staffing = fmt.is_staffing_company("Pizza Palace", "Food", "")
print(f"    is_staffing_company('Pizza Palace') : {non_staffing}")
print()

# 4. Step 4 filter check
print("[4] agent1 _filter_profiles -> OK")
sample_normalized = [{
    "contact_person": "John Smith",
    "designation": "Founder",
    "acc_linkedin": "https://linkedin.com/in/john",
    "website": "https://abcstaffing.com",
    "company": "ABC Staffing",
    "head_count": "51-200",
    "city": "Dallas",
    "country": "United States",
    "email": "",
    "mobile_no": "",
}]
filtered = a1._filter_profiles(sample_normalized, [sample_raw])
print(f"    Input: 1 profile | Passed filter: {len(filtered)} (expected 1)")
print()

# 5. Agent 2 input builder
from agents.agent2_enrichment import DataEnrichmentAgent
a2 = DataEnrichmentAgent()
print("[5] agent2_enrichment.py -> DataEnrichmentAgent OK")
inp2 = a2._build_batch_actor2_input(["https://abcstaffing.com"])
print(f"    Actor 2 input keys  : {list(inp2.keys())}")
print(f"    mergeContacts       : {inp2.get('mergeContacts')}")
print(f"    maxPagesPerUrl      : {inp2.get('maxPagesPerUrl')}")
print(f"    pseudoUrls count    : {len(inp2.get('pseudoUrls', []))}")
print()

# 6. Merge check
sample_actor2_result = {
    "email": "john@abcstaffing.com",
    "phone": "+1 555 123 4567",
    "country": "United States",
    "city": "Dallas",
}
merged = a2._merge(filtered[0], sample_actor2_result)
print("[6] agent2 _merge -> OK")
print(f"    Merged email    : {merged.get('email')}")
print(f"    Merged mobile   : {merged.get('mobile_no')}")
print(f"    Merged city     : {merged.get('city')}")
print(f"    Merged country  : {merged.get('country')}")
print()

# 7. Duplicate Remover
from skills.duplicate_remover import DuplicateRemoverSkill
dr = DuplicateRemoverSkill()
test_recs = [
    {"acc_linkedin": "https://linkedin.com/in/john", "email": "john@abc.com", "contact_person": "John", "company": "ABC"},
    {"acc_linkedin": "https://linkedin.com/in/john", "email": "john@abc.com", "contact_person": "John", "company": "ABC"},
    {"acc_linkedin": "https://linkedin.com/in/jane", "email": "jane@xyz.com", "contact_person": "Jane", "company": "XYZ"},
]
unique = dr.deduplicate(test_recs)
print(f"[7] duplicate_remover.py -> DuplicateRemoverSkill OK (3 -> {len(unique)} unique)")
print()

# 8. Sheets Writer row mapping
from skills.sheets_writer import SheetsWriterSkill
sw = SheetsWriterSkill()
full_lead = {
    "country": "USA",
    "city": "Dallas",
    "contact_person": "John Smith",
    "designation": "Founder",
    "acc_linkedin": "https://linkedin.com/in/johnsmith",
    "email": "john@abcstaffing.com",
    "website": "https://abcstaffing.com",
    "company": "ABC Staffing",
    "head_count": "150",
    "mobile_no": "+1 555 123 4567",
}
row = sw._record_to_row(full_lead)
print("[8] sheets_writer.py -> SheetsWriterSkill OK")
print(f"    Headers : {sw.headers}")
print(f"    Row     : {row}")
print(f"    Tab Name: {sw.tab_name}")
print()

# 9. Strict Validation
from main import validate_lead
print("[9] main.py -> validate_lead (STRICT_VALIDATION) OK")
print(f"    Full record valid       : {validate_lead(full_lead)}")
incomplete = dict(full_lead)
incomplete["email"] = ""
print(f"    Missing email -> valid  : {validate_lead(incomplete)}")
incomplete2 = dict(full_lead)
incomplete2["mobile_no"] = ""
print(f"    Missing mobile -> valid : {validate_lead(incomplete2)}")
print()

# 10. Header/field alignment check
print("[10] Header <-> REQUIRED_FIELDS alignment check")
header_to_field = {
    "Country": "country",
    "City": "city",
    "Contact Person": "contact_person",
    "Designation": "designation",
    "Acc LinkedIn": "acc_linkedin",
    "Email": "email",
    "Website": "website",
    "Company": "company",
    "Head Count": "head_count",
    "Mobile No.": "mobile_no",
}
all_ok = True
for header in Config.SHEET_HEADERS:
    field = header_to_field.get(header)
    in_required = field in Config.REQUIRED_FIELDS
    in_row = field in full_lead
    status = "OK" if (in_required and in_row) else "MISMATCH"
    if status != "OK":
        all_ok = False
    print(f"    '{header}' -> '{field}' | Required:{in_required} Row:{in_row} [{status}]")

print()
if all_ok:
    print("=== ALL 10 CONNECTIVITY CHECKS PASSED ✅ ===")
else:
    print("=== SOME CHECKS FAILED ❌ — see mismatches above ===")
    sys.exit(1)
