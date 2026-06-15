from fastapi import FastAPI
app = FastAPI()
@app.get("/users/{user_id}")
def read_user(user_id: int):
    if user_id > 0:
        return {"user_id": user_id}
    return {"Message": "Invalid user ID."}

@app.get("/items/{item_id}")
def read_item(item_id: str):
    return {"item_id": item_id}
@app.get("/products/{product_id}")
def read_product(product_id: int):
    return {"product_id": product_id}
@app.get("/orders/{order_id}")
def read_order(order_id: int):
    return {"order_id": order_id}
@app.get("/categories/{category_id}")
def read_category(category_id: int):
    return {"category_id": category_id}
@app.get("/reviews/{review_id}")
def read_review(review_id: int):
    return {"review_id": review_id}
@app.get("/customers/{customer_id}")
def read_customer(customer_id: int):
    return {"customer_id": customer_id}
@app.get("/suppliers/{supplier_id}")
def read_supplier(supplier_id: int):
    return {"supplier_id": supplier_id}
@app.get("/employees/{employee_id}")
def read_employee(employee_id: int):
    return {"employee_id": employee_id}
