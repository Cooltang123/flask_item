import { createApp } from 'vue'
import App from './App.vue'
import './registerServiceWorker'
import router from './router'
import elelmentIcon from './plugins/icons'
import 'element-plus/theme-chalk/index.css'
import echarts from './plugins/echarts.js'

createApp(App).use(router).use(elelmentIcon).use(echarts).mount('#app')

