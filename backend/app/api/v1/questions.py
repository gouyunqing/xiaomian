"""
小面一下 - 题目 API
"""
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, List

from app.core.database import get_db

router = APIRouter()


@router.get("/")
async def get_questions(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    type: Optional[str] = None,
    company_id: Optional[int] = None,
    position: Optional[str] = None,
    recruit_type: Optional[str] = None,
    round: Optional[str] = None,
    db: AsyncSession = Depends(get_db),
):
    """获取题目列表"""
    # TODO: 实现题目列表查询
    pass


@router.get("/hot")
async def get_hot_questions(
    limit: int = Query(10, ge=1, le=50),
    db: AsyncSession = Depends(get_db),
):
    """获取热门题目"""
    # TODO: 实现热门题目
    pass


@router.get("/latest")
async def get_latest_questions(
    limit: int = Query(10, ge=1, le=50),
    db: AsyncSession = Depends(get_db),
):
    """获取最新题目"""
    # TODO: 实现最新题目
    pass


@router.get("/search")
async def search_questions(
    keyword: str = Query(..., min_length=1),
    db: AsyncSession = Depends(get_db),
):
    """搜索题目"""
    # TODO: 实现题目搜索
    pass


@router.get("/companies")
async def get_companies(
    db: AsyncSession = Depends(get_db),
):
    """获取公司列表"""
    # TODO: 实现获取公司列表
    pass


@router.get("/tags")
async def get_tags(
    db: AsyncSession = Depends(get_db),
):
    """获取标签列表"""
    # TODO: 实现获取标签列表
    pass


@router.post("/bagu")
async def create_bagu_question(
    db: AsyncSession = Depends(get_db),
):
    """创建八股题"""
    # TODO: 实现创建八股题
    pass


@router.post("/leetcode")
async def create_leetcode_question(
    db: AsyncSession = Depends(get_db),
):
    """创建LeetCode题"""
    # TODO: 实现创建LeetCode题
    pass


@router.get("/{question_id}")
async def get_question_detail(
    question_id: int,
    db: AsyncSession = Depends(get_db),
):
    """获取题目详情"""
    # TODO: 实现获取题目详情
    pass


@router.post("/{question_id}/original-click")
async def click_original(
    question_id: int,
    db: AsyncSession = Depends(get_db),
):
    """点击「我遇到了原题」"""
    # TODO: 实现原题点击
    pass
