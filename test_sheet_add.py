import sys
from skills.sheets_writer import SheetsWriterSkill

def add_test_row():
    sw = SheetsWriterSkill()
    
    # We will add a single test row to verify connectivity
    # Using the exact required format:
    # Country | City | Contact Person | Designation | Acc LinkedIn | Email | Website | Company | Head Count | Mobile No.
    
    test_row = {
        "country": "India",
        "city": "Ahmedabad",
        "contact_person": "TEST USER",
        "designation": "Connectivity Tester",
        "acc_linkedin": "https://linkedin.com/in/test-connectivity",
        "email": "test@connectivity.com",
        "website": "https://connectivity.com",
        "company": "Test Connect Corp",
        "head_count": "1-10",
        "mobile_no": "+91 00000 00000"
    }
    
    print("Testing connection by adding 1 row to 'Vedang' tab...")
    
    try:
        sw.append_records([test_row])
        print("✅ SUCCESS! Test row was successfully added to your Google Sheet.")
    except Exception as e:
        print(f"❌ FAILED! Error connecting to Google Sheets: {e}")

if __name__ == '__main__':
    add_test_row()
