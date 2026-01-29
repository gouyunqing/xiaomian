"""
小面一下 - 钱包模型
"""
from datetime import datetime
from enum import Enum
from sqlalchemy import Column, Integer, String, DateTime, Enum as SQLEnum, ForeignKey, Text
from sqlalchemy.orm import relationship

from app.core.database import Base


class TransactionType(str, Enum):
    """交易类型"""
    ORIGINAL_REWARD = "original_reward"  # 原题奖励
    WITHDRAW = "withdraw"  # 提现
    WITHDRAW_REFUND = "withdraw_refund"  # 提现退款


class TransactionStatus(str, Enum):
    """交易状态"""
    PENDING = "pending"  # 待处理
    SUCCESS = "success"  # 成功
    FAILED = "failed"  # 失败


class WithdrawMethod(str, Enum):
    """提现方式"""
    WECHAT = "wechat"  # 微信
    ALIPAY = "alipay"  # 支付宝


class Wallet(Base):
    """钱包表"""
    __tablename__ = "wallets"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 余额 (单位: 分)
    balance = Column(Integer, default=0, comment="可用余额(分)")
    frozen_balance = Column(Integer, default=0, comment="冻结余额(分)")
    total_earned = Column(Integer, default=0, comment="累计收益(分)")
    total_withdrawn = Column(Integer, default=0, comment="累计提现(分)")
    
    # 外键
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 关联关系
    user = relationship("User", back_populates="wallet")
    transactions = relationship("Transaction", back_populates="wallet")
    
    def __repr__(self):
        return f"<Wallet(user_id={self.user_id}, balance={self.balance})>"
    
    def add_reward(self, amount: int) -> bool:
        """添加奖励"""
        if amount <= 0:
            return False
        self.balance += amount
        self.total_earned += amount
        return True
    
    def can_withdraw(self, amount: int) -> bool:
        """检查是否可以提现"""
        from app.core.config import settings
        return (
            amount >= settings.WITHDRAW_MIN_AMOUNT and
            amount <= self.balance
        )
    
    def freeze_for_withdraw(self, amount: int) -> bool:
        """冻结提现金额"""
        if not self.can_withdraw(amount):
            return False
        self.balance -= amount
        self.frozen_balance += amount
        return True
    
    def complete_withdraw(self, amount: int) -> bool:
        """完成提现"""
        if self.frozen_balance < amount:
            return False
        self.frozen_balance -= amount
        self.total_withdrawn += amount
        return True
    
    def cancel_withdraw(self, amount: int) -> bool:
        """取消提现,解冻金额"""
        if self.frozen_balance < amount:
            return False
        self.frozen_balance -= amount
        self.balance += amount
        return True


class Transaction(Base):
    """交易记录表"""
    __tablename__ = "transactions"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 交易信息
    type = Column(SQLEnum(TransactionType), nullable=False, comment="交易类型")
    amount = Column(Integer, nullable=False, comment="金额(分)")
    status = Column(SQLEnum(TransactionStatus), default=TransactionStatus.PENDING, comment="状态")
    
    # 交易详情
    description = Column(String(200), nullable=True, comment="描述")
    related_id = Column(Integer, nullable=True, comment="关联ID(如题目ID)")
    
    # 提现相关
    withdraw_method = Column(SQLEnum(WithdrawMethod), nullable=True, comment="提现方式")
    withdraw_account = Column(String(100), nullable=True, comment="提现账户")
    
    # 外部交易号
    external_order_no = Column(String(100), nullable=True, comment="外部订单号")
    
    # 备注
    remark = Column(Text, nullable=True, comment="备注")
    
    # 外键
    wallet_id = Column(Integer, ForeignKey("wallets.id"), nullable=False)
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, comment="更新时间")
    completed_at = Column(DateTime, nullable=True, comment="完成时间")
    
    # 关联关系
    wallet = relationship("Wallet", back_populates="transactions")
    
    def __repr__(self):
        return f"<Transaction(id={self.id}, type={self.type}, amount={self.amount})>"


class OriginalClick(Base):
    """原题点击记录表"""
    __tablename__ = "original_clicks"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 奖励金额 (单位: 分)
    reward_amount = Column(Integer, default=0, comment="奖励金额(分)")
    
    # 外键
    question_id = Column(Integer, ForeignKey("questions.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)  # 点击者
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # 关联关系
    question = relationship("Question", back_populates="original_clicks")
    user = relationship("User", back_populates="original_clicks")
    
    # 唯一约束: 每个用户对每道题只能点击一次
    __table_args__ = (
        ("uq_question_user_click", "question_id", "user_id"),
    )
    
    def __repr__(self):
        return f"<OriginalClick(question_id={self.question_id}, user_id={self.user_id})>"
