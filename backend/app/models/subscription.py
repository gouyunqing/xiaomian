"""
小面一下 - 订阅模型
"""
from datetime import datetime, timedelta
from enum import Enum
from sqlalchemy import Column, Integer, String, DateTime, Enum as SQLEnum, ForeignKey, Boolean
from sqlalchemy.orm import relationship

from app.core.database import Base


class SubscriptionPlan(str, Enum):
    """订阅套餐"""
    MONTHLY = "monthly"  # 月卡
    QUARTERLY = "quarterly"  # 季卡
    SEMI_ANNUAL = "semi_annual"  # 半年卡
    ANNUAL = "annual"  # 年卡


class SubscriptionStatus(str, Enum):
    """订阅状态"""
    ACTIVE = "active"  # 有效
    EXPIRED = "expired"  # 已过期
    CANCELLED = "cancelled"  # 已取消


class PaymentMethod(str, Enum):
    """支付方式"""
    WECHAT = "wechat"  # 微信支付
    ALIPAY = "alipay"  # 支付宝


class PaymentStatus(str, Enum):
    """支付状态"""
    PENDING = "pending"  # 待支付
    SUCCESS = "success"  # 支付成功
    FAILED = "failed"  # 支付失败
    REFUNDED = "refunded"  # 已退款


# 套餐时长配置 (天)
PLAN_DURATION = {
    SubscriptionPlan.MONTHLY: 30,
    SubscriptionPlan.QUARTERLY: 90,
    SubscriptionPlan.SEMI_ANNUAL: 180,
    SubscriptionPlan.ANNUAL: 365,
}


class Subscription(Base):
    """订阅表"""
    __tablename__ = "subscriptions"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 订阅信息
    plan = Column(SQLEnum(SubscriptionPlan), nullable=False, comment="订阅套餐")
    status = Column(SQLEnum(SubscriptionStatus), default=SubscriptionStatus.ACTIVE, comment="状态")
    
    # 时间
    start_date = Column(DateTime, nullable=False, comment="开始时间")
    end_date = Column(DateTime, nullable=False, comment="结束时间")
    
    # 自动续费
    auto_renew = Column(Boolean, default=False, comment="是否自动续费")
    
    # 外键
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 关联关系
    user = relationship("User", back_populates="subscription")
    payments = relationship("Payment", back_populates="subscription")
    
    def __repr__(self):
        return f"<Subscription(user_id={self.user_id}, plan={self.plan}, status={self.status})>"
    
    def is_active(self) -> bool:
        """检查订阅是否有效"""
        return (
            self.status == SubscriptionStatus.ACTIVE and
            self.end_date > datetime.utcnow()
        )
    
    def extend(self, plan: SubscriptionPlan):
        """延长订阅"""
        duration = PLAN_DURATION[plan]
        if self.is_active():
            # 如果当前订阅有效,在原结束时间基础上延长
            self.end_date += timedelta(days=duration)
        else:
            # 如果已过期,从现在开始计算
            self.start_date = datetime.utcnow()
            self.end_date = datetime.utcnow() + timedelta(days=duration)
            self.status = SubscriptionStatus.ACTIVE
        self.plan = plan


class Payment(Base):
    """支付记录表"""
    __tablename__ = "payments"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 订单信息
    order_no = Column(String(50), unique=True, nullable=False, comment="订单号")
    amount = Column(Integer, nullable=False, comment="金额(分)")
    
    # 支付信息
    method = Column(SQLEnum(PaymentMethod), nullable=False, comment="支付方式")
    status = Column(SQLEnum(PaymentStatus), default=PaymentStatus.PENDING, comment="支付状态")
    
    # 套餐信息
    plan = Column(SQLEnum(SubscriptionPlan), nullable=False, comment="购买的套餐")
    
    # 第三方支付信息
    external_order_no = Column(String(100), nullable=True, comment="第三方订单号")
    
    # 外键
    subscription_id = Column(Integer, ForeignKey("subscriptions.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow)
    paid_at = Column(DateTime, nullable=True, comment="支付时间")
    
    # 关联关系
    subscription = relationship("Subscription", back_populates="payments")
    
    def __repr__(self):
        return f"<Payment(order_no={self.order_no}, amount={self.amount}, status={self.status})>"
