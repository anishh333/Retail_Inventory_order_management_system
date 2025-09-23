from typing import List, Dict, Optional
from src.config import get_supabase
from supabase import Client  # pyright: ignore[reportMissingImports]

class Order:
    def __init__(self):
        self._sb: Client = get_supabase()

    def create_order(self, cust_id: int, order_items: List[Dict], status: str = "PLACED", amount: float = 0.0) -> Optional[Dict]:

        order_payload = {
            "cust_id": cust_id,
            "status": status,
            "total_amount": amount
        }
        order_resp = self._sb.table("orders").insert([order_payload]).execute()
        if not order_resp.data:
            return None
    
        order = order_resp.data[0]
        order_id = order["order_id"]
        for item in order_items:
            item_payload = {
                "order_id": order_id,
                "prod_id": item["prod_id"],
                "quantity": item["quantity"],
                "price": item["price"]
            }
            self._sb.table("order_items").insert([item_payload]).execute()
        return order

    def fetch(self,order_id:int)->Optional[Dict]:
        resp=self._sb.table("orders").select("*,customers(*),order_items(*,products(*))").eq("order_id",order_id).execute()
        return resp.data
    
    def list_customers(self)->Optional[Dict]:
        q = self._sb.table("customers").select("*").order("cust_id", desc=False).limit(1000)
        resp = q.execute()
        return resp.data or []
    
    def cancel_order(self, order_id: int, cust_id: int):
        resp=self._sb.table("orders").select("*").eq("order_id",order_id).eq("cust_id",cust_id).execute()

        
        if not resp.data:  
            return {"error": "Order not found or does not belong to customer"}
        
    
        if resp.data[0]["status"] == "CANCELLED":
            return {"message": "Order is already cancelled"}
        
        update_resp = (
            self._sb.table("orders")
            .update({"status": "CANCELLED"})
            .eq("order_id", order_id)
            .eq("cust_id", cust_id)
            .execute()
        )
        
        return {"message": "Order cancelled successfully", "data": update_resp.data}
