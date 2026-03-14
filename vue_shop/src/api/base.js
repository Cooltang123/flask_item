// 存放所有的api接口地址
const base = {
    baseURL : 'http://127.0.0.1:5000',       // 服务器地址
    login : '/user/login/' ,                 // 登录地址
    test_response:'/user/test/',             // 测试响应的拦截器是否有效
    get_menu:'/menu/menus/?type_=tree',      // 获取菜单，以树形结构获取
    get_menu_list:'/menu/menus/',            // 获取菜单，以列表结构获取
    get_user_list:'/user/users/' ,           // 获取用户列表
    get_user_by_id:'/user/user/' ,           // 根据id获取单个用户信息
    edit_user:'/user/user/',                 // 根据id修改用户信息
    delete_user:'/user/user/' ,              // 删除用户
    reset_user_pwd:'/user/rest_pwd/',        // 重置密码
    get_roles_list:'/roles/',                // 获取角色列表 
    del_role_menu:'/role/',                  // 删除角色菜单     
    set_menu:'/role/',                       // 角色分配权限
    get_category:'/categories/',             // 获取商品分类
    add_category:'/categories/',             // 添加商品分类
    get_attr_by_category:'/attributes/',     // 根据种类id和_type获取属性列表
    add_attribute:'/attributes/',            // 添加属性
    add_attr_value:'/attribute/' ,           // 添加属性的值
    get_product_list:'/products/',           // 获取商品列表
    delete_product:'/product/',              //  根据id删除商品
    upload_img:'/upload_img/',               // 上传图片
    add_product:'/products/',                // 添加商品
    get_order_list:'/orders/',               // 获取订单列表
    get_express:'/expresses/',               // 获取物流信息
    get_cate_group:'/cate_group/',           // 获取分组数据
}
export default base