import json
import re
import logging
from pathlib import Path
from typing import Optional, Dict, Any, List
from pydantic import BaseModel, Field, field_validator, ValidationError
from .config import ORDERS_FILE

logger = logging.getLogger(__name__)

ORDER_ID_REGEX = re.compile(r"^ORD-\d{4}$")

class OrderItem(BaseModel):
    product: str
    qty: int = Field(gt=0)

class OrderSchema(BaseModel):
    order_id: str = Field(pattern=r"^ORD-\d{4}$")
    customer_ref: str
    order_date: str
    status: str
    items: List[OrderItem]
    carrier: Optional[str] = None
    tracking_number: Optional[str] = None
    estimated_delivery: Optional[str] = None
    delivered_date: Optional[str] = None
    order_total: float = Field(ge=0)
    currency: str
    delivery_zone: str

    @field_validator('status')
    @classmethod
    def validate_status(cls, v: str) -> str:
        allowed = {"processing", "packed", "shipped", "delivered", "delayed", "cancelled", "return_requested"}
        if v.lower() not in allowed:
            raise ValueError(f"Invalid order status: {v}")
        return v.lower()

def get_order_by_id(order_id: str) -> Dict[str, Any]:
    # Normalize
    order_id = order_id.strip().upper()
    
    if not ORDER_ID_REGEX.match(order_id):
        logger.warning(f"Invalid order ID format attempted: {order_id}")
        return {"status": "invalid_id", "message": "Invalid Order ID format. Expected ORD-XXXX."}
    
    try:
        with open(ORDERS_FILE, "r", encoding="utf-8") as f:
            orders_raw = json.load(f)
            
        for raw_order in orders_raw:
            if raw_order["order_id"] == order_id:
                try:
                    # Validate against schema
                    validated_order = OrderSchema(**raw_order)
                    logger.info(f"Order {order_id} retrieved and validated successfully.")
                    return {
                        "status": "success",
                        "data": validated_order.model_dump()
                    }
                except ValidationError as ve:
                    logger.error(f"Data integrity error for order {order_id}: {ve}")
                    return {"status": "error", "message": "Order data integrity check failed."}
        
        logger.info(f"Order {order_id} not found in database.")
        return {"status": "not_found", "message": f"Order {order_id} not found."}
        
    except FileNotFoundError:
        logger.error(f"Order database file not found at {ORDERS_FILE}")
        return {"status": "error", "message": "Order database not found."}
    except Exception as e:
        logger.error(f"Unexpected error retrieving order {order_id}: {e}")
        return {"status": "error", "message": "An unexpected error occurred."}
