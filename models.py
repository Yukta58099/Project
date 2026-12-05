
from pydantic import BaseModel


# -------------------- CREATE PURCHASE MODEL --------------------

class c_records(BaseModel):
    """
    Define the request body structure for creating a new purchase record.

    Attributes:
        p_id (int): Unique ID of the purchase.
        p_name (str): Name of the purchase item.
        p_type (str): Category or type of purchase.
        p_amount (int): Amount of the purchase.
        p_status (str): Current status of the purchase.
    """

    p_id: int
    p_name: str
    p_type: str
    p_amount: int
    p_status: str


# -------------------- UPDATE PURCHASE MODEL --------------------

class u_records(BaseModel):
    """
    Define the request body structure for updating a purchase record.

    Attributes:
        p_status (str): New status of the purchase.
        p_id (int): ID of the purchase to be updated.
    """

    p_status: str
    p_id: int


# -------------------- DELETE PURCHASE MODEL --------------------

class d_records(BaseModel):
    """
    Define the request body structure for deleting a purchase record.

    Attributes:
        p_id (int): ID of the purchase to be deleted.
    """

    p_id: int
