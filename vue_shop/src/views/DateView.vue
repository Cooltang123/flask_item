<template>
    <el-breadcrumb :separator-icon="ArrowRight">
        <el-breadcrumb-item :to="{ path: '/' }">home</el-breadcrumb-item>
        <el-breadcrumb-item>数据统计</el-breadcrumb-item>
        <el-breadcrumb-item>统计列表</el-breadcrumb-item>
    </el-breadcrumb>

    <div id="chart" class="chart">
    </div>
    <div class="charts">
        <div id="chart1"></div>
        <div id="chart2"></div>
        <div id="chart3"></div>
    </div>
</template>

<script setup>
import { ArrowRight } from '@element-plus/icons-vue'
import { getCurrentInstance, onMounted } from 'vue';

import api from '../api/index'

const { proxy } = getCurrentInstance();
// 页面渲染完运行
onMounted(() => {
    getCateGroup()
    proxy.$echarts('chart', optionBig)
    
    proxy.$echarts('chart2', option2)
    proxy.$echarts('chart3', option3)
})
let optionBig = {
    //加载图表的样式与数据
    xAxis: {
        type: 'category',
        data: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    },
    yAxis: {
        type: 'value'
    },
    series: [
        {
            data: [820, 932, 901, 934, 1290, 1330, 1320],
            type: 'line',
            smooth: true
        }
    ]
}
let option1 = {
    xAxis: {
        type: 'category',
        data: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    },
    yAxis: {
        type: 'value'
    },
    series: [
        {
            data: [120, 200, 150, 80, 70, 110, 130],
            type: 'bar'
        }
    ]
}
let option2 = {
    legend: {
    top: 'bottom'
  },
  toolbox: {
    show: true,
    feature: {
      mark: { show: true },
      dataView: { show: true, readOnly: false },
      restore: { show: true },
      saveAsImage: { show: true }
    }
  },
  series: [
    {
      name: 'Nightingale Chart',
      type: 'pie',
      radius: [30, 170],
      center: ['50%', '50%'],
      roseType: 'area',
      itemStyle: {
        borderRadius: 8
      },
      data: [
        { value: 40, name: 'rose 1' },
        { value: 38, name: 'rose 2' },
        { value: 32, name: 'rose 3' },
        { value: 30, name: 'rose 4' },
        { value: 28, name: 'rose 5' },
        { value: 26, name: 'rose 6' },
        { value: 22, name: 'rose 7' },
        { value: 18, name: 'rose 8' }
      ]
    }
  ]
}
let option3 = {
      xAxis: {
    type: 'category',
    boundaryGap: false,
    data: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
  },
  yAxis: {
    type: 'value'
  },
  series: [
    {
      data: [820, 932, 901, 934, 1290, 1330, 1320],
      type: 'line',
      areaStyle: {}
    }
  ]
}

// 定义获取分组数据
const getCateGroup = () =>{
    api.get_cate_group().then(res=>{
        // console.log(res);
        option1.xAxis.data = res.data.data.xAxis
        option1.series[0].data = res.data.data.series
        // 渲染option1图表
        proxy.$echarts('chart1', option1)
    })
}
</script>

<style scoped>
.chart {
    height: 300px;
    width: 100%;
    background-color: white;
    margin-top: 15px;
}

.charts {
    display: flex;
}

.charts div {
    flex: 1;
    height: 400px;
    background-color: white;
    margin: 10px;
    padding: 10px;
    background-color: white;
}
</style>