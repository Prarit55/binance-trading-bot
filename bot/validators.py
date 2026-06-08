from pydantic import BaseModel, Field, field_validator,model_validator
from typing import Optional

class OrderValidator(BaseModel):
    symbol: str = Field(..., min_length=5)
    side: str
    order_type: str
    quantity: float = Field(..., gt=0)
    price: Optional[float] = Field(None, gt=0)

    @field_validator('symbol')
    def validate_symbol(cls, v):
        return v.upper().strip()

    @field_validator('side')
    def validate_side(cls, v):
        v = v.upper().strip()
        if v not in ['BUY', 'SELL']:
            raise ValueError("Side must be either 'BUY' or 'SELL'")
        return v

    @field_validator('order_type')
    def validate_order_type(cls, v):
        v = v.upper().strip()
        if v not in ['MARKET', 'LIMIT']:
            raise ValueError("Order Type must be either 'MARKET' or 'LIMIT'")
        return v

    @model_validator(mode='after')
    def check_price_for_limit(self):
        if self.order_type == 'LIMIT' and not self.price:
            raise ValueError("Price is required when order type is LIMIT")
        return self