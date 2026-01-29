"""
小面一下 - 收藏模型
"""
from datetime import datetime
from sqlalchemy import Column, Integer, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship

from app.core.database import Base


class Favorite(Base):
    """收藏表"""
    __tablename__ = "favorites"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 外键
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    question_id = Column(Integer, ForeignKey("questions.id"), nullable=False)
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # 关联关系
    user = relationship("User", back_populates="favorites")
    question = relationship("Question", back_populates="favorites")
    
    # 唯一约束: 每个用户对每道题只能收藏一次
    __table_args__ = (
        UniqueConstraint("user_id", "question_id", name="uq_user_question_favorite"),
    )
    
    def __repr__(self):
        return f"<Favorite(user_id={self.user_id}, question_id={self.question_id})>"
