"""
check_connectivity.py
─────────────────────────────────────────────────────────────────
Full connectivity check for all pipeline services:
  [1] Config  — all required .env keys present
  [2] Apify   — API token valid, actor reachable, account info
  [3] Sheets  — auth, spreadsheet access, tab + headers OK
  [4] Summary — pass/fail per service
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

from config import Config

PASS = "✅  PASS"
FAIL = "❌  FAIL"
WARN = "⚠️   WARN"

results = {}

def section(title):
    print()
    print("─" * 60)
    print(f"  {title}")
    print("─" * 60)

print("=" * 60)
print("      FULL PIPELINE CONNECTIVITY CHECK")
print("=" * 60)

# ── [1] CONFIG CHECK ──────────────────────────────────────────
section("[1] CONFIG — .env keys")

checks = {
    "APIFY_API_TOKEN": bool(Config.APIFY_API_TOKEN),
    "GOOGLE_SHEET_ID": bool(Config.GOOGLE_SHEET_ID),
    "ACTOR_1_ID":      bool(Config.ACTOR_1_ID),
    "ACTOR_2_ID":      bool(Config.ACTOR_2_ID),
    "LOCATIONS":       bool(Config.LOCATIONS),
    "JOB_TITLES":      len(Config.JOB_TITLES) > 0,
    "SHEET_TAB_NAME":  bool(Config.SHEET_TAB_NAME),
}
config_ok = True
for key, ok in checks.items():
    status = PASS if ok else FAIL
    val = getattr(Config, key, None)
    display = str(val)[:60] if val else "(empty)"
    print(f"  {status}  {key:<25} = {display}")
    if not ok:
        config_ok = False

results["Config"] = config_ok
print(f"\n  → Config: {'ALL GOOD' if config_ok else 'MISSING KEYS — fix .env'}")

# ── [2] APIFY CHECK ───────────────────────────────────────────
section("[2] APIFY — API token & account")

try:
    from apify_client import ApifyClient
    client = ApifyClient(Config.APIFY_API_TOKEN)

    # Check token validity via user info
    print("  Checking API token...")
    user_obj = client.user("me").get()
    # apify-client may return a Pydantic model OR a dict
    def _get(obj, key, default="?"):
        if obj is None:
            return default
        if isinstance(obj, dict):
            return obj.get(key, default)
        return getattr(obj, key, default)

    username  = _get(user_obj, "username")
    plan_obj  = _get(user_obj, "plan", {})
    plan      = plan_obj.get("id", "?") if isinstance(plan_obj, dict) else getattr(plan_obj, "id", "?")
    print(f"  {PASS}  Logged in as   : {username}")
    print(f"  {PASS}  Plan           : {plan}")

    # Check Actor 1 is accessible
    print(f"\n  Checking Actor 1 ({Config.ACTOR_1_ID})...")
    try:
        actor_obj = client.actor(Config.ACTOR_1_ID).get()
        # apify-client may return Pydantic model or dict
        a1_name = (actor_obj.get("name") if isinstance(actor_obj, dict)
                   else getattr(actor_obj, "name", None)) or Config.ACTOR_1_ID
        print(f"  {PASS}  Actor 1 found  : {a1_name}")
        apify_a1_ok = True
    except Exception as e:
        print(f"  {FAIL}  Actor 1 error  : {e}")
        apify_a1_ok = False

    # Check Actor 2 is accessible
    print(f"\n  Checking Actor 2 ({Config.ACTOR_2_ID})...")
    try:
        actor2_obj = client.actor(Config.ACTOR_2_ID).get()
        a2_name = (actor2_obj.get("name") if isinstance(actor2_obj, dict)
                   else getattr(actor2_obj, "name", None)) or Config.ACTOR_2_ID
        print(f"  {PASS}  Actor 2 found  : {a2_name}")
        apify_a2_ok = True
    except Exception as e:
        print(f"  {FAIL}  Actor 2 error  : {e}")
        apify_a2_ok = False

    # Check recent runs / credits
    print(f"\n  Checking account usage...")
    try:
        limits_obj = client.user("me").get()
        monthly_usage = _get(limits_obj, "monthlyUsage", {})
        if isinstance(monthly_usage, dict):
            actor_compute = monthly_usage.get("actorComputeUnits", "?")
        else:
            actor_compute = getattr(monthly_usage, "actorComputeUnits", "?")
        print(f"  {PASS}  Monthly actor compute used : {actor_compute} CU")
    except Exception:
        print(f"  {WARN}  Could not fetch usage details")

    apify_ok = apify_a1_ok and apify_a2_ok
    results["Apify"] = apify_ok

except Exception as e:
    print(f"  {FAIL}  Apify connection failed: {e}")
    results["Apify"] = False

print(f"\n  → Apify: {'CONNECTED' if results.get('Apify') else 'CONNECTION FAILED'}")

# ── [3] GOOGLE SHEETS CHECK ───────────────────────────────────
section("[3] GOOGLE SHEETS — auth & spreadsheet")

try:
    from skills.sheets_writer import SheetsWriterSkill
    sw = SheetsWriterSkill()
    service = sw._get_service()
    print(f"  {PASS}  OAuth2 / Service Account authenticated")

    # Read spreadsheet metadata
    spreadsheet = service.spreadsheets().get(spreadsheetId=Config.GOOGLE_SHEET_ID).execute()
    title     = spreadsheet.get("properties", {}).get("title", "?")
    sheets    = spreadsheet.get("sheets", [])
    tab_names = [s["properties"]["title"] for s in sheets]
    print(f"  {PASS}  Spreadsheet    : '{title}'")
    print(f"  {PASS}  Sheet ID       : {Config.GOOGLE_SHEET_ID}")
    print(f"  {PASS}  Existing tabs  : {tab_names}")

    # Tab check
    if Config.SHEET_TAB_NAME in tab_names:
        print(f"  {PASS}  Tab '{Config.SHEET_TAB_NAME}' exists")
    else:
        print(f"  {WARN}  Tab '{Config.SHEET_TAB_NAME}' missing — will be auto-created on first run")

    # Headers check
    result = (
        service.spreadsheets()
        .values()
        .get(spreadsheetId=Config.GOOGLE_SHEET_ID, range=f"{Config.SHEET_TAB_NAME}!A1:J1")
        .execute()
    )
    existing_headers = result.get("values", [[]])[0] if result.get("values") else []
    if existing_headers == Config.SHEET_HEADERS:
        print(f"  {PASS}  Headers match  : {existing_headers}")
    elif not existing_headers:
        print(f"  {WARN}  No headers yet (will be written on first run)")
    else:
        print(f"  {WARN}  Header mismatch!")
        print(f"         Expected: {Config.SHEET_HEADERS}")
        print(f"         Found   : {existing_headers}")

    sheets_ok = True
    results["Google Sheets"] = True

except FileNotFoundError as e:
    print(f"  {FAIL}  Credentials file not found: {e}")
    results["Google Sheets"] = False
except Exception as e:
    print(f"  {FAIL}  Sheets error: {type(e).__name__}: {e}")
    results["Google Sheets"] = False

print(f"\n  → Google Sheets: {'CONNECTED' if results.get('Google Sheets') else 'CONNECTION FAILED'}")

# ── [4] SUMMARY ───────────────────────────────────────────────
print()
print("=" * 60)
print("  CONNECTIVITY SUMMARY")
print("=" * 60)
all_pass = True
for service, ok in results.items():
    icon = PASS if ok else FAIL
    print(f"  {icon}  {service}")
    if not ok:
        all_pass = False

print()
if all_pass:
    print("  🎉  ALL SERVICES CONNECTED — pipeline is ready!")
else:
    print("  ⚠️   Some services failed — check errors above.")
print("=" * 60)

sys.exit(0 if all_pass else 1)
