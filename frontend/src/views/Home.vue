<template>
  <div class="home-page">
    <header class="header">
      <div class="container header-content">
        <h1 class="logo">小面一下</h1>
        <nav class="nav">
          <router-link to="/">首页</router-link>
          <router-link to="/ranking">排行榜</router-link>
          <router-link to="/upload">上传题目</router-link>
        </nav>
        <div class="user-actions">
          <template v-if="isLoggedIn">
            <router-link to="/wallet">钱包</router-link>
            <router-link to="/profile">个人中心</router-link>
          </template>
          <template v-else>
            <router-link to="/login">登录</router-link>
            <router-link to="/register">注册</router-link>
          </template>
        </div>
      </div>
    </header>

    <main class="main container">
      <!-- 公司入口 -->
      <section class="company-section card">
        <h2 class="section-title">热门公司</h2>
        <div class="company-grid">
          <div v-for="company in companies" :key="company.id" class="company-card" @click="goToCompany(company.id)">
            <img :src="company.logo || '/default-company.png'" :alt="company.name" class="company-logo" />
            <span class="company-name">{{ company.name }}</span>
          </div>
        </div>
      </section>

      <!-- 热门题目 -->
      <section class="hot-section card">
        <h2 class="section-title">热门题目</h2>
        <div class="question-list">
          <p class="empty-text">暂无题目，快来上传第一道题吧！</p>
        </div>
      </section>

      <!-- 最新题目 -->
      <section class="latest-section card">
        <h2 class="section-title">最新题目</h2>
        <div class="question-list">
          <p class="empty-text">暂无题目，快来上传第一道题吧！</p>
        </div>
      </section>
    </main>

    <footer class="footer">
      <div class="container">
        <p>© 2025 小面一下 - 让面试准备更高效</p>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'

const router = useRouter()
const userStore = useUserStore()

const isLoggedIn = computed(() => userStore.isLoggedIn)

// 初始公司列表
const companies = ref([
  { id: 1, name: '百度', logo: null },
  { id: 2, name: '阿里巴巴', logo: null },
  { id: 3, name: '字节跳动', logo: null },
  { id: 4, name: '腾讯', logo: null },
  { id: 5, name: '美团', logo: null },
  { id: 6, name: '滴滴', logo: null },
])

const goToCompany = (companyId) => {
  router.push(`/company/${companyId}`)
}

onMounted(() => {
  // TODO: 加载公司列表、热门题目、最新题目
})
</script>

<style lang="scss" scoped>
.home-page {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.header {
  background: #fff;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  position: sticky;
  top: 0;
  z-index: 100;

  .header-content {
    display: flex;
    align-items: center;
    height: 60px;
  }

  .logo {
    font-size: 24px;
    color: #409eff;
    margin-right: 40px;
  }

  .nav {
    flex: 1;
    display: flex;
    gap: 24px;

    a {
      color: #606266;
      &:hover {
        color: #409eff;
      }
    }
  }

  .user-actions {
    display: flex;
    gap: 16px;
  }
}

.main {
  flex: 1;
  padding: 24px 20px;
}

.section-title {
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 16px;
  color: #303133;
}

.company-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(120px, 1fr));
  gap: 16px;
}

.company-card {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 16px;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s;

  &:hover {
    background: #f5f7fa;
    transform: translateY(-2px);
  }

  .company-logo {
    width: 48px;
    height: 48px;
    border-radius: 8px;
    object-fit: contain;
    background: #f0f0f0;
    margin-bottom: 8px;
  }

  .company-name {
    font-size: 14px;
    color: #303133;
  }
}

.empty-text {
  color: #909399;
  text-align: center;
  padding: 40px;
}

.footer {
  background: #303133;
  color: #909399;
  padding: 20px;
  text-align: center;
  margin-top: auto;
}
</style>
