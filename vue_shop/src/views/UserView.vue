<template>
    <el-breadcrumb :separator-icon="ArrowRight">
        <el-breadcrumb-item :to="{ path: '/' }">home</el-breadcrumb-item>
        <el-breadcrumb-item>用户管理</el-breadcrumb-item>
        <el-breadcrumb-item>用户列表</el-breadcrumb-item>
    </el-breadcrumb>

    <el-card class="box-card">
        <el-row :gutter="10">
            <el-col :span="8">
                <el-input v-model="user_data.queryName" placeholder="请输入要搜索的账号" class="input-with-select">
                    <template #append>
                        <el-button :icon="Search" @click="searchUser()" />
                    </template>
                </el-input>
            </el-col>
            <el-col :span="1">
                <el-button type="primary" :icon="CirclePlus" @click="addDialogVisible = true">增加用户</el-button>
            </el-col>
        </el-row>

        <el-row>
            <el-table :data="user_data.tableData" stripe class="table">
                <el-table-column prop="id" label="id" width="50" />
                <el-table-column prop="name" label="账号" width="100" />
                <el-table-column prop="nick_name" label="昵称" width="100" />
                <el-table-column prop="phone" label="手机号" width="130" />
                <el-table-column prop="email" label="邮箱" width="150" />
                <el-table-column prop="role_name" label="角色" width="100" />
                <el-table-column label="操作">
                    <template #default="scope">
                        <el-button size="small" @click="handleEdit(scope.$index, scope.row)">
                            Edit
                        </el-button>
                        <el-button size="small" type="danger" @click="handleDelete(scope.$index, scope.row)">
                            Delete
                        </el-button>
                        <el-button size="small" type="success" plain @click="handleReset(scope.$index, scope.row)">
                            Reset
                        </el-button>
                    </template>
                </el-table-column>
            </el-table>
        </el-row>

        <el-pagination v-model:current-page="user_data.pageNum" v-model:page-size="user_data.pageSize"
            :page-sizes="pageSize" :small="small" :disabled="disabled" :background="background"
            layout="total, sizes, prev, pager, next, jumper" :total="user_data.total" @size-change="handleSizeChange"
            @current-change="handleCurrentChange" class="table" />
    </el-card>

    <!-- 增加用户对话框 -->
    <el-dialog v-model="addDialogVisible" title="增加用户" width="500" :before-close="addFormRest">
        <el-form :model="user_form" :rules="user_rules" ref="addFormRef">
            <el-form-item label="账号" :label-width="formLabelWidth" prop="name">
                <el-input v-model="user_form.name" autocomplete="off" />
            </el-form-item>
            <el-form-item label="密码" :label-width="formLabelWidth" prop="pwd">
                <el-input v-model="user_form.pwd" autocomplete="off" />
            </el-form-item>
            <el-form-item label="确认密码" :label-width="formLabelWidth" prop="real_pwd">
                <el-input v-model="user_form.real_pwd" autocomplete="off" />
            </el-form-item>
            <el-form-item label="昵称" :label-width="formLabelWidth" prop="nick_name">
                <el-input v-model="user_form.nick_name" autocomplete="off" />
            </el-form-item>
            <el-form-item label="手机号" :label-width="formLabelWidth" prop="phone">
                <el-input v-model="user_form.phone" autocomplete="off" />
            </el-form-item>
            <el-form-item label="邮箱" :label-width="formLabelWidth" prop="email">
                <el-input v-model="user_form.email" autocomplete="off" />
            </el-form-item>
            <el-form-item label="角色" :label-width="formLabelWidth" prop="role_id">
                <el-select v-model="user_form.role_id"  placeholder="请选择角色">
                    <el-option :label="r.name" :value="r.id" v-for="r in roles" :key="r.id"/>
                </el-select>
            </el-form-item>
        </el-form>
        <template #footer>
            <div class="dialog-footer">
                <el-button @click="addFormRest(addFormRef)">取消</el-button>
                <el-button type="primary" @click="addUser(addFormRef)">
                    确定
                </el-button>
            </div>
        </template>
    </el-dialog>
    <!-- 编辑用户对话框 -->
    <el-dialog v-model="editDialogVisible" title="编辑用户" width="500">
        <el-form :model="edit_form"  ref="editFormRef">
            <el-form-item label="账号" :label-width="formLabelWidth" prop="name">
                <el-input v-model="edit_form.name" autocomplete="off" disabled />
            </el-form-item>
            <el-form-item label="昵称" :label-width="formLabelWidth" prop="nick_name">
                <el-input v-model="edit_form.nick_name" autocomplete="off" />
            </el-form-item>
            <el-form-item label="手机号" :label-width="formLabelWidth" prop="phone">
                <el-input v-model="edit_form.phone" autocomplete="off" />
            </el-form-item>
            <el-form-item label="邮箱" :label-width="formLabelWidth" prop="email">
                <el-input v-model="edit_form.email" autocomplete="off" />
            </el-form-item>
            <!-- 增加角色下拉框 -->
            <el-form-item label="角色" :label-width="formLabelWidth" prop="role_id">
                <el-select v-model="edit_form.role_id"  placeholder="请选择角色">
                    <el-option :label="r.name" :value="r.id" v-for="r in roles" :key="r.id"/>
                </el-select>
            </el-form-item>
        </el-form>
        <template #footer>
            <div class="dialog-footer">
                <el-button @click="editDialogVisible = false">取消</el-button>
                <el-button type="primary" @click="editUser(editFormRef)">
                    确定
                </el-button>
            </div>
        </template>
    </el-dialog>
    <!-- 删除用户对话框 -->
    <el-dialog v-model="deleteDialogVisible" title="删除用户" width="500">
        <span>确定删除账号: {{ remove_form.name }}, 昵称: {{ remove_form.nick_name }} 的用户吗？</span>
        <template #footer>
            <div class="dialog-footer">
                <el-button @click="deleteDialogVisible = false">取消</el-button>
                <el-button type="primary" @click="deleteUser">
                    确定
                </el-button>
            </div>
        </template>
    </el-dialog>
    <!-- 重置密码对话框 -->
    <el-dialog v-model="resetDialogVisible" title="密码重置" width="500">
        <span>确定重置账号: {{ reset_form.name }}, 昵称: {{ reset_form.nick_name }} 的用户吗？</span>
        <template #footer>
            <div class="dialog-footer">
                <el-button @click="resetDialogVisible = false">取消</el-button>
                <el-button type="primary" @click="resetUser">
                    确定
                </el-button>
            </div>
        </template>
    </el-dialog>
