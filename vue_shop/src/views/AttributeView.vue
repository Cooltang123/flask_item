<template>
    <el-breadcrumb :separator-icon="ArrowRight">
        <el-breadcrumb-item :to="{ path: '/' }">home</el-breadcrumb-item>
        <el-breadcrumb-item>商品管理</el-breadcrumb-item>
        <el-breadcrumb-item>属性列表</el-breadcrumb-item>
    </el-breadcrumb>
    <el-card class="box-card">
        <div>
            <el-alert title="分类只可以选择最后一级！" type="warning" />
            <span>选择分类</span>
            <el-cascader v-model="options.selectID" :options="options.data" :props="props" separator="  >  " clearable
                style="margin-left:10px; width:400px" @change="changeSelect" />
            <div>
                <el-tabs v-model="activeName" class="demo-tabs" @tab-click="handleClick">
                    <el-tab-pane label="静态属性" name="static">
                        <el-button type="primary" size="small" @click="addDialogVisable = true"
                            :disabled="isbuttonVisiable">增加属性</el-button>
                        <el-table :data="attrData.static" :height="400" style="width: 100%">
                            <el-table-column type="index"></el-table-column>
                            <el-table-column label="属性名称" prop="name"></el-table-column>
                            <el-table-column label="属性值" prop="val"></el-table-column>
                            <el-table-column label="操作">
                                <template #default="scope">
                                    <el-button type="primary" size="small">编辑</el-button>
                                    <el-button type="danger" size="small">删除</el-button>
                                </template>
                            </el-table-column>
                        </el-table>
                    </el-tab-pane>
                    <el-tab-pane label="动态属性" name="dynamic">
                        <el-button type="primary" size="small" @click="addDialogVisable = true"
                            :disabled="isbuttonVisiable">增加属性</el-button>
                        <el-table :data="attrData.dynamic" :height="400" style="width: 100%" row-key="id">
                            <el-table-column type="expand">
                                <template #default="scope">
                                    <el-tag class="e-tag" v-for="(v, i) in scope.row.val" closable
                                        @close="CloseTag(scope.row.id, scope.row.val, i)">{{ v }}</el-tag>
                                    <TagComponent @addTagEvent="getTagValue" :row="scope.row" />
                                </template>
                            </el-table-column>
                            <el-table-column type="index"></el-table-column>
                            <el-table-column label="属性名称" prop="name"></el-table-column>
                            <el-table-column label="操作">
                                <template #default="scope">
                                    <el-button type="primary" size="small">编辑</el-button>
                                    <el-button type="danger" size="small">删除</el-button>
                                </template>
                            </el-table-column>
                        </el-table>
                    </el-tab-pane>
                </el-tabs>
            </div>
        </div>
    </el-card>
    <el-dialog :title="dialogTitle" width="30%" v-model="addDialogVisable" :before-close="addDialogClose">
        <el-form :model="addForm" label-width="80px" :rules="addRules" ref="addRef">
            <el-form-item label="属性名称" prop="name">
                <el-input v-model="addForm.name"></el-input>
            </el-form-item>
            <el-form-item>
                <el-button type="primary" @click="addAttr">确认</el-button>
                <el-button @click="addDialogVisable = false">取消</el-button>
            </el-form-item>
        </el-form>
    </el-dialog>
</template>
<script setup>
import { ArrowRight } from '@element-plus/icons-vue'
import { reactive, onMounted, ref, computed, nextTick } from 'vue';
import api from '@/api/index.js'
import TagComponent from '../components/TagComponent.vue';
import { ElMessage } from 'element-plus';

const value = reactive([])
const props = {
    expandTrigger: 'hover',
    label: 'name',
    value: 'id'
}
const attrData = reactive({
    static: [],
    dynamic: []
})
// 创建一个变量标识属性是否可以获取
const flag = reactive({
    static: false,   // 静态属性不可获取
    dynamic: false   // 动态属性不可获取
})

const activeName = ref('static')

const addForm = reactive({
    name: '',
})
const addDialogVisable = ref(false)

const dialogTitle = ref('添加静态属性')

