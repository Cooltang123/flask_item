from flask_restful import Resource,reqparse

from flask_shop import models,db
from flask_shop.order import order_api

class Orders(Resource):
    def get(self):
        """
        获取订单列表
        """
        # 定义参数解析器
        parse = reqparse.RequestParser()
        # 添加参数
        """
        location='args' 表示从 URL 的查询字符串(query string)中获取该参数。
        """
        parse.add_argument('name',type=str,location='args')
        
        # 解析参数
        args = parse.parse_args()
        # 获取参数
        name = args.get('name')
        # 判断name是否有值
        if name:
            order_list = models.Order.query.filter(models.Order.user.like(f'%{name}%')).all()
        else:
            order_list = models.Order.query.all()
        return {
            'status':200,
            'msg':'获取订单列表成功',
            'data':[ o.to_dict() for o in order_list]
        }

order_api.add_resource(Orders,'/orders/')

class Order(Resource):
    def get(self,id):
        """
        根据用户id获取订单信息
        """
        order = models.Order.query.get(id)
        return {
            'status':200,
            'msg':'获取订单详情成功',
            'data':order.to_dict()
        }
        
order_api.add_resource(Order,'/order/<int:id>/')

class Expresses(Resource):
    def get(self,id):
        """
        查询物流信息
        params: id:  订单id
        """
        express = models.Express.query.filter(models.Express.oid==id).order_by(models.Express.update_time.desc()).all()
        return {
            'status':200,
            'msg':"获取物流信息成功",
            'data':[ e.to_dict() for e in express]
        }
    
order_api.add_resource(Expresses,'/expresses/<int:id>/')