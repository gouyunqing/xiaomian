"""
小面一下 - 订阅 API
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

router = APIRouter()


@router.get("/")
async def get_subscription(
    db: AsyncSession = Depends(get_db),
):
    """获取当前订阅状态"""
    # TODO: 实现获取订阅状态
    pass


@router.get("/plans")
async def get_plans():
    """获取订阅套餐列表"""
    # TODO: 实现获取套餐列表
    pass


@router.post("/create-order")
async def create_order(
    db: AsyncSession = Depends(get_db),
):
    """创建订阅订单"""
    # TODO: 实现创建订单
    pass


@router.get("/order/{order_no}")
async def get_order_status(
    order_no: str,
    db: AsyncSession = Depends(get_db),
):
    """查询订单状态"""
    # TODO: 实现查询订单
    pass


@router.post("/alipay/notify")
async def alipay_notify(
    db: AsyncSession = Depends(get_db),
):
    """支付宝支付回调"""
    # TODO: 实现支付宝回调
    pass


@router.post("/wechat/notify")
async def wechat_notify(
    db: AsyncSession = Depends(get_db),
):
    """微信支付回调"""
    # TODO: 实现微信支付回调
    pass
