from fastapi import APIRouter
from fastapi.responses import PlainTextResponse

router = APIRouter()

@router.get("v1/config.ini", response_class=PlainTextResponse)
async def config():
    return """
    verify=true
    """
@router.get("/v1/auth-delta-1.ini", response_class=PlainTextResponse)
async def auth_delta_1():
    return """
    sver=1.5.3.0
    fver=1.5.3.0
    """

@router.get("/v1/auth-lambda-1.ini", response_class=PlainTextResponse)
async def auth_lambda_1():
    return """
    sver=1.5.3.0
    fver=1.5.3.0
    """