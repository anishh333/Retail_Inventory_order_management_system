from typing import Optional, List, Dict
from src.config import get_supabase
from supabase import Client # pyright: ignore[reportMissingImports] 

class Customer:
    def __init__(self):
        self._sb : Client = get_supabase()

    def create_customer(self,name:str,email:str,phone:int,city:str | None=None)-> Optional[Dict]:
        payload={"name":name,"email":email,"phone":phone}
        if city is not None:
            payload["city"]=city
        self._sb.table("customers").insert([payload]).execute()
        resp = self._sb.table("customers").select("*").eq("email", email).limit(1).execute()
        return resp.data[0] if resp.data else None
    
    def get_customer_by_id(self,cust_id: int) -> Optional[Dict]:
        resp = self._sb.table("customers").select("*").eq("cust_id", cust_id).limit(1).execute()
        return resp.data[0] if resp.data else None

    def get_customer_by_email(self,email: str) -> Optional[Dict]:
            resp = self._sb.table("customers").select("*").eq("email", email).limit(1).execute()
            return resp.data[0] if resp.data else None
        
    def update_customer(self,cust_id: int, fields: Dict) -> Optional[Dict]:
            """
            Update and then return the updated row (two-step).
            """
            self._sb.table("customers").update(fields).eq("cust_id", cust_id).execute()
            resp = self._sb.table("customers").select("*").eq("cust_id", cust_id).limit(1).execute()
            return resp.data[0] if resp.data else None
        
    def delete_customer(self,cust_id: int) -> Optional[Dict]:
            # fetch row before delete (so we can return it)
            resp_before = self._sb.table("customers").select("*").eq("cust_id", cust_id).limit(1).execute()
            row = resp_before.data[0] if resp_before.data else None
            self._sb.table("customers").delete().eq("cust_id", cust_id).execute()
            return row
        
    def list_customers(self) -> List[Dict]:
            q = self._sb.table("customers").select("*").order("cust_id", desc=False).limit(1000)
            resp = q.execute()
            return resp.data or []
