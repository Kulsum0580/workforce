from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi import FastAPI, Request, Form

app = FastAPI()

templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@app.get("/employees")
def employees(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="employees.html"
    )

@app.post("/employees")
def add_employee(name: str = Form(...), email: str = Form(...), age: int = Form(...)):
    return {"name": name, "email": email, "age": age}

