<template>
    <div class="main">
        <div class="login">
            <div class="logo">
                <img src="..\assets\logo.png" alt="">
            </div>
            <el-form :model="user" class="user_form" :rules="userRules" ref="userFormRef">
                <el-form-item prop="name">
                    <el-input v-model="user.name" placeholder="用户名" :prefix-icon="User" />
                </el-form-item>
                <el-form-item prop="pwd">
                    <el-input v-model="user.pwd" placeholder="密码" :prefix-icon="Lock" show-password />
                </el-form-item>
                <el-form-item class="btns">
                    <el-button type="primary" @click="submitForm(userFormRef)">登录</el-button>
                    <el-button type="success" color="green" @click="resetForm(userFormRef)">重置密码</el-button>
                </el-form-item>
            </el-form>
        </div>
    </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { Lock, User } from '@element-plus/icons-vue'
import api from '@/api/index.js'
import { useRouter } from 'vue-router'

// 定义表单数据
const user = reactive({
    name: 'tjz',
    pwd: '123'
})

// 定义表单验证规则
const userRules = reactive({
    name: [
        { required: true, message: '用户名不能为空', trigger: 'blur' },
        { min: 3, max: 8, message: '长度必须3--8', trigger: 'blur' },
    ],
    pwd: [
        { required: true, message: '密码不能为空', trigger: 'blur' }
    ]
})

// 创建路由对象
const router = useRouter()

// 定义表单ref
const userFormRef = ref(null)

// 定义重置密码方法
const resetForm = function (formref) {
    formref.resetFields()
}

// 定义表单提交方法
const submitForm = function (formref) {
    formref.validate((valid) => {
        if (valid) {
            console.log('验证成功，可以提交表单')
            api.login(user).then(res => {
                if (res.data.status == 200) {
                    // 根据响应的结果进行处理
                    ElMessage({
                        message: res.data.msg,
                        type: 'success',
                    })
                    // 记录登录的token值
                    sessionStorage.setItem('token',res.data.token)
                    // 登录成功后，跳转到主页 HomeView
                    router.push('/')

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

</script>

<!-- scoped代表样式只加载到该页面 -->
<style scoped>
.main {
    width: 100%;
    height: 100%;
    background-color: #009281;
    display: flex;
    justify-content: center;
    align-items: center;

}

.login {
    width: 450px;
    height: 300px;
    background-color: aliceblue;
    border-radius: 5px;
}

.logo {
    width: 150px;
    border: 1px solid #eee;
    margin: 0 auto;
    margin-top: -80px;
    padding: 5px;
    border-radius: 5px;
    box-shadow: 0 0 10px #ddd;

}

img {
    width: 100%;
    height: 100%;
}

.user_form {
    padding: 40px;
}

.btns {
    display: flex;
    justify-content: space-between;
}

.btns button {
    flex: 1;
}
</style>