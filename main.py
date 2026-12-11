from fastapi import FastAPI

from routes.employee import router as employee_router
from routes.auth_router import auth_router

from fastapi.middleware.cors import CORSMiddleware


from config.settings import APP_NAME, APP_VERSION, APP_DESCRIPTION
from routes.external_api_routes import router as external_api_router


app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description=APP_DESCRIPTION
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Employee Management System API is running"
    }


app.include_router(employee_router,  prefix="/api/v1")
app.include_router(auth_router, prefix="/api/v1")
app.include_router(external_api_router, prefix="/api/v1")


