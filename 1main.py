from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def read_root():
    return {"Message": "Hello FastAPI "}
@app .get("/about")
def about():
    return {"Message": "This is a FastAPI application."}
@app.get("/privacy policy")
def privacy_policy():
    return {"Message": "This is the privacy policy of the FastAPI application."}
@app.get("/terms and conditions")
def terms_and_conditions():
    return {"Message": "These are the terms and conditions of the FastAPI application."}