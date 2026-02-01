from fastapi import APIRouter
from app.api.routes import tweets, user, media, feed
from app.api.endpoints import likes, follow

api_router = APIRouter(prefix="/api")

api_router.include_router(user.router)
api_router.include_router(tweets.router)
api_router.include_router(media.router)
api_router.include_router(feed.router)
api_router.include_router(likes.router)
api_router.include_router(follow.router)