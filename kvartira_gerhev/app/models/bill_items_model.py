from sqlmodel import SQLModel, Field

class BillItem(SQLModel, table=True):
    bill_item_id: int = Field(default=None, primary_key=True)
    bill_id: int = Field(foreign_key="bill.bill_id")
    service_id: int = Field(foreign_key="service.service_id")
    amount: float
    unit_price: float
    total: float