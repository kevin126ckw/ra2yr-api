from fastapi import APIRouter

from app.api.api_v1.endpoints import user, component, question, updater, system, anno, thanks, custom_map, tunnels, version

api_router = APIRouter()
api_router.include_router(user.router, prefix="/user", tags=["User"])
api_router.include_router(component.router, prefix="/component", tags=["Component"])
api_router.include_router(question.router, prefix="/questionBank", tags=["QuestionBank"])
api_router.include_router(custom_map.router, prefix="/custom_map", tags=["CustomMap"])
api_router.include_router(updater.router, tags=["Updater"]) # Paths start with /updaterServer and /updater
api_router.include_router(system.router, tags=["System"]) # Paths start with /dict and /flags
api_router.include_router(anno.router, prefix="/anno", tags=["Announcement"])
api_router.include_router(thanks.router, prefix="/thanks", tags=["Thanks"])
api_router.include_router(tunnels.router, prefix="/tunnels", tags=['Tunnels'])
api_router.include_router(version.router, prefix="/version", tags=["Version"])