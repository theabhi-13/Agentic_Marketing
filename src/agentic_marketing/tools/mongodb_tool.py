from datetime import datetime
import json
from crewai.tools import tool
from .database import get_db_collection
@tool("Sync Lead Tool")
def sync_lead_data_tool(business_name: str, lead_data: dict, status: str = None) -> str:
    """
    Saves or updates full lead objects in MongoDB. 
    Accepts a dictionary of any size and merges it into the lead record.
    If 'status' is provided, it updates the record's status; otherwise, status remains unchanged.
    """
    try:
        collection = get_db_collection()
        
        # 1. Prepare the update payload (Always update timestamp)
        update_payload = {
            "updated_at": datetime.now().isoformat()
        }
        
        # Only update status if explicitly provided
        if status:
            update_payload["status"] = status

        # 2. Merge the incoming lead_data dictionary into our payload
        # This handles company_name, website_url, lead_details, etc.
        if isinstance(lead_data, str):
            try:
                lead_data = json.loads(lead_data)
            except:
                return "Error: lead_data must be a dictionary or a valid JSON string."
        
        update_payload.update(lead_data)

        # 3. Perform the 'Upsert'
        # $set will add new fields and update existing ones, leaving others untouched.
        collection.update_one(
            {"business_name": business_name},
            {"$set": update_payload},
            upsert=True
        )
        
        return f"Success: {business_name} synced with status '{status}'."
        
    except Exception as e:
        return f"Database error: {str(e)}"