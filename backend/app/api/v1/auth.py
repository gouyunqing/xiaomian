"""
小面一下 - 认证 API
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

router = APIRouter()


@router.post("/register/phone")
async def register_by_phone(
    db: AsyncSession = Depends(get_db),
):
    """手机号注册"""
    # TODO: 实现手机号注册
    pass


@router.post("/register/email")
async def register_by_email(
    db: AsyncSession = Depends(get_db),
):
    """邮箱注册"""
    # TODO: 实现邮箱注册
    pass


@router.post("/login/phone")
async def login_by_phone(
    db: AsyncSession = Depends(get_db),
):
    """手机号登录"""
    # TODO: 实现手机号登录
    pass


@router.post("/login/email")
async def login_by_email(
    db: AsyncSession = Depends(get_db),
):
    """邮箱登录"""
    # TODO: 实现邮箱登录
    pass


@router.post("/login/wechat")
async def login_by_wechat(
    db: AsyncSession = Depends(get_db),
):
    """微信登录"""
    # TODO: 实现微信登录
    pass


@router.post("/send-code")
async def send_verification_code(
    db: AsyncSession = Depends(get_db),
):
    """发送验证码"""
    # TODO: 实现发送验证码
    pass


@router.post("/refresh-token")
async def refresh_token(
    db: AsyncSession = Depends(get_db),
):
    """刷新令牌"""
    # TODO: 实现刷新令牌
    pass


@router.post("/logout")
async def logout():
    """登出"""
    # TODO: 实现登出
    pass
