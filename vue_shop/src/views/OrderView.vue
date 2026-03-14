<template>
    <el-breadcrumb :separator-icon="ArrowRight">
        <el-breadcrumb-item :to="{ path: '/' }">home</el-breadcrumb-item>
        <el-breadcrumb-item>订单管理</el-breadcrumb-item>
        <el-breadcrumb-item>订单列表</el-breadcrumb-item>
    </el-breadcrumb>
    <el-card class="box-card">
        <el-row>
            <el-col :span="10">
                <el-input v-model="orderTable.searchKey" style="max-width: 600px" placeholder="请输入要搜索的订单ID" clearable
                    @clear="getOrderList">
                    <template #append>
                        <el-button :icon="Search" @click="getOrderList" />
                    </template>
                </el-input>
            </el-col>
            <el-col :span="4">
                <el-button type="primary" @click="addOrder">增加订单</el-button>
            </el-col>
        </el-row>
        <el-row>
            <el-table :data="orderTable.data">
                <el-table-column label="id" prop="id" width="60"></el-table-column>
                <el-table-column label="订单用户" prop="user" width="130"></el-table-column>
                <el-table-column label="订单价格" prop="price" width="130"></el-table-column>
                <el-table-column label="订单数量" prop="number" width="130"></el-table-column>
                <el-table-column label="支付状态" prop="pay_status" width="100">
                    <template #default="scope">
                        <el-tag v-if="scope.row.pay_status == 1" type="success">已支付</el-tag>
                        <el-tag v-else="scope.row.pay_status == 0" type="danger">未支付</el-tag>
                    </template>
                </el-table-column>
                <el-table-column label="发货状态" prop="is_send" width="130">
                    <template #default="scope">
                        <el-tag v-if="scope.row.is_send == 1" type="primary">已发货</el-tag>
                        <el-tag v-else="scope.row.is_send == 0" type="danger">未发货</el-tag>
                    </template>
                </el-table-column>
                <el-table-column label="操作" width="200">
                    <template #default="scope">
                        <el-button type="primary" size="small" :icon="Van"
                            @click=showExpresses(scope.row)>查看物流</el-button>
                        <el-button type="danger" size="small">删除</el-button>
                    </template>
                </el-table-column>
            </el-table>
        </el-row>
    </el-card>
    <el-dialog v-model="dialogVisible" title="物流信息" width="45%" >
        <!-- <el-table :data="expressTable.data">
            <el-table-column label="id" prop="id" width="60"></el-table-column>
            <el-table-column label="物流内容" prop="content" width="250"></el-table-column>
            <el-table-column label="时间" prop="update_time" width="130"></el-table-column>
        </el-table> -->
        <el-timeline style="max-width: 600px" >
            <el-timeline-item 
                :timestamp="item.update_time" 
                v-for="(item,i) in expressTable.data" 
                :key="i" 
                placement="top">
                <el-card>
                    <h4>{{ item.content }}</h4>
                </el-card>
            </el-timeline-item>
    
        </el-timeline>
    </el-dialog>
</template>
<script setup>
import { ArrowRight, Search, Van } from '@element-plus/icons-vue'

import { onMounted, reactive, ref } from 'vue'

import api from '@/api/index.js'

const orderTable = reactive({
    searchKey: [],
    data: []
})

const expressTable = reactive({
    data: [],
})
const dialogVisible = ref(false)

onMounted(() => {
    getOrderList()
})
// 定义获取订单列表接口
const getOrderList = () => {
    api.get_order_list(orderTable.searchKey).then(res => {
        // console.log(res.data);
        orderTable.data = res.data.data
    })
}
const showExpresses = (row) => {
    // console.log(row.id);
    dialogVisible.value = true
    // 调用获取物流信息接口
    api.get_express(row.id).then(res => {
        console.log(res.data);
        expressTable.data = res.data.data
    })

}


</script>
<style scoped>
.box-card {
    margin-top: 15px;
}
</style>