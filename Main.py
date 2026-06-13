from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome FastAPI"}

@app.get("/about")
def about():
    return {"message": "This is ecommerce"}

@app.get("/contact")
def contact():
    return {"contact": "Contact us on linkedin"}

@app.get("/privacy")
def privacy():
    return {"privacy": "copyright"}

@app.get("/products")
def products():
    return {"Products": "Biscuits, Chocolates"}