</template>

<script setup>
import { ArrowRight, Search, CirclePlus } from '@element-plus/icons-vue'
import api from '@/api/index.js'
import { onMounted, reactive, ref } from 'vue'


const user_data = reactive({
    tableData: [],  // 存储当前页的用户列表数据
    total: 10,     // 总数据条数（默认值为10）
    pageNum: 1,    // 默认当前页面数是 1
    pageSize: 2,   // 默认页面数据最多为 2
    queryName: ''
})

const user_form = reactive({
    name: null,
    pwd: null,
    real_pwd: null,
    nick_name: null,
    phone: null,
    email: null,
    role_id:null,
})

let edit_form = reactive({
    name: null,
    nick_name: null,
    phone: null,
    email: null,
    role_id:null,
})

let remove_form = reactive({
    id: null,
    name: null,
    nick_name: null
})

let reset_form = reactive({
    id: null,
    name: null,
    nick_name: null
})

// 定义验证确认密码的规则
const validatePass2 = (rule, value, callback) => {
    if (value === '') {
        callback(new Error('请输入确认密码'))
    } else if (value !== user_form.pwd) {
        callback(new Error("2次密码不一致!"))
    } else {
        callback()
    }
}
// 定义验证手机号的规则
const validatePhone = (rule, value, callback) => {
    if (value === '') {
        callback(new Error('请输入手机号'))
    } else if (!/^(13[0-9]|14[01456879]|15[0-35-9]|16[2567]|17[0-8]|18[0-9]|19[0-35-9])\d{8}$/.test(value)) {
        callback(new Error("手机号格式不正确!"))
    } else {
        callback()
    }
}
// 定义验证邮箱号的规则
const validateEmail = (rule, value, callback) => {
    if (value === '') {
        callback(new Error('请输入邮箱号'))
    } else if (!/^([A-Za-z0-9_\-\.])+@([A-Za-z0-9_\-\.])+\.[A-Za-z]{2,4}$/.test(value)) {
        callback(new Error("邮箱号格式不正确!"))
    } else {
        callback()
    }
}
// 校验用户表单数据
const user_rules = reactive({
    name: [
        { required: true, message: '请输入用户名', trigger: 'blur' },
        { min: 3, max: 5, message: '长度在3 到 5个字符', trigger: 'blur' },
    ],
    pwd: [
        { required: true, message: '请输入密码', trigger: 'blur' },
        { min: 3, max: 5, message: '长度在3 到 5个字符', trigger: 'blur' },
    ],
    real_pwd: [
        { required: true, message: '请输入确认密码', trigger: 'blur' },
        { validator: validatePass2, trigger: 'blur' }
    ],
    nick_name: [
        { required: true, message: '请输入昵称', trigger: 'blur' },
        { min: 1, max: 5, message: '长度在1 到 5个字符', trigger: 'blur' },
    ],
    phone: [
        { validator: validatePhone, trigger: 'blur' }
    ],
    email: [
        { validator: validateEmail, trigger: 'blur' }
    ]
})
// 存储可选的每页条数（供分页组件的下拉选择框使用）
let pageSize = ref([1, 2, 5, 10])
const small = ref(false)
const background = ref(false)
const disabled = ref(false)
const addDialogVisible = ref(false)
const addFormRef = ref(null)
const formLabelWidth = '80px'
const editDialogVisible = ref(false)
const editFormRef = ref(null)
let UserId = ref(0)
const deleteDialogVisible = ref(false)
const resetDialogVisible = ref(false)
let roles = ref([])

