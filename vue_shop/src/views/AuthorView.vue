<template>
    <!-- 导航 -->
    <el-breadcrumb :separator-icon="ArrowRight">
        <el-breadcrumb-item :to="{ path: '/' }">home</el-breadcrumb-item>
        <el-breadcrumb-item>权限管理</el-breadcrumb-item>
        <el-breadcrumb-item>角色列表</el-breadcrumb-item>
    </el-breadcrumb>

    <el-card class="box-card">
        <!-- 添加角色 -->
        <el-row>
            <el-button type="primary" :icon="CirclePlus">添加角色</el-button>
        </el-row>
        <el-row>
            <el-table :data="tableData.roleList" stripe class="table">
                <el-table-column type="expand">
                    <template #default="scope">
                        <el-row v-for="(m, i) in scope.row.menus" :key="m.id"
                            :class="['padding-l100 bottom', i === 0 ? 'top' : '']">
                            <el-col :span="4"><el-tag class="margin-t10 margin-b10" type="primary" closable
                                    @close="removeMenu(scope.row, m.id)">{{ m.name }}</el-tag></el-col>
                            <el-col :span="1"><el-icon class="margin-t15 margin-b10">
                                    <CaretRight />
                                </el-icon></el-col>
                            <el-col :span="19"><el-tag class="margin-t10 margin-b10" type="success"
                                    v-for="cm in m.children" :key="cm.id" closable
                                    @close="removeMenu(scope.row, cm.id)">{{ cm.name }}</el-tag></el-col>
                        </el-row>
                    </template>
                </el-table-column>
                <el-table-column prop="id" label="id" width="80" />
                <el-table-column prop="name" label="名称" width="170" />
                <el-table-column prop="desc" label="详细" width="250" />
                <el-table-column label="操作" width="250">
                    <template #default="scope">
                        <el-button size="small">编辑</el-button>
                        <el-button type="primary" size="small" @click="showMenuDialog(scope.row)">分配权限</el-button>
                        <el-button type="danger" size="small">删除</el-button>
                    </template>
                </el-table-column>
            </el-table>
        </el-row>
    </el-card>
    <!-- 分配权限对话框 -->
    <el-dialog v-model="menudialogVisible" title="分配权限" width="500" :before-close="handleClose">
        <el-tree show-checkbox style="max-width: 600px" :data="menuList" :props="menuProps"
            @node-click="handleNodeClick" node-key="id" ref="treeRef" default-expand-all="true" />
        <template #footer>
            <div class="dialog-footer">
                <el-button @click="menudialogVisible = false">取消</el-button>
                <el-button type="primary" @click="sumbitMenu()">
                    确认
                </el-button>
            </div>
        </template>
    </el-dialog>
</template>
<script setup>
import { ArrowRight, CirclePlus } from '@element-plus/icons-vue'
import api from '@/api/index.js';
import { nextTick, onMounted, reactive, ref } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'

const tableData = reactive({
    roleList: []
})
let menudialogVisible = ref(false)
let menuList = reactive([])
const menuProps = {
    children: 'children',
    label: 'name',
}
let KeyList = reactive([])
const treeRef = ref(null)
let rid = ref(null)

// 组件加载完成后
onMounted(() => {
    get_roles()
    getMenuList()
})

const get_roles = () => {
    api.get_roles_list().then(res => {
        tableData.roleList = res.data.data
    })
}
// 删除角色权限
const removeMenu = (row, mid) => {
    ElMessageBox.confirm(
        '确认要删除该角色的权限?',
        '提示',
        {
            confirmButtonText: '确认',
            cancelButtonText: '取消',
            type: 'warning',
            appendToBody: true
        }
    )
        .then(() => {
            ElMessage({
                type: 'success',
                message: '删除成功',
            })
            console.log(row);
            console.log(mid);
            api.del_role_menu(row.id, mid).then(res => {
                console.log(res);
                get_roles()

            })
        })

        .catch(() => {
            ElMessage({
                type: 'info',
                message: '已取消删除',
            })
        })
}
// 分配权限操作
const showMenuDialog = (row) => {
    menudialogVisible.value = true
    // 初始化KeyList
    KeyList = []
    // 获取1级菜单
    row.menus.forEach(m => {
        // 获取2级菜单
        m.children.forEach(cm => {
            // 记录选中的菜单id
            KeyList.push(cm.id)
        })
    });
    // 查看有选中的id
    console.log(KeyList);
    nextTick(() => {
        treeRef.value.setCheckedKeys(KeyList)
    }
    )
    // 给角色id赋值
    rid.value = row.id

}
const getMenuList = () => {
    api.get_menu().then(res => {
        menuList = res.data.data
        // console.log(res)
    })
}

// 分配权限
const sumbitMenu = () => {
    let mids = [
        treeRef.value.getCheckedKeys(),
        treeRef.value.getHalfCheckedKeys()
    ]
    mids = mids.join(',')
    // console.log(mids);
    // console.log(rid.value);
    api.set_menu(rid.value,{'mids':mids}).then(res=>{
        
        get_roles()
        menudialogVisible.value = false
    })
} 
</script>
<style scoped>
.box-card {
    margin-top: 20px;
}

.padding-l100 {
    padding-left: 80px;
}

.top {
    border-top: 1px solid #eee;
}

.bottom {
    border-bottom: 1px solid #eee;
}

.margin-t10 {
    margin: 10px;
}

.margin-t15 {
    margin-top: 15px;
}

.margin-b10 {
    margin-bottom: 10px;
}
</style>