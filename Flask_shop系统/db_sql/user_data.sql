INSERT into t_menus(id,name,level,path) VALUES (-1,'全部',0,NULL)


insert into t_menus(id,name,level,pid) values (1,'用户管理',1,-1)

insert into t_menus(id,name,level,pid) values (2,'权限管理',1,-1)

insert into t_menus(id,name,level,pid) values (3,'商品管理',1,-1)

insert into t_menus(id,name,level,pid) values (4,'订单管理',1,-1)

insert into t_menus(id,name,level,pid) values (5,'数据统计',1,-1)


insert into t_menus(id,name,level,path,pid) values (11,'用户列表',2,'/user_list',1)

insert into t_menus(id,name,level,path,pid) values (21,'角色列表',2,'/author_list',2)

insert into t_menus(id,name,level,path,pid) values (22,'权限列表',2,'/role_list',2)

insert into t_menus(id,name,level,path,pid) values (31,'商品列表',2,'/product_list',3)

insert into t_menus(id,name,level,path,pid) values (32,'分类列表',2,'/group_list',3)

insert into t_menus(id,name,level,path,pid) values (41,'订单列表',2,'/order_list',4)

insert into t_menus(id,name,level,path,pid) values (51,'统计列表',2,'/data_list',5)