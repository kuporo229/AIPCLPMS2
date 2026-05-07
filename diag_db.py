
import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

url = os.environ.get('SUPABASE_URL')
key = os.environ.get('SUPABASE_KEY')
service_key = os.environ.get('SUPABASE_SERVICE_KEY')

if not all([url, key, service_key]):
    print("Environment variables missing!")
    exit(1)

supabase = create_client(url, key)
supabase_service = create_client(url, service_key)

print(f"Connecting to {url}...")

try:
    print("\n--- Checking system_settings table ---")
    res = supabase_service.table('system_settings').select('*').execute()
    print(f"Rows found: {len(res.data)}")
    for row in res.data:
        print(f"  {row['key']}: {row['value']}")
except Exception as e:
    print(f"Error checking system_settings: {e}")

try:
    print("\n--- Checking storage bucket ---")
    buckets = supabase_service.storage.list_buckets()
    print(f"Buckets found: {[b.name for b in buckets]}")
except Exception as e:
    print(f"Error checking storage: {e}")
