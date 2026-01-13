from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse

from app.routers import users, items, chat

#Setup FastAPI
app = FastAPI()

#Setting CORS (Cross Origin Resource Sharing) policy
# origins = ["*"] #Allow all origins (not recommended for Production)
# An "origin" is the combination of a web application's protocol (http or https), domain (myapp.com, localhost), and port (80, 443, 8080).
origins = ["http://localhost"] #Allow requests only from localhost

# Add the CORS middleware to the application
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],  # You can list specific methods like ["GET", "POST"] for more control
    allow_headers=["*"],  # You can list specific headers here as well
)

#Global custom Exception Handler
# All exceptions raised in the routers get handled here
@app.exception_handler(HTTPException)
async def custom_http_exception_handler(request: Request, exception: HTTPException):
    return JSONResponse(
        status_code=exception.status_code,
        content={"message": f"Something happened while handling your request: {exception.detail}"}

    )

#Import routers
app.include_router(users.router)
app.include_router(items.router)
app.include_router(chat.router)

#Main Endpoint
@app.get(path="/")
async def sample_endpoint():
    return {"message": "Hello FastAPI!"}
