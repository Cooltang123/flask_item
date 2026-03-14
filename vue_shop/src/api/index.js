
import axios from "../utils/rquest.js";         // 引入封装好的axios
import base from "./base";                      // 引入接口列表

const api = {
    // 登陆功能
    login(params){
        return axios.post(base.baseURL+base.login ,params)
    },
    // 测试
    test_response(params){
        return axios.get(base.baseURL+base.test_response,params)
    },
    // 获取菜单
    get_menu(params){
        return axios.get(base.baseURL+base.get_menu,params)
    },
    get_menu_list(params){
        return axios.get(base.baseURL+base.get_menu_list,params)
    },
    // 获取用户列表
    get_user_list(params){
        return axios.get(base.baseURL+base.get_user_list,params)
    },
    // 添加用户
    add_user(params){
        return axios.post(base.baseURL+base.get_user_list,params)
    },
    // 根据id获取用户信息
    get_user_by_id(id){
        return axios.get(base.baseURL+base.get_user_by_id+id+'/')
    },
    // 根据id修改用户信息
    edit_user(id,params){
        return axios.put(base.baseURL+base.edit_user+id+'/',params)
    },
    // 根据id删除用户
    delete_user(id){
        return axios.delete(base.baseURL+base.delete_user+id+'/')
    },
    // 重置用户密码
    reset_user_pwd(id){
        return axios.get(base.baseURL+base.reset_user_pwd+id+'/')
    },
    // 获取角色列表
    get_roles_list(params){
        return axios.get(base.baseURL+base.get_roles_list)
    },
    // 删除角色菜单
    del_role_menu(rid,mid){
        return axios.get(base.baseURL+base.del_role_menu+rid+'/'+mid+'/')
    },
    // 角色分配权限
    set_menu(rid,params){
        return axios.post(base.baseURL+base.set_menu+rid+'/',params)
    },
    // 获取商品分类
    get_category(level,params){
        return axios.get(base.baseURL+base.get_category+'?'+'level='+level,params)
    },
    add_category(params){
        return axios.post(base.baseURL+base.add_category,params)  
    },
    get_attr_by_category(cid,_type,params){
        return axios.get(base.baseURL+base.get_attr_by_category+'?cid='+cid+'&_type='+_type,params)
    },
    add_attribute(params){
        return axios.post(base.baseURL+base.add_attribute,params)
    },
    add_attr_value(id,params){
        return axios.put(base.baseURL+base.add_attr_value+id+'/',params)
    },
    get_product_list(name){
        if(name){
            return axios.get(base.baseURL+base.get_product_list+'?name='+name)
        }
        else{
            return axios.get(base.baseURL+base.get_product_list)
        }
    },
    delete_product(id){
        return axios.delete(base.baseURL+base.delete_product+id+'/')
    },
    add_product(params){
        return axios.post(base.baseURL+base.add_product,params)
    },
    get_order_list(name){
        if(name){
            return axios.get(base.baseURL+base.get_order_list+'?name='+name)
        }
        else{
            return axios.get(base.baseURL+base.get_order_list)
        }
    },
    get_express(id){
        return axios.get(base.baseURL+base.get_express+id+'/')
    },
    get_cate_group(params){
        return axios.get(base.baseURL+base.get_cate_group,params)
    },
    }


export default api