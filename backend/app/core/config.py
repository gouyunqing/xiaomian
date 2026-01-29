"""
小面一下 - 核心配置
"""
from typing import List
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """应用配置"""
    
    # 应用基础配置
    APP_NAME: str = "小面一下"
    APP_ENV: str = "development"
    DEBUG: bool = True
    API_V1_PREFIX: str = "/api/v1"
    
    # 数据库配置
    DATABASE_URL: str
    DATABASE_POOL_SIZE: int = 10
    DATABASE_MAX_OVERFLOW: int = 20
    
    # Redis 配置
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # JWT 配置
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # 跨域配置
    CORS_ORIGINS: List[str] = ["http://localhost:5173"]
    
    # 微信登录配置
    WECHAT_APP_ID: str = ""
    WECHAT_APP_SECRET: str = ""
    
    # 短信服务配置
    SMS_ACCESS_KEY_ID: str = ""
    SMS_ACCESS_KEY_SECRET: str = ""
    SMS_SIGN_NAME: str = "小面一下"
    SMS_TEMPLATE_CODE: str = ""
    
    # 支付宝配置
    ALIPAY_APP_ID: str = ""
    ALIPAY_PRIVATE_KEY_PATH: str = ""
    ALIPAY_PUBLIC_KEY_PATH: str = ""
    ALIPAY_NOTIFY_URL: str = ""
    
    # 微信支付配置
    WECHAT_PAY_APP_ID: str = ""
    WECHAT_PAY_MCH_ID: str = ""
    WECHAT_PAY_API_KEY: str = ""
    WECHAT_PAY_CERT_PATH: str = ""
    WECHAT_PAY_KEY_PATH: str = ""
    WECHAT_PAY_NOTIFY_URL: str = ""
    
    # 订阅价格配置 (单位: 分)
    SUBSCRIPTION_PRICE_MONTHLY: int = 3000
    SUBSCRIPTION_PRICE_QUARTERLY: int = 7500
    SUBSCRIPTION_PRICE_SEMI_ANNUAL: int = 13500
    SUBSCRIPTION_PRICE_ANNUAL: int = 24000
    
    # 原题奖励配置 (单位: 分)
    ORIGINAL_CLICK_REWARD: int = 50  # 0.5元
    ORIGINAL_CLICK_MAX_REWARD: int = 500  # 5元
    
    # 提现配置 (单位: 分)
    WITHDRAW_MIN_AMOUNT: int = 1000  # 10元
    WITHDRAW_FEE_RATE: float = 0  # 无手续费
    
    # 用户等级经验值配置
    EXP_PER_QUESTION: int = 10
    EXP_PER_ORIGINAL_CLICK: int = 5
    EXP_PER_ANSWER_UPVOTE: int = 2
    
    # 免费用户每日题目额度
    FREE_DAILY_QUESTION_LIMIT: int = 3
    
    # 文件上传配置
    UPLOAD_MAX_SIZE: int = 10485760  # 10MB
    UPLOAD_ALLOWED_EXTENSIONS: List[str] = ["jpg", "jpeg", "png", "gif"]
    
    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """获取配置单例"""
    return Settings()


settings = get_settings()
