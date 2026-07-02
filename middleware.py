import logging

import httpx
from fastapi import Header, HTTPException, Depends

from core.config import INTERNAL_API_KEY, LARAVEL_VALIDATE_URL

logger = logging.getLogger(__name__)


# ─────────────────────────────────────────────────────────────
# verify_api_key
# ─────────────────────────────────────────────────────────────
# مستخدم في الـ routes اللي بتتنادى من Laravel فقط:
#   - POST /upload-image
#   - POST /students/{student_code}/image
#   - POST /start-session
#   - DELETE /students/{student_code}
#
# Laravel (عن طريق AIService) بيبعت دايماً الهيدر:
#   X-API-KEY: <INTERNAL_API_KEY>
# ─────────────────────────────────────────────────────────────
async def verify_api_key(x_api_key: str = Header(None, alias="X-API-KEY")):
    if not x_api_key:
        raise HTTPException(status_code=401, detail="Missing API key")

    if x_api_key != INTERNAL_API_KEY:
        logger.warning("Invalid API key attempt")
        raise HTTPException(status_code=401, detail="Invalid API key")

    return True


# ─────────────────────────────────────────────────────────────
# verify_token
# ─────────────────────────────────────────────────────────────
# مستخدم في الـ routes اللي بتتنادى مباشرة من الفرونت إند
# (المحاضر) زي WebSocket والـ sync endpoints.
#
# هنا مش بنفك تشفير التوكن محلياً (مفيش JWT)، إحنا بس بنبعته
# لـ Laravel على GET /api/me ولو رجع 200 يبقى التوكين صالح،
# وبيرجع بيانات المستخدم (user) بما فيها role.
# ─────────────────────────────────────────────────────────────
async def verify_token(authorization: str = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")

    token = authorization.split(" ", 1)[1]

    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.get(
                LARAVEL_VALIDATE_URL,
                headers={"Authorization": f"Bearer {token}"},
            )
    except httpx.RequestError as e:
        logger.error(f"Laravel unreachable while verifying token: {str(e)}")
        raise HTTPException(status_code=502, detail="Auth server unreachable")

    if response.status_code != 200:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    user = response.json()

    # في حالة GET /api/me برجع الـ user مباشرة من Laravel،
    # لو الشكل عندك { "user": {...} } بدّل السطر اللي تحت لـ:
    # return user.get("user", user)
    return user
