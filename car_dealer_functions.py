# Simple in-memory storage
ORDERS_DB = {"orders": {}, "next_id": 1}
CARS_DB = {
    "civic": {"make": "Honda", "model": "Civic", "price": 23950.00,
              "description": "Reliable and fuel-efficient compact car, perfect for city driving", "inventory": 5},
    "accord": {"make": "Honda", "model": "Accord", "price": 28500.00,
               "description": "Comfortable midsize sedan with advanced safety features", "inventory": 3},
    "camry": {"make": "Toyota", "model": "Camry", "price": 27200.00,
              "description": "Best-selling midsize car known for durability and smooth ride", "inventory": 8},
    "mustang": {"make": "Ford", "model": "Mustang", "price": 32500.00,
                "description": "Iconic American muscle car with powerful performance", "inventory": 2},
    "f-150": {"make": "Ford", "model": "F-150", "price": 39000.00,
              "description": "Versatile and capable full-size pickup truck", "inventory": 10},
    "corolla": {"make": "Toyota", "model": "Corolla", "price": 22400.00,
                "description": "Practical and economical compact car with great resale value", "inventory": 6},
    "model_3": {"make": "Tesla", "model": "Model 3", "price": 40240.00,
                "description": "All-electric sedan featuring cutting-edge technology and autopilot", "inventory": 4},
    "wrangler": {"make": "Jeep", "model": "Wrangler", "price": 35900.00,
                 "description": "Rugged off-road SUV ready for any adventure", "inventory": 3},
    "tucson": {"make": "Hyundai", "model": "Tucson", "price": 27900.00,
               "description": "Stylish compact SUV with a spacious interior and modern tech", "inventory": 7},
    "outback": {"make": "Subaru", "model": "Outback", "price": 29800.00,
                "description": "All-wheel-drive crossover wagon ideal for outdoor enthusiasts", "inventory": 5}
}

def get_car_info(car_model):
    """Get car information by passing the model name."""
    car = CARS_DB.get(car_model.lower().replace(" ", "_"))
    
    # Simple fallback matching if exact match not found
    if not car:
        for key, value in CARS_DB.items():
            if car_model.lower() in value["model"].lower() or car_model.lower() in key:
                car = value
                break

    if car:
        return {
            "make": car["make"],
            "model": car["model"],
            "description": car["description"],
            "price": car["price"],
            "inventory": car["inventory"]
        }
    return {"error": f"Car model '{car_model}' not found"}

def place_order(customer_name, car_model):
    """Place an order for a vehicle."""
    car = CARS_DB.get(car_model.lower().replace(" ", "_"))
    
    # Fallback search
    if not car:
        for key, value in CARS_DB.items():
            if car_model.lower() in value["model"].lower() or car_model.lower() in key:
                car = value
                break

    if not car:
        return {"error": f"Car model '{car_model}' not found"}

    order_id = ORDERS_DB["next_id"]
    ORDERS_DB["next_id"] += 1

    order = {
        "id": order_id,
        "customer": customer_name,
        "car": f"{car['make']} {car['model']}",
        "total": car["price"],
        "status": "pending_finance_approval" # fitting status for dealership
    }
    ORDERS_DB["orders"][order_id] = order

    return {
        "order_id": order_id,
        "message": f"Order {order_id} placed for {customer_name}: {car['make']} {car['model']} for ${order['total']:,.2f}",
        "total": order['total']
    }

def lookup_order(order_id):
    """Look up an existing car order."""
    order = ORDERS_DB["orders"].get(int(order_id))
    if order:
        return {
            "order_id": order_id,
            "customer": order["customer"],
            "car": order["car"],
            "total": order["total"],
            "status": order["status"]
        }
    return {"error": f"Order {order_id} not found"}

# Function mapping dictionary
FUNCTION_MAP = {
    'get_car_info': get_car_info,
    'place_order': place_order,
    'lookup_order': lookup_order
}
