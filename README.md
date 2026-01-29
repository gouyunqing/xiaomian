# 小面一下 (XiaoMian)

> 互联网面试题库共享平台

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com)
[![Vue.js](https://img.shields.io/badge/Vue.js-3.x-brightgreen.svg)](https://vuejs.org)
[![MySQL](https://img.shields.io/badge/MySQL-8.0+-orange.svg)](https://mysql.com)

## 📖 项目简介

「小面一下」是一个互联网公司面试题库共享平台，通过 UGC 模式让用户上传真实面试题目，并通过激励机制鼓励高质量内容贡献。

### 核心特性

- 🎯 **真实题目**：所有题目来自用户真实面试经历
- 💰 **原题激励**：用户点击「我遇到了原题」，上传者获得现金奖励
- 📝 **双类型题库**：支持八股题和 LeetCode 题
- 🏢 **多公司覆盖**：百度、阿里、字节、腾讯、美团、滴滴等
- 👥 **社区互动**：答案评论、点赞、用户等级体系

## 🏗️ 技术架构

```
┌─────────────────────────────────────────────────────────┐
│                      Nginx (反向代理)                     │
└─────────────────────┬───────────────────┬───────────────┘
                      │                   │
          ┌───────────▼───────┐ ┌─────────▼─────────┐
          │   Vue.js 前端     │ │   FastAPI 后端     │
          │   (端口 5173)     │ │   (端口 8000)      │
          └───────────────────┘ └─────────┬─────────┘
                                          │
                    ┌─────────────────────┼─────────────────────┐
                    │                     │                     │
          ┌─────────▼─────────┐ ┌─────────▼─────────┐ ┌─────────▼─────────┐
          │      MySQL        │ │      Redis        │ │   对象存储 (OSS)   │
          │    (主数据库)      │ │   (缓存/会话)      │ │    (文件存储)      │
          └───────────────────┘ └───────────────────┘ └───────────────────┘
```

## 📁 项目结构

```
xiaomian/
├── backend/                    # 后端服务 (FastAPI)
│   ├── app/
│   │   ├── api/               # API 路由
│   │   │   ├── v1/
│   │   │   │   ├── auth.py        # 认证相关
│   │   │   │   ├── users.py       # 用户管理
│   │   │   │   ├── questions.py   # 题目管理
│   │   │   │   ├── answers.py     # 答案/评论
│   │   │   │   ├── wallet.py      # 钱包系统
│   │   │   │   ├── subscription.py # 订阅管理
│   │   │   │   └── favorites.py   # 收藏功能
│   │   │   └── deps.py        # 依赖注入
│   │   ├── core/              # 核心配置
│   │   │   ├── config.py          # 配置管理
│   │   │   ├── security.py        # 安全相关
│   │   │   └── database.py        # 数据库连接
│   │   ├── models/            # 数据库模型 (SQLAlchemy)
│   │   │   ├── user.py
│   │   │   ├── question.py
│   │   │   ├── answer.py
│   │   │   ├── wallet.py
│   │   │   ├── subscription.py
│   │   │   └── favorite.py
│   │   ├── schemas/           # Pydantic 模型
│   │   │   ├── user.py
│   │   │   ├── question.py
│   │   │   ├── answer.py
│   │   │   ├── wallet.py
│   │   │   └── subscription.py
│   │   ├── services/          # 业务逻辑层
│   │   │   ├── user_service.py
│   │   │   ├── question_service.py
│   │   │   ├── answer_service.py
│   │   │   ├── wallet_service.py
│   │   │   ├── subscription_service.py
│   │   │   └── payment_service.py
│   │   └── utils/             # 工具函数
│   │       ├── sms.py             # 短信服务
│   │       ├── wechat.py          # 微信登录
│   │       └── pagination.py      # 分页工具
│   ├── migrations/            # 数据库迁移 (Alembic)
│   ├── tests/                 # 测试文件
│   ├── main.py               # 应用入口
│   ├── requirements.txt      # Python 依赖
│   └── .env.example          # 环境变量示例
│
├── frontend/                  # 前端应用 (Vue.js)
│   ├── src/
│   │   ├── api/              # API 请求
│   │   ├── assets/           # 静态资源
│   │   ├── components/       # 公共组件
│   │   ├── composables/      # 组合式函数
│   │   ├── layouts/          # 布局组件
│   │   ├── router/           # 路由配置
│   │   ├── stores/           # Pinia 状态管理
│   │   ├── styles/           # 全局样式
│   │   ├── utils/            # 工具函数
│   │   ├── views/            # 页面组件
│   │   │   ├── Home.vue          # 首页
│   │   │   ├── Login.vue         # 登录页
│   │   │   ├── Register.vue      # 注册页
│   │   │   ├── Company.vue       # 公司题库页
│   │   │   ├── QuestionDetail.vue # 题目详情页
│   │   │   ├── Upload.vue        # 上传题目页
│   │   │   ├── Profile.vue       # 个人中心
│   │   │   ├── Wallet.vue        # 钱包页
│   │   │   ├── Subscription.vue  # 会员中心
│   │   │   └── Ranking.vue       # 排行榜页
│   │   ├── App.vue
│   │   └── main.js
│   ├── public/
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── .env.example
│
├── docs/                      # 项目文档
│   ├── api.md                # API 文档
│   ├── database.md           # 数据库设计
│   └── deployment.md         # 部署文档
│
├── docker/                    # Docker 配置
│   ├── Dockerfile.backend
│   ├── Dockerfile.frontend
│   └── docker-compose.yml
│
├── scripts/                   # 脚本工具
│   ├── init_db.py            # 数据库初始化
│   └── seed_data.py          # 种子数据
│
├── .gitignore
├── LICENSE
└── README.md
```

## 🚀 快速开始

### 环境要求

- Python 3.10+
- Node.js 18+
- MySQL 8.0+
- Redis 6.0+ (可选，用于缓存)

### 后端启动

```bash
# 进入后端目录
cd backend

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑 .env 文件，填入数据库连接等配置

# 初始化数据库
alembic upgrade head

# 启动开发服务器
uvicorn main:app --reload --port 8000
```

### 前端启动

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 配置环境变量
cp .env.example .env

# 启动开发服务器
npm run dev
```

### Docker 启动 (推荐)

```bash
# 一键启动所有服务
docker-compose up -d
```

## 📚 API 文档

启动后端后访问：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🗄️ 数据库模型

### 核心实体

| 实体 | 说明 |
|------|------|
| User | 用户信息、等级、经验值 |
| Question | 题目（八股/LeetCode） |
| Answer | 用户答案/评论 |
| OriginalClick | 原题点击记录 |
| Wallet | 用户钱包 |
| Transaction | 交易记录 |
| Subscription | 订阅信息 |
| Favorite | 收藏记录 |

## 🔐 环境变量

### 后端 (.env)

```env
# 数据库
DATABASE_URL=mysql+aiomysql://user:password@localhost:3306/xiaomian

# Redis
REDIS_URL=redis://localhost:6379/0

# JWT
SECRET_KEY=your-secret-key
ACCESS_TOKEN_EXPIRE_MINUTES=60

# 微信登录
WECHAT_APP_ID=your-app-id
WECHAT_APP_SECRET=your-app-secret

# 短信服务
SMS_ACCESS_KEY=your-access-key
SMS_SECRET_KEY=your-secret-key

# 支付
ALIPAY_APP_ID=your-alipay-app-id
WECHAT_PAY_MCH_ID=your-mch-id
```

## 📋 开发计划

- [x] 项目初始化
- [ ] MVP 阶段 (第1-4周)
  - [ ] 用户系统
  - [ ] 题目 CRUD
  - [ ] 基础浏览
  - [ ] 订阅支付
- [ ] V1.0 阶段 (第5-8周)
  - [ ] 原题机制
  - [ ] 钱包提现
  - [ ] 评论系统
  - [ ] 筛选功能
- [ ] V1.1 阶段 (第9-12周)
  - [ ] 用户等级
  - [ ] 收藏功能
  - [ ] 排行榜
  - [ ] 搜索优化

## 🤝 贡献指南

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 提交 Pull Request

## 📄 许可证

[MIT License](LICENSE)

## 📞 联系我们

- 邮箱: gouyunqing@outlook.com
- 微信号: gouyunqing

---

**小面一下** - 让面试准备更高效 🚀
