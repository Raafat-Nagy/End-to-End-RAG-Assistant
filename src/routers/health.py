from fastapi import APIRouter
from fastapi.responses import HTMLResponse

from ..config import settings

router = APIRouter(tags=["Root"])


@router.get("/", response_class=HTMLResponse)
async def root():
    html = f"""
    <html>
        <head>
            <title>{settings.APP_NAME} v{settings.APP_VERSION}</title>
        </head>
        <body style="display:flex; flex-direction:column; justify-content:center; align-items:center; font-family:Arial, sans-serif; height:100vh;">
            <h1>APP: {settings.APP_NAME} v{settings.APP_VERSION}</h1>
            <p>DESCRIPTION: {settings.APP_DESCRIPTION}</p>
            <h2>
                Welcome! Start Exploring The <a href="/docs">API Docs</a>.
            </h2>
        </body>
    </html>
    """
    return HTMLResponse(content=html)
