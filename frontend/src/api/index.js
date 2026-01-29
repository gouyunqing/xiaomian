/**
 * 小面一下 - API 模块
 */
import request from './request'

// ============ 认证相关 ============
export const authApi = {
  // 手机号登录
  loginByPhone: (data) => request.post('/auth/login/phone', data),
  // 邮箱登录
  loginByEmail: (data) => request.post('/auth/login/email', data),
  // 微信登录
  loginByWechat: (code) => request.post('/auth/login/wechat', { code }),
  // 手机号注册
  registerByPhone: (data) => request.post('/auth/register/phone', data),
  // 邮箱注册
  registerByEmail: (data) => request.post('/auth/register/email', data),
  // 发送验证码
  sendCode: (phone) => request.post('/auth/send-code', { phone }),
  // 刷新 token
  refreshToken: (refreshToken) => request.post('/auth/refresh-token', { refresh_token: refreshToken }),
  // 登出
  logout: () => request.post('/auth/logout'),
}

// ============ 用户相关 ============
export const userApi = {
  // 获取当前用户
  getCurrentUser: () => request.get('/users/me'),
  // 更新用户信息
  updateUser: (data) => request.put('/users/me', data),
  // 获取我的题目
  getMyQuestions: (params) => request.get('/users/me/questions', { params }),
  // 获取我的答案
  getMyAnswers: (params) => request.get('/users/me/answers', { params }),
  // 获取用户排行榜
  getRanking: (params) => request.get('/users/ranking', { params }),
  // 获取用户信息
  getUserProfile: (userId) => request.get(`/users/${userId}`),
}

// ============ 题目相关 ============
export const questionApi = {
  // 获取题目列表
  getQuestions: (params) => request.get('/questions', { params }),
  // 获取热门题目
  getHotQuestions: (limit = 10) => request.get('/questions/hot', { params: { limit } }),
  // 获取最新题目
  getLatestQuestions: (limit = 10) => request.get('/questions/latest', { params: { limit } }),
  // 搜索题目
  searchQuestions: (keyword) => request.get('/questions/search', { params: { keyword } }),
  // 获取题目详情
  getQuestionDetail: (id) => request.get(`/questions/${id}`),
  // 创建八股题
  createBaguQuestion: (data) => request.post('/questions/bagu', data),
  // 创建 LeetCode 题
  createLeetcodeQuestion: (data) => request.post('/questions/leetcode', data),
  // 点击原题
  clickOriginal: (questionId) => request.post(`/questions/${questionId}/original-click`),
  // 获取公司列表
  getCompanies: () => request.get('/questions/companies'),
  // 获取标签列表
  getTags: () => request.get('/questions/tags'),
}

// ============ 答案相关 ============
export const answerApi = {
  // 获取题目答案
  getAnswers: (questionId, params) => request.get(`/answers/question/${questionId}`, { params }),
  // 创建答案
  createAnswer: (questionId, data) => request.post(`/answers/question/${questionId}`, data),
  // 更新答案
  updateAnswer: (answerId, data) => request.put(`/answers/${answerId}`, data),
  // 删除答案
  deleteAnswer: (answerId) => request.delete(`/answers/${answerId}`),
  // 投票
  vote: (answerId, voteType) => request.post(`/answers/${answerId}/vote`, { vote_type: voteType }),
  // 取消投票
  cancelVote: (answerId) => request.delete(`/answers/${answerId}/vote`),
}

// ============ 钱包相关 ============
export const walletApi = {
  // 获取钱包信息
  getWallet: () => request.get('/wallet'),
  // 获取交易记录
  getTransactions: (params) => request.get('/wallet/transactions', { params }),
  // 申请提现
  withdraw: (data) => request.post('/wallet/withdraw', data),
  // 查询提现状态
  getWithdrawStatus: (withdrawId) => request.get(`/wallet/withdraw/${withdrawId}`),
}

// ============ 订阅相关 ============
export const subscriptionApi = {
  // 获取订阅状态
  getSubscription: () => request.get('/subscription'),
  // 获取套餐列表
  getPlans: () => request.get('/subscription/plans'),
  // 创建订单
  createOrder: (data) => request.post('/subscription/create-order', data),
  // 查询订单状态
  getOrderStatus: (orderNo) => request.get(`/subscription/order/${orderNo}`),
}

// ============ 收藏相关 ============
export const favoriteApi = {
  // 获取收藏列表
  getFavorites: (params) => request.get('/favorites', { params }),
  // 添加收藏
  addFavorite: (questionId) => request.post(`/favorites/${questionId}`),
  // 取消收藏
  removeFavorite: (questionId) => request.delete(`/favorites/${questionId}`),
  // 检查收藏状态
  checkStatus: (questionId) => request.get(`/favorites/${questionId}/status`),
}