// 组件挂载到DOM后，自动加载第一页数据
onMounted(() => {
    get_user_list()
    get_roles()
})

const get_user_list = () => {
    // 构建分页参数：当前页码（pnum）和每页条数（psize
    let params = {
        'pnum': user_data.pageNum,
        'psize': user_data.pageSize,
        'name': user_data.queryName
    }
    // 调用API接口，传递分页参数
    api.get_user_list({ params }).then(res => {
        // 更新用户列表数据
        user_data.tableData = res.data.data.data
        // 更新分页数据总数
        user_data.total = res.data.data.total
    })
}


const handleSizeChange = (val) => {
    // val 是用户选择的新每页条数（如从2条改成5条）
    user_data.pageSize = val // 修改每页显示多少条数据
    // 重新获取用户列表数据、
    get_user_list()
}
const handleCurrentChange = (val) => {
    // val 是用户点击的新页码（如从第1页跳到第3页）
    user_data.pageNum = val     // 修改显示第几条数据
    // 重新获取用户列表数据
    get_user_list()
}

const searchUser = () => {
    // 初始化查询页面数
    user_data.pageNum = 1
    // 重新获取用户列表数据
    get_user_list()
}

const addFormRest = () => {
    // 重置表单
    addFormRef.value.resetFields()
    // 关闭对话框
    addDialogVisible.value = false
}

// 添加用户
const addUser = (formref) => {
    formref.validate((valid) => {
        if (valid) {
            console.log('验证成功，可以提交表单')
            api.add_user(user_form).then(res => {
                if (res.data.status == 200) {
                    // 根据响应的结果进行处理
                    ElMessage({
                        message: res.data.msg,
                        type: 'success',
                    })
                    // 重置表单
                    addFormRest()
                    // 重新获取用户列表数据
                    get_user_list()
                } else {
                    ElMessage({
                        message: res.data.msg,
                        type: 'error',
                    })
                }
            })
        } else {
            console.log('验证失败')
            return false
        }
    })
}
// 编辑用户信息
const handleEdit = (index, row) => {
    // 显示编辑用户对话框
    editDialogVisible.value = true
    // edit_form = row     // 把当前行的是数据赋值给编辑表单
    // 从数据库获取当前用户的数据
    api.get_user_by_id(row.id).then(res => {
        edit_form.name = res.data.data.name
        edit_form.nick_name = res.data.data.nick_name
        edit_form.phone = res.data.data.phone
        edit_form.email = res.data.data.email
        edit_form.role_id = res.data.data.role_id
    })
    UserId.value = row.id
}

const editUser = (formref) => {
    formref.validate((valid) => {
        if (valid) {
            console.log('验证成功，可以提交表单')
            api.edit_user(UserId.value, edit_form).then(res => {
                if (res.data.status == 200) {
                    // 根据响应的结果进行处理
                    ElMessage({
                        message: res.data.msg,
                        type: 'success',
                    })
                    editDialogVisible.value = false
                    get_user_list()
                } else {
                    ElMessage({
                        message: res.data.msg,
                        type: 'error',
                    })
                }
            })
        } else {
            console.log('验证失败')
            return false
        }
    })
}
// 删除用户控制器
const handleDelete = (index, row) => {
    deleteDialogVisible.value = true
    remove_form.id = row.id
    remove_form.name = row.name
    remove_form.nick_name = row.nick_name
}
// 删除用户操作
const deleteUser = () => {
    api.delete_user(remove_form.id).then(res => {
        if (res.data.status == 200) {
            // 根据响应的结果进行处理
            ElMessage({
                message: res.data.msg,
                type: 'success',
            })
            deleteDialogVisible.value = false
            get_user_list()
        } else {
            ElMessage({
                message: res.data.msg,
                type: 'error',
            })
        }
    })
}
// 重置密码控件
const handleReset = (index, row) => {
    resetDialogVisible.value = true
    reset_form.id = row.id
    reset_form.name = row.name
    reset_form.nick_name = row.nick_name
}
// 重置用户操作
const resetUser = () => {
    // 请求重置密码的API调用
    api.reset_user_pwd(reset_form.id).then(res => {
        if (res.data.status == 200) {
            // 根据响应的结果进行处理
            ElMessage({
                message: res.data.msg,
                type: 'success',
            })
            resetDialogVisible.value = false
            get_user_list()
        } else {
            ElMessage({
                message: res.data.msg,
                type: 'error',
            })
        }
    })
}
// 获取角色列表
const get_roles =()=>{
        api.get_roles_list().then(res=>{
            roles = res.data.data
        })
    }
</script>

<style scoped>
.box-card {
    margin-top: 20px;
}

.table {
    margin-top: 10px;
}
</style>