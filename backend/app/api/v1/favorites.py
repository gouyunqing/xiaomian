"""
小面一下 - 收藏 API
"""
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

router = APIRouter()


@router.get("/")
async def get_favorites(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
):
    """获取收藏列表"""
    # TODO: 实现获取收藏列表
    pass


@router.post("/{question_id}")
async def add_favorite(
    question_id: int,
    db: AsyncSession = Depends(get_db),
):
    """添加收藏"""
    # TODO: 实现添加收藏
    pass


@router.delete("/{question_id}")
async def remove_favorite(
    question_id: int,
    db: AsyncSession = Depends(get_db),
):
    """取消收藏"""
    # TODO: 实现取消收藏
    pass


@router.get("/{question_id}/status")
async def check_favorite_status(
    question_id: int,
    db: AsyncSession = Depends(get_db),
):
    """检查收藏状态"""
    # TODO: 实现检查收藏状态
    pass
