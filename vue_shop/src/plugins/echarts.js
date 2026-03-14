import * as echarts from 'echarts'

export default {
    install: (app) => {
        // 注入一个全局可用的 $echarts 方法
        app.config.globalProperties.$echarts = (element,option) => {
            // 设置在哪个元素上渲染图表
            let myChart = echarts.init(document.getElementById(element))
            
            // 渲染图表
            myChart.setOption(option)
        }
    }
}