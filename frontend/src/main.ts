import { createApp } from 'vue'
import { createPinia } from 'pinia'
import App from './App.vue'
import router from './router'
// 导入全局 CSS 变量（必须在其他样式之前导入）
import './assets/styles/variables.css'
// 导入主样式文件
import './assets/styles/main.css'

const app = createApp(App)

app.use(createPinia())
app.use(router)

app.mount('#app')