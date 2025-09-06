from fastapi import FastAPI, Request
from TodoApp import models
from TodoApp.database import engine
from TodoApp.routers import auth, todos,admin,users
import uvicorn
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse


app = FastAPI()

models.Base.metadata.create_all(bind=engine)

templates = Jinja2Templates(directory='TodoApp/templates')

app.mount('/static',StaticFiles(directory='TodoApp/static'),name='static')

@app.get("/home")
def test(request: Request):
    return templates.TemplateResponse("home.html",{'request':request})


@app.get('/healthy')
def health_check():
    return {'status' : 'Healthy'}

app.include_router(auth.router)
app.include_router(todos.router)
app.include_router(admin.router)
app.include_router(users.router)


'''if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
'''
