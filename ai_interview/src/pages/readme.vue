<template>
  <div class="readme-container">
    <t-card class="main-card" :bordered="true" shadow>
      <template #header>
        <div class="card-header">
          <t-icon name="notification" size="24px" />
          <span class="header-title">致评委老师：</span>
        </div>
      </template>
      
      <div class="content">
        <t-alert theme="info" :close="false" class="alert-section">
          <template #icon>
            <t-icon name="info-circle" />
          </template>
          尊敬的评委老师，感谢您参与本次评审工作！
        </t-alert>

        <div class="description">
          <t-typography>
            <h3>访问说明</h3>
            <p>请您点击下方链接访问我们的项目《一面而过-多模态模拟面试评测智能体》，进行评审工作：</p>
            <p>项目测试账号：wuqi.stu@yangtzeu.edu.cn</p>
            <p>项目测试密码：123123</p>
          </t-typography>
        </div>

        <t-card class="link-card" :bordered="true" hover>
          <div class="link-content">
            <t-icon name="link" size="20px" class="link-icon" />
            <div class="link-info">
              <div class="link-title">项目演示地址</div>
              <t-link 
                href="https://agent.opdvo.cn/" 
                target="_blank" 
                theme="primary"
                class="demo-link"
              >
                https://agent.opdvo.cn/
              </t-link>
            </div>
          </div>
        </t-card>
        
        <t-card class="link-card" :bordered="true" hover>
          <div class="link-content">
            <t-icon name="link" size="20px" class="link-icon" />
            <div class="link-info">
              <div class="link-title">备用地址</div>
              <t-link 
                href="https://wqandgxy.top/" 
                target="_blank" 
                theme="primary"
                class="demo-link"
              >
                https://wqandgxy.top/
              </t-link>
            </div>
          </div>
        </t-card>

        <div class="action-section">
          <t-button 
            theme="primary" 
            size="large" 
            @click="openLink"
            class="visit-button"
          >
            <template #icon>
              <t-icon name="jump" />
            </template>
            立即访问
          </t-button>
        </div>

        <t-divider />

        <div class="additional-info">
          <t-typography>
            <h4>温馨提示</h4>
            <ul>
              <li>建议使用Chrome浏览器访问</li>
              <li>如遇到访问问题，请随时联系</li>
              <li>评审期间如有疑问，欢迎随时沟通</li>
            </ul>
          </t-typography>
        </div>

        <t-card class="contact-card" theme="default" :bordered="true">
          <template #header>
            <div class="contact-header">
              <t-icon name="user" />
              <span>联系方式</span>
            </div>
          </template>
          <div class="contact-info">
            <div class="contact-item">
              <t-icon name="personal-information" />
              <span>姓名：吴奇同学</span>
            </div>
            <div class="contact-item">
              <t-icon name="mail" />
              <span>邮箱：wuqi.stu@yangtzeu.edu.cn</span>
            </div>
            <div class="contact-item">
              <t-icon name="call-1" />
              <span>电话：18671505901</span>
            </div>
          </div>
        </t-card>
      </div>
    </t-card>
  </div>
</template>

<script setup>
import { MessagePlugin } from 'tdesign-vue-next'

const openLink = () => {
  window.open('https://agent.opdvo.cn/', '_blank')
  MessagePlugin.success('正在跳转到项目演示页面...')
}
</script>

<style scoped>
.readme-container {
  max-width: 800px;
  margin: 0 auto;
  padding: 24px;
  background: #f5f7fa;
  min-height: 90vh;
}

.main-card {
  border-radius: 12px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.card-header {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 18px;
  font-weight: 600;
  color: #1f2937;
}

.header-title {
  color: #374151;
}

.content {
  padding: 8px 0;
}

.alert-section {
  margin-bottom: 24px;
}

.description {
  margin-bottom: 24px;
}

.description h3 {
  color: #1f2937;
  margin-bottom: 12px;
}

.description p {
  color: #6b7280;
  line-height: 1.6;
}

.link-card {
  margin-bottom: 24px;
  border: 2px dashed #e5e7eb;
  transition: all 0.3s ease;
}

.link-card:hover {
  border-color: #3b82f6;
  background: #f8faff;
}

.link-content {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 16px;
}

.link-icon {
  color: #3b82f6;
  flex-shrink: 0;
}

.link-info {
  flex: 1;
}

.link-title {
  font-weight: 500;
  color: #374151;
  margin-bottom: 8px;
}

.demo-link {
  font-size: 16px;
  font-weight: 500;
}

.action-section {
  text-align: center;
  margin-bottom: 32px;
}

.visit-button {
  padding: 12px 32px;
  font-size: 16px;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(59, 130, 246, 0.3);
  transition: all 0.3s ease;
}

.visit-button:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 16px rgba(59, 130, 246, 0.4);
}

.additional-info {
  margin-bottom: 24px;
}

.additional-info h4 {
  color: #1f2937;
  margin-bottom: 12px;
}

.additional-info ul {
  color: #6b7280;
  line-height: 1.8;
}

.additional-info li {
  margin-bottom: 8px;
}

.contact-card {
  background: linear-gradient(135deg, #f8faff 0%, #f1f5f9 100%);
}

.contact-header {
  display: flex;
  align-items: center;
  gap: 8px;
  font-weight: 500;
  color: #374151;
}

.contact-info {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.contact-item {
  display: flex;
  align-items: center;
  gap: 8px;
  color: #6b7280;
}

.contact-item :deep(.t-icon) {
  color: #3b82f6;
}

@media (max-width: 768px) {
  .readme-container {
    padding: 16px;
  }
  
  .link-content {
    flex-direction: column;
    align-items: flex-start;
    gap: 12px;
  }
  
  .contact-info {
    gap: 16px;
  }
}
</style>
