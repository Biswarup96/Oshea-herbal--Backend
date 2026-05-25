from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import routes
from routes import auth, admin, credential

app = FastAPI(title="FastAPI Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 🔗 REGISTER ROUTES
app.include_router(auth.router)
app.include_router(admin.router, prefix="/api/admin", tags=["Admin"])
app.include_router(credential.router, prefix="/api/credential", tags=["Credential"])