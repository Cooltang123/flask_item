<template>
    <el-breadcrumb :separator-icon="ArrowRight">
        <el-breadcrumb-item :to="{ path: '/' }">home</el-breadcrumb-item>
        <el-breadcrumb-item>商品管理</el-breadcrumb-item>
        <el-breadcrumb-item>添加商品</el-breadcrumb-item>
    </el-breadcrumb>
    <el-card class="box-card">
        <el-alert title="下面输入要《添加商品》的信息" type="info" center show-icon />
        <el-steps :active="active" finish-status="success" align-center>
            <el-step title="基本信息" />
            <el-step title="商品静态属性" />
            <el-step title="商品动态属性" />
            <el-step title="商品图片" />
            <el-step title="商品内容" />
            <el-step title="完成" />
        </el-steps>

        <el-tabs tab-position="left" class="el-tabs" v-model="active" :before-leave="beforeLeave">
            <el-form :model="addForm" ref="addRef" :rules="addFormRules">
                <el-tab-pane label="基本信息" :name="0">
                    <el-form-item label="商品名称" prop="name">
                        <el-input v-model="addForm.name" />
                    </el-form-item>
                    <el-form-item label="商品价格" prop="price">
                        <el-input v-model="addForm.price" />
                    </el-form-item>
                    <el-form-item label="商品库存" prop="number">
                        <el-input v-model="addForm.number" />
                    </el-form-item>
                    <el-form-item label="商品权重" prop="weight">
                        <el-input v-model="addForm.weight" />
                    </el-form-item>
                    <el-form-item label="商品分类">
                        <el-cascader v-model="options.selectID" :options="options.data" :props="props" separator="  >  "
                            clearable style="margin-left:10px; width:300px" @change="changeSelect" />
                    </el-form-item>
                </el-tab-pane>
                <el-tab-pane label="商品静态属性" :name="1">
                    <el-form-item :label="s.name" v-for="s in attrData.static" :key="s.id">
                        <el-input v-model="s.val" />
                    </el-form-item>
                </el-tab-pane>
                <el-tab-pane label="商品动态属性" :name="2">
                    <el-form-item :label="s.name" v-for="s in attrData.dynamic" :key="s.id">
                        <el-checkbox-group v-model="s.val">
                            <el-checkbox :label="v" :value="v" name="type" v-for="(v, i) in s.val" :key="i" border />
                        </el-checkbox-group>
                    </el-form-item>
                </el-tab-pane>
                <el-tab-pane label="商品图片" :name="3">
                    <el-upload v-model:file-list="fileList" class="upload-demo" :action="base.baseURL + base.upload_img"
                        :on-success="handlesuccess" list-type="picture" :on-remove="handleRemove"
                        :on-preview="handlePreview">
                        <el-button type="primary">点击上传图片</el-button>
                    </el-upload>
                </el-tab-pane>
                <el-tab-pane label="商品内容" :name="4">
                    <EditorComponent @onDataEvent="getDataHandler"></EditorComponent>
                    <el-button @click="addProduct">提交表单</el-button>
                </el-tab-pane>
            </el-form>
        </el-tabs>
    </el-card>
    <el-dialog v-model="preDialogVisible" title="图片预览" width="500" :before-close="handleClose">
        <img :src="preImage.url" :alt="preImage.name" class="pre_imag">
    </el-dialog>
</template>

<script setup>
import { ArrowRight } from '@element-plus/icons-vue'
import { reactive, ref, onMounted } from 'vue'
import api from '../api/index.js'
import { ElMessage } from 'element-plus'
import base from '../api/base.js'
import EditorComponent from '@/components/EditorComponent.vue'
import { useRouter } from 'vue-router'

onMounted(() => {
    get_opitions()
})

// 获取选择器的数据
const get_opitions = () => {
    api.get_category(3).then(res => {
        options.data = res.data.data
    })
}
const active = ref(0)
// 定义一个表单对象
const addForm = reactive({
    name: '',
    price: '',
    number: '',
    weight: '',
    cid_one: null,
    cid_two: null,
    cid_three: null,
    pics: [],     // 储存上传图片的url地址
    introduce: null,
    attr_static: [],
    attr_dynamic: []
})
// 定义表单验证规则
const addFormRules = reactive({
    name: [
        { required: true, message: '请输入商品名称', trigger: 'blur' },
        { min: 2, max: 10, message: '长度在 2 到 10 个字符', trigger: 'blur' }
    ],
    price: [
        { required: true, message: '请输入商品价格', trigger: 'blur' },
        { type: 'number', message: '请输入数字值', trigger: 'blur', transform: (value) => Number(value) }
    ],
    number: [
        { required: true, message: '请输入商品库存', trigger: 'blur' },
        { type: 'number', message: '请输入数字值', trigger: 'blur', transform: (value) => Number(value) }
    ],
    weight: [
        { required: true, message: '请输入商品权重', trigger: 'blur' },
        { type: 'number', message: '请输入数字值', trigger: 'blur', transform: (value) => Number(value) }
    ]
})

