"""
小面一下 - 用户模型
"""
from datetime import datetime
from enum import Enum
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum as SQLEnum, Text
from sqlalchemy.orm import relationship

from app.core.database import Base


class UserRole(str, Enum):
    """用户角色"""
    USER = "user"
    ADMIN = "admin"


class User(Base):
    """用户表"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 基本信息
    nickname = Column(String(50), nullable=False, comment="昵称")
    avatar = Column(String(500), nullable=True, comment="头像URL")
    
    # 登录凭证
    phone = Column(String(20), unique=True, nullable=True, index=True, comment="手机号")
    email = Column(String(100), unique=True, nullable=True, index=True, comment="邮箱")
    password_hash = Column(String(128), nullable=True, comment="密码哈希")
    wechat_openid = Column(String(100), unique=True, nullable=True, index=True, comment="微信OpenID")
    wechat_unionid = Column(String(100), unique=True, nullable=True, index=True, comment="微信UnionID")
    
    # 用户状态
    role = Column(SQLEnum(UserRole), default=UserRole.USER, comment="用户角色")
    is_active = Column(Boolean, default=True, comment="是否激活")
    is_verified = Column(Boolean, default=False, comment="是否已验证")
    
    # 等级系统
    level = Column(Integer, default=1, comment="用户等级")
    exp = Column(Integer, default=0, comment="经验值")
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, comment="更新时间")
    last_login_at = Column(DateTime, nullable=True, comment="最后登录时间")
    
    # 关联关系
    questions = relationship("Question", back_populates="author")
    answers = relationship("Answer", back_populates="author")
    wallet = relationship("Wallet", back_populates="user", uselist=False)
    subscription = relationship("Subscription", back_populates="user", uselist=False)
    favorites = relationship("Favorite", back_populates="user")
    original_clicks = relationship("OriginalClick", back_populates="user")
    
    def __repr__(self):
        return f"<User(id={self.id}, nickname={self.nickname})>"
    
    def add_exp(self, amount: int):
        """增加经验值并计算等级"""
        self.exp += amount
        # 等级计算公式: level = 1 + exp // 100
        self.level = 1 + self.exp // 100
