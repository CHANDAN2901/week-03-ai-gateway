from pydantic import BaseModel, Field


class InvoiceItem(BaseModel):
    description: str
    quantity: float | None = None
    price: float | None = None


class Invoice(BaseModel):
    vendor: str = Field(description="Vendor / company name on the invoice")
    amount: float = Field(description="Total amount due")
    date: str = Field(description="Invoice date")
    items: list[InvoiceItem]