// 创建表单对象
const addRef = ref(null)
// 级联选择器的参数
const props = {
    expandTrigger: 'hover',
    label: 'name',
    value: 'id'
}
// 定义级联选择器的数据
const options = reactive({
    data: [],
    selectID: null
})
// 定义储存属性数据
const attrData = reactive({
    static: [],
    dynamic: []
})
// 定义一个上传图片的数组对象
const fileList = ref([])
// 定义图片预览对话框的显示
const preDialogVisible = ref(false)
// 定义图片预览的对象
const preImage = reactive({
    url: '',
    name: '',
})
// 定义路由
const router = useRouter()

const changeSelect = (value) => {
    // console.log(value);
    // 判断是否选择商品
    if (options.selectID) {
        if (options.selectID.length == 3) {
            // 更新表单分类的id
            addForm.cid_one = options.selectID[0],
                addForm.cid_two = options.selectID[1],
                addForm.cid_three = options.selectID[2]
        }
    }
    // 测试addForm的数据
    // console.log(addForm);
}
// 定义标签切换时的事件
const beforeLeave = (activeName, oldActiveName) => {
    // 判断是否选择了第三级分类
    if (options.selectID) {
        if (options.selectID.length == 3) {
            // 调用获取属性的接口
            // 获取静态属性
            getAttr(options.selectID[2], 'static')
            // 获取动态属性
            getAttr(options.selectID[2], 'dynamic')
            return true
        }
    }
    // 提示没有选中分类
    ElMessage({
        type: 'warning',
        message: '请选择商品分类'
    })
    return false
}
const getAttr = (s_key, s_type) => {
    if (s_type == 'static') {
        api.get_attr_by_category(s_key, s_type).then(res => {
            attrData.static = res.data.data
            // console.log(attrData.static);
        })
    } else if (s_type == 'dynamic') {
        api.get_attr_by_category(s_key, s_type).then(res => {
            // 遍历每个动态属性的值
            res.data.data.forEach(item => {
                // 将动态属性的值转换为数组
                item.val = item.val ? item.val.split(',') : []
            })
            attrData.dynamic = res.data.data
        })
    }
}
// 图片上传成功反馈函数
const handlesuccess = (response, uploadFile, uploadFiles) => {
    // console.log(response,uploadFile,uploadFiles);
    if (response.status == 200) {
        // 提示上传成功
        ElMessage({
            type: 'success',
            message: response.msg
        })
        // 将图片地址添加到addForm中
        addForm.pics.push(response.data.path)
    } else {
        // 提示上传失败
        ElMessage({
            type: 'danger',
            message: response.msg
        })

    }
}
// 图片删除事件
const handleRemove = (uploadFile, uploadFiles) => {
    // 定义要删除的路径
    let removePath = uploadFile.response.data.path
    // 定义索引,获取要删除图片地址的索引
    let removeIndex = addForm.pics.indexOf(removePath)
    console.log('删除前：' + addForm.pics);
    // 删除图片地址
    addForm.pics.splice(removeIndex, 1)
    console.log('索引：' + removeIndex, '删除后：' + addForm.pics);
}
// 图片预览事件
const handlePreview = (uploadFile) => {
    console.log(uploadFile);
    // 图片预览
    preDialogVisible.value = true
    // 图片地址和名称
    preImage.url = uploadFile.response.data.url
    preImage.name = uploadFile.name
}
// 定义编辑器内容事件
const getDataHandler = (value) => {
    addForm.introduce = value
}
// 定义提交表单事件
const addProduct = () => {
    // 将属性绑定到addForm中
    addForm.attr_static = attrData.static
    addForm.attr_dynamic = attrData.dynamic
    console.log(addForm);
    // 调用添加商品接口
    api.add_product(addForm).then(res => {
        // 判断是否添加成功
        if (res.data.status == 200) {
            ElMessage({
                type: 'success',
                message: res.data.msg,
            })
            // 跳转到商品列表页面
            router.push('/product_list')
        } else {
            ElMessage({
                type: 'warning',
                message: res.data.msg,
            })
        }
    })
}
</script>

<style scoped>
.box-card {
    margin-top: 15px;
}

.el-tabs {
    margin-top: 20px;
}

.pre_imag {
    width: 100%
}
</style>