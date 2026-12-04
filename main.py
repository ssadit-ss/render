
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="Discount Calculation API",
    description="API for calculating discounted product prices",
    version="1.0.0"
)


class DiscountRequest(BaseModel):
    unit_price: float = Field(gt=0)
    discount_percent: float = Field(ge=0, le=100)


class DiscountResponse(BaseModel):
    final_price: float


@app.get("/")
def home():
    return {
        "message": "Discount API is running"
    }


@app.post("/calculate", response_model=DiscountResponse)
def calculate_discount(data: DiscountRequest):

    discount_amount = (
        data.unit_price * data.discount_percent / 100
    )

    final_price = data.unit_price - discount_amount

    return {
        "final_price": round(final_price, 2)
    }
