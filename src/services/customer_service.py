from typing import List, Dict
from src.dao.customer_dao import Customer

class CustomerError(Exception):
    pass
class CustomerService:
    def __init__(self):
        self.customer : Customer=Customer()
    
    def add_customer(self,name:str,email:str,phone:int,city:str)->Dict:
        existing=self.customer.get_customer_by_email(email)
        if existing:
            raise CustomerError(f"email is invalid {email}")
        return self.customer.create_customer(name,email,phone,city)
    
    def update_customer_values(self,cust_id,phone,city):
        existing=self.customer.get_customer_by_id(cust_id)
        if not existing:
            raise CustomerError(f"There is no customer with that id")
        return self.customer.update_customer(cust_id, {"phone": phone,"city":city})
    
    def customers_list(self):
        allp=self.customer.list_customers()
        return [p for p in allp]