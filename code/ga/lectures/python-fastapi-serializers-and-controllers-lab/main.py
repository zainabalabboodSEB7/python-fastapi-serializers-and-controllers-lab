from fastapi import FastAPI
from controllers.teas import router as TeasRouter
from controllers.comments import router as comments_router

app = FastAPI()

app.include_router(TeasRouter, prefix="/api")
app.include_router(comments_router)

@app.get('/')
def home():
    # Hello world function
    return {'message': 'Hello World!'}