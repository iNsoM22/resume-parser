from datetime import datetime, timedelta
from services.db import supabase

def delete_old_records():
    """Delete records older than 3 hours."""
    try:
        cutoff = (datetime.utcnow() - timedelta(hours=3)).isoformat()

        response_docs = supabase.table("documents").delete().lt("created_at", cutoff).execute()
        print(f"[Cleanup] Deleted {len(response_docs.data)} old records from 'documents' before {cutoff}")

        response_jobs = supabase.table("job_descriptions").delete().lt("created_at", cutoff).execute()
        print(f"[Cleanup] Deleted {len(response_jobs.data)} old records from 'job_descriptions' before {cutoff}")

    except Exception as e:
        print("[Cleanup Error]:", e)
