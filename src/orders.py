import json
import re
from pathlib import Path
from typing import Optional, Dict, Any
from .config import ORDERS_FILE

ORDER_ID_REGEX = re.compile(r"^ORD-\d{4}$")

def get_order_by_id(order_id: str) -> Dict[str, Any]:
    # Normalize
    order_id = order_id.strip().upper()
    
    if not ORDER_ID_REGEX.match(order_id):
        return {"status": "invalid_id", "message": "Invalid Order ID format. Expected ORD-XXXX."}
    
    try:
        with open(ORDERS_FILE, "r", encoding="utf-8") as f:
            orders = json.load(f)
            
        for order in orders:
            if order["order_id"] == order_id:
                # Return only fields in the data dictionary
                return {
                    "status": "success",
                    "data": {
                        "order_id": order["order_id"],
                        "customer_ref": order["customer_ref"],
                        "order_date": order["order_date"],
                        "status": order["status"],
                        "items": order["items"],
                        "carrier": order.get("carrier"),
                        "tracking_number": order.get("tracking_number"),
                        "estimated_delivery": order.get("estimated_delivery"),
                        "delivered_date": order.get("delivered_date"),
                        "order_total": order["order_total"],
                        "currency": order["currency"],
                        "delivery_zone": order["delivery_zone"]
                    }
                }
        
        return {"status": "not_found", "message": f"Order {order_id} not found."}
        
    except FileNotFoundError:
        return {"status": "error", "message": "Order database not found."}
    except Exception as e:
        return {"status": "error", "message": str(e)}
