from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import PlainTextResponse, HTMLResponse
from uvicorn.middleware.proxy_headers import ProxyHeadersMiddleware
from sqladmin import Admin
from sqladmin.authentication import AuthenticationBackend
from starlette.requests import Request
from starlette.responses import RedirectResponse

from app.api.api_v1.api import api_router
from app.api.client import router as client_router
from app.core.config import settings
from app.core.db import engine
from app.admin.views import (
    UserAdmin, ComponentAdmin, QuestionBankAdmin,
    UpdaterServerAdmin, UpdaterInfoAdmin, SystemConfigAdmin, BadgeAdmin,
    AnnouncementAdmin, ThanksAdmin, BanListAdmin, OnlineUserAdmin, CustomMapAdmin
)

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    description="RF-Client Game Client API Server"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Proxy Headers (For HTTPS behind proxy)
app.add_middleware(ProxyHeadersMiddleware, trusted_hosts=["*"])

# Static Files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Router
app.include_router(api_router, prefix=settings.API_V1_STR)
app.include_router(client_router, prefix="/Client", tags=["Client"])

# Admin Auth


class AdminAuth(AuthenticationBackend):
    async def login(self, request: Request) -> bool:
        form = await request.form()
        username = form.get("username")
        password = form.get("password")

        # Simple check against config
        if username == settings.ADMIN_USERNAME and password == settings.ADMIN_PASSWORD:
            request.session.update({"token": "admin_token"})
            return True
        return False

    async def logout(self, request: Request) -> bool:
        request.session.clear()
        return True

    async def authenticate(self, request: Request) -> bool:
        token = request.session.get("token")
        return bool(token)


authentication_backend = AdminAuth(secret_key=settings.SECRET_KEY)
admin = Admin(app=app, engine=engine,
              authentication_backend=authentication_backend, title="RF-Client Admin")

# Add Views
admin.add_view(UserAdmin)
admin.add_view(ComponentAdmin)
admin.add_view(QuestionBankAdmin)
admin.add_view(UpdaterServerAdmin)
admin.add_view(UpdaterInfoAdmin)
admin.add_view(SystemConfigAdmin)
admin.add_view(BadgeAdmin)
admin.add_view(AnnouncementAdmin)
admin.add_view(ThanksAdmin)
admin.add_view(BanListAdmin)
admin.add_view(OnlineUserAdmin)
admin.add_view(CustomMapAdmin)


@app.get("/", response_class=HTMLResponse)
async def root():
    # return {"message": "Welcome to RF-Client API Server"}
    html = """
    """
    return html


@app.get("/health")
async def health_check():
    return {"status": "ok"}
