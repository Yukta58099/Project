from pydantic import BaseModel

class c_records(BaseModel):
    p_id : int
    p_name : str
    p_type: str
    p_amount: int
    p_status: str

class u_records(BaseModel):
    p_status: str  
    p_id : int 

class d_records(BaseModel):
    p_id : int  
