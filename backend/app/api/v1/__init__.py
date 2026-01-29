"""
小面一下 - API 路由
"""
from fastapi import APIRouter

from app.api.v1 import auth, users, questions, answers, wallet, subscription, favorites

api_router = APIRouter()

# 注册各模块路由
api_router.include_router(auth.router, prefix="/auth", tags=["认证"])
api_router.include_router(users.router, prefix="/users", tags=["用户"])
api_router.include_router(questions.router, prefix="/questions", tags=["题目"])
api_router.include_router(answers.router, prefix="/answers", tags=["答案"])
api_router.include_router(wallet.router, prefix="/wallet", tags=["钱包"])
api_router.include_router(subscription.router, prefix="/subscription", tags=["订阅"])
api_router.include_router(favorites.router, prefix="/favorites", tags=["收藏"])
