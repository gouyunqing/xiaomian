"""
小面一下 - 钱包 API
"""
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

router = APIRouter()


@router.get("/")
async def get_wallet(
    db: AsyncSession = Depends(get_db),
):
    """获取钱包信息"""
    # TODO: 实现获取钱包
    pass


@router.get("/transactions")
async def get_transactions(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    type: str = None,
    db: AsyncSession = Depends(get_db),
):
    """获取交易记录"""
    # TODO: 实现获取交易记录
    pass


@router.post("/withdraw")
async def request_withdraw(
    db: AsyncSession = Depends(get_db),
):
    """申请提现"""
    # TODO: 实现申请提现
    pass


@router.get("/withdraw/{withdraw_id}")
async def get_withdraw_status(
    withdraw_id: int,
    db: AsyncSession = Depends(get_db),
):
    """查询提现状态"""
    # TODO: 实现查询提现状态
    pass
