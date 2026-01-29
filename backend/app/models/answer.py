"""
小面一下 - 答案/评论模型
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Boolean, UniqueConstraint
from sqlalchemy.orm import relationship

from app.core.database import Base


class Answer(Base):
    """答案/评论表"""
    __tablename__ = "answers"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 内容
    content = Column(Text, nullable=False, comment="答案内容")
    
    # 统计
    upvotes = Column(Integer, default=0, comment="点赞数")
    downvotes = Column(Integer, default=0, comment="点踩数")
    
    # 状态
    is_active = Column(Boolean, default=True, comment="是否有效")
    
    # 外键
    question_id = Column(Integer, ForeignKey("questions.id"), nullable=False)
    author_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, comment="更新时间")
    
    # 关联关系
    question = relationship("Question", back_populates="answers")
    author = relationship("User", back_populates="answers")
    votes = relationship("AnswerVote", back_populates="answer")
    
    def __repr__(self):
        return f"<Answer(id={self.id}, question_id={self.question_id})>"


class AnswerVote(Base):
    """答案投票表"""
    __tablename__ = "answer_votes"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 投票类型: 1=点赞, -1=点踩
    vote_type = Column(Integer, nullable=False, comment="投票类型(1=赞,-1=踩)")
    
    # 外键
    answer_id = Column(Integer, ForeignKey("answers.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # 关联关系
    answer = relationship("Answer", back_populates="votes")
    
    # 唯一约束: 每个用户对每个答案只能投一次票
    __table_args__ = (
        UniqueConstraint("answer_id", "user_id", name="uq_answer_user_vote"),
    )
    
    def __repr__(self):
        return f"<AnswerVote(answer_id={self.answer_id}, user_id={self.user_id}, type={self.vote_type})>"