const addRules = reactive({
    name: [
        { required: true, message: '请输入属性名称', trigger: 'blur' }
    ]
})
const addRef = ref(null)

const handleClick = (tab) => {
    if (tab.props.name == 'static') {
        dialogTitle.value = '添加静态属性'
    } else if (tab.props.name == 'dynamic') {
        dialogTitle.value = '添加动态属性'
    }
    if (options.selectID) {
        if (options.selectID.length === 3) {
            let selectKey = options.selectID[2]
            let _type = tab.props.name
            if (_type == 'static' && !flag.static) return
            if (_type == 'dynamic' && !flag.dynamic) return
            get_attr(selectKey, _type)
        }
    }
}

onMounted(() => {
    get_opitions()
})

const options = reactive({
    data: [],
    selectID: null
})
let isbuttonVisiable = computed(() => {
    // 根据级联选择器的值判断是否使用button
    if (options.selectID) {
        // 判断选择分类是否为第三级
        if (options.selectID.length == 3) {
            return false
        }
    }
    return true
})
const get_opitions = () => {
    api.get_category(3).then(res => {
        options.data = res.data.data
    })
}

const changeSelect = (value) => {
    if (value) {
        if (value.length === 3) {
            let selectKey = value[2]
            let _type = activeName.value
            // 设置属性可以获取
            flag.static = true
            flag.dynamic = true
            get_attr(selectKey, _type)
        } else {
            attrData.static = []
            attrData.dynamic = []
        }
    } else {
        attrData.static = []
        attrData.dynamic = []
    }
}
const get_attr = (s_key, s_type) => {
    if (s_type == 'static') {
        api.get_attr_by_category(s_key, s_type).then(res => {
            attrData.static = res.data.data
            // 设置属性不可获取
            flag.static = false
            // console.log(res.data.data);
        })
    } else if (s_type == 'dynamic') {
        api.get_attr_by_category(s_key, s_type).then(res => {
            // // 打印属性值
            // console.log(res.data.data);
            // 遍历每个动态属性的值
            res.data.data.forEach(item => {
                // 将动态属性的值转换为数组
                item.val = item.val ? item.val.split(',') : []
            })
            attrData.dynamic = res.data.data
            // 设置属性不可获取
            flag.dynamic = false
        })
    }
}
const addDialogClose = () => {
    addRef.value.resetFields()
    addDialogVisable.value = false
}
const addAttr = () => {
    // 获取表单数据
    let params = {
        'name': addForm.name,        // 属性名
        '_type': activeName.value,   // 属性类型
        'cid': options.selectID[2]   // 分类id
    }
    // 调用接口属性
    api.add_attribute(params).then(res => {
        get_attr(options.selectID[2], activeName.value)
        addDialogClose()
    })
}
const getTagValue = (val) => {
    // // 属性的类型
    // console.log(activeName.value);
    // // 属性的id
    // console.log(val.row.id)
    // // 属性的值
    // console.log(val.inputvalue)
    // 判断是否有值
    if (val.inputvalue.trim() !== '') {
        // 将新输入的值增加到原来的数组中
        val.row.val.push(val.inputvalue)
        // console.log(val.row.val);
        // 封装传递的数据
        let params = {
            "_type": activeName.value,
            "val": val.row.val.join(",")
        }
        // 调用接口
        api.add_attr_value(val.row.id, params).then(res => {
            ElMessage({
                type: 'success',
                message: res.data.msg
            })
        })
    }

}
const CloseTag = (id, TagList, i) => {
    // 属性id
    // console.log(id);
    // 属性值列表
    // console.log(TagList);
    // 属性索引
    // console.log(i);
    // 删掉索引为i的数据
    TagList.splice(i, 1)
    // 封装调用接口所需的数据
    let params = {
        'val': TagList.join(",")
    }
    // 调用接口
    api.add_attr_value(id, params).then(res => {
        ElMessage({
            type: 'success',
            message: res.data.msg
        })
    })
}
</script>
<style scoped>
.box-card {
    margin-top: 10px;
}

.demo-tabs>.el-tabs__content {
    padding: 32px;
    color: #6b778c;
    font-size: 32px;
    font-weight: 600;
}

.e-tag {
    margin: 5px;
}
</style>