import sys

def validate_order_params(symbol, side, order_type, quantity, price=None):
    errors = []
    if side.upper() not in ["BUY", "SELL"]:
        errors.append(f"Invalid side: {side}")
    if order_type.upper() not in ["MARKET", "LIMIT"]:
        errors.append(f"Invalid type: {order_type}")
    if quantity <= 0:
        errors.append("Quantity must be > 0")
    if order_type.upper() == "LIMIT" and (not price or price <= 0):
        errors.append("Price is required for LIMIT orders")
    
    if errors:
        print(f"❌ Validation Failed: {', '.join(errors)}")
        sys.exit(1)