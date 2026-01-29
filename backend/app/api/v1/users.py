"""
小面一下 - 用户 API
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

router = APIRouter()


@router.get("/me")
async def get_current_user(
    db: AsyncSession = Depends(get_db),
):
    """获取当前用户信息"""
    # TODO: 实现获取当前用户
    pass


@router.put("/me")
async def update_current_user(
    db: AsyncSession = Depends(get_db),
):
    """更新当前用户信息"""
    # TODO: 实现更新用户
    pass


@router.get("/me/questions")
async def get_my_questions(
    db: AsyncSession = Depends(get_db),
):
    """获取我上传的题目"""
    # TODO: 实现获取我的题目
    pass


@router.get("/me/answers")
async def get_my_answers(
    db: AsyncSession = Depends(get_db),
):
    """获取我的答案/评论"""
    # TODO: 实现获取我的答案
    pass


@router.get("/ranking")
async def get_user_ranking(
    db: AsyncSession = Depends(get_db),
):
    """获取用户等级排行榜"""
    # TODO: 实现用户排行榜
    pass


@router.get("/{user_id}")
async def get_user_profile(
    user_id: int,
    db: AsyncSession = Depends(get_db),
):
    """获取用户公开信息"""
    # TODO: 实现获取用户信息
    pass
