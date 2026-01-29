"""
小面一下 - 答案/评论 API
"""
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

router = APIRouter()


@router.get("/question/{question_id}")
async def get_question_answers(
    question_id: int,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    sort: str = Query("hot", regex="^(hot|latest)$"),
    db: AsyncSession = Depends(get_db),
):
    """获取题目的答案列表"""
    # TODO: 实现获取答案列表
    pass


@router.post("/question/{question_id}")
async def create_answer(
    question_id: int,
    db: AsyncSession = Depends(get_db),
):
    """发布答案/评论"""
    # TODO: 实现发布答案
    pass


@router.put("/{answer_id}")
async def update_answer(
    answer_id: int,
    db: AsyncSession = Depends(get_db),
):
    """更新答案"""
    # TODO: 实现更新答案
    pass


@router.delete("/{answer_id}")
async def delete_answer(
    answer_id: int,
    db: AsyncSession = Depends(get_db),
):
    """删除答案"""
    # TODO: 实现删除答案
    pass


@router.post("/{answer_id}/vote")
async def vote_answer(
    answer_id: int,
    db: AsyncSession = Depends(get_db),
):
    """对答案投票(点赞/踩)"""
    # TODO: 实现投票
    pass


@router.delete("/{answer_id}/vote")
async def cancel_vote(
    answer_id: int,
    db: AsyncSession = Depends(get_db),
):
    """取消投票"""
    # TODO: 实现取消投票
    pass
