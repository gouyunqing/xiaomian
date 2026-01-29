"""
小面一下 - 题目模型
"""
from datetime import datetime
from enum import Enum
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum as SQLEnum, Text, ForeignKey, Table
from sqlalchemy.orm import relationship

from app.core.database import Base


class QuestionType(str, Enum):
    """题目类型"""
    BAGU = "bagu"  # 八股题
    LEETCODE = "leetcode"  # LeetCode题


class RecruitType(str, Enum):
    """招聘类型"""
    CAMPUS = "campus"  # 校招
    SOCIAL = "social"  # 社招


class InterviewRound(str, Enum):
    """面试轮次"""
    FIRST = "first"  # 一面
    SECOND = "second"  # 二面
    THIRD = "third"  # 三面
    HR = "hr"  # HR面
    OTHER = "other"  # 其他


class Position(str, Enum):
    """岗位类型"""
    FRONTEND = "frontend"  # 前端
    BACKEND = "backend"  # 后端
    ALGORITHM = "algorithm"  # 算法
    TEST = "test"  # 测试
    PRODUCT = "product"  # 产品
    DEVOPS = "devops"  # 运维
    DATA = "data"  # 数据
    OTHER = "other"  # 其他


class LeetCodeDifficulty(str, Enum):
    """LeetCode难度"""
    EASY = "easy"  # 简单
    MEDIUM = "medium"  # 中等
    HARD = "hard"  # 困难


# 题目-公司 多对多关联表
question_company = Table(
    "question_company",
    Base.metadata,
    Column("question_id", Integer, ForeignKey("questions.id"), primary_key=True),
    Column("company_id", Integer, ForeignKey("companies.id"), primary_key=True),
)

# 题目-标签 多对多关联表 (用于LeetCode题)
question_tag = Table(
    "question_tag",
    Base.metadata,
    Column("question_id", Integer, ForeignKey("questions.id"), primary_key=True),
    Column("tag_id", Integer, ForeignKey("tags.id"), primary_key=True),
)


class Company(Base):
    """公司表"""
    __tablename__ = "companies"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), unique=True, nullable=False, comment="公司名称")
    logo = Column(String(500), nullable=True, comment="公司Logo")
    priority = Column(Integer, default=0, comment="排序优先级")
    is_active = Column(Boolean, default=True, comment="是否启用")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    questions = relationship("Question", secondary=question_company, back_populates="companies")
    
    def __repr__(self):
        return f"<Company(id={self.id}, name={self.name})>"


class Tag(Base):
    """标签表 (用于LeetCode题)"""
    __tablename__ = "tags"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(50), unique=True, nullable=False, comment="标签名称")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    questions = relationship("Question", secondary=question_tag, back_populates="tags")
    
    def __repr__(self):
        return f"<Tag(id={self.id}, name={self.name})>"


class Question(Base):
    """题目表"""
    __tablename__ = "questions"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 基础信息
    type = Column(SQLEnum(QuestionType), nullable=False, comment="题目类型")
    content = Column(Text, nullable=False, comment="题目内容")
    answer = Column(Text, nullable=True, comment="上传者提供的答案")
    
    # 分类信息
    recruit_type = Column(SQLEnum(RecruitType), nullable=False, comment="招聘类型")
    position = Column(SQLEnum(Position), nullable=False, comment="岗位类型")
    round = Column(SQLEnum(InterviewRound), nullable=False, comment="面试轮次")
    interview_year = Column(Integer, nullable=False, comment="面试年份")
    interview_month = Column(Integer, nullable=False, comment="面试月份")
    
    # LeetCode 专属字段
    leetcode_id = Column(String(20), nullable=True, comment="LeetCode题号")
    leetcode_link = Column(String(500), nullable=True, comment="LeetCode链接")
    difficulty = Column(SQLEnum(LeetCodeDifficulty), nullable=True, comment="难度")
    variant_desc = Column(Text, nullable=True, comment="变体说明/follow-up")
    
    # 统计数据
    view_count = Column(Integer, default=0, comment="浏览次数")
    original_click_count = Column(Integer, default=0, comment="原题点击次数")
    reward_total = Column(Integer, default=0, comment="累计奖励(分)")
    
    # 状态
    is_approved = Column(Boolean, default=True, comment="是否审核通过")  # 预留审核机制
    is_active = Column(Boolean, default=True, comment="是否有效")
    
    # 外键
    author_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, comment="更新时间")
    
    # 关联关系
    author = relationship("User", back_populates="questions")
    companies = relationship("Company", secondary=question_company, back_populates="questions")
    tags = relationship("Tag", secondary=question_tag, back_populates="questions")
    answers = relationship("Answer", back_populates="question")
    favorites = relationship("Favorite", back_populates="question")
    original_clicks = relationship("OriginalClick", back_populates="question")
    
    def __repr__(self):
        return f"<Question(id={self.id}, type={self.type})>"
    
    def can_receive_reward(self) -> bool:
        """检查是否还能获得奖励"""
        from app.core.config import settings
        return self.reward_total < settings.ORIGINAL_CLICK_MAX_REWARD
