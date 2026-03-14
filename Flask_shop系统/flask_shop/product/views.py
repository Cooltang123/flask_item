import hashlib
from time import time

from flask_restful import Resource,reqparse
from flask import request,current_app
from flask_shop.product import product_api,product_bp

from flask_shop import models,db

class Products(Resource):
    def post(self):
        """
        添加商品
        """
        try:
            # 创建解析器
            parse = reqparse.RequestParser()
            # 添加参数
            parse.add_argument('name',type=str,required=True)
            parse.add_argument('price',type=int,help="商品价格不能为空")
            parse.add_argument('number',type=int)
            parse.add_argument('introduce',type=str)
            parse.add_argument('weight',type=int)
            parse.add_argument('cid_one',type=int)
            parse.add_argument('cid_two',type=int)
            parse.add_argument('cid_three',type=int)

            parse.add_argument('pics',type=list,location='json',default=[])
            parse.add_argument('attr_static',type=list,location='json', default=[])
            parse.add_argument('attr_dynamic',type=list,location='json', default=[])
            # 参数解析
            args = parse.parse_args()
            # 创建商品对象
            product = models.Product(
                name=args.get('name'),
                price=args.get('price'),
                number=args.get('number'),
                weight=args.get('weight'),
                introduce=args.get('introduce'), 
                cid_one = args.get('cid_one'),
                cid_two = args.get('cid_two'),
                cid_three= args.get('cid_three')
                )
            # 提交事务
            db.session.add(product)
            db.session.commit()

            # 增加商品的图片
            for p in args.get('pics'):
                pic = models.Picture(path=p,pid=product.id)
                db.session.add(pic)

            # 增加商品的静态属性
            for a in args.get('attr_static'):
                attr = models.ProductAttr(pid=product.id,
                                        aid=a.get('id'),
                                        val=a.get('val'),
                                        _type='static')
                db.session.add(attr)
            # 增加商品的动态属性
            for a in args.get('attr_dynamic'):
                attr = models.ProductAttr(pid=product.id,
                                        aid=a.get('id'),
                                        val=','.join(a.get('val',[])),
                                        _type='dynamic')
                db.session.add(attr)
            # 提交事务
            db.session.commit()
            # 返回结果
            return {'status':200,'msg':'商品添加成功'}
        except Exception as e:
            print(e)
            return {'status':500,'msg':'商品添加失败'}
        
    def get(self):
        """
        获取商品列表
        """
        # 创建参数解析器
        parse = reqparse.RequestParser()
        # 添加参数
        parse.add_argument('name',type=str,location='args')
        # 解析参数
        args = parse.parse_args()
        # 获取参数
        name = args.get('name')
        # 根据name是否有值，来决定查询所有商品还是根据name查询商品
        if name:
            product_list = models.Product.query.filter(models.Product.name.like(f'%{name}%')).all()
        else:
            product_list = models.Product.query.all()
        return {
            'status':200,
            'msg':"获取商品列表成功",
            'data':[ p.to_dict() for p in product_list]
        }
    
product_api.add_resource(Products,'/products/')

class Product(Resource):
    def delete(self,id):
        """
        删除商品
        """
        try:
            # 1.根据id查询商品
            product = models.Product.query.get(id)
            if(product):
                # 2. 先删除关联的图片
                models.Picture.query.filter_by(pid=id).delete()
                # 3. 再删除关联的属性
                models.ProductAttr.query.filter_by(pid=id).delete()
                # 删除商品
                db.session.delete(product)
                # 提交事务
                db.session.commit()
            return {'status':200,'msg':"删除成功"}
        except Exception as e:
            print(e)
            return {'status':500,'msg':'删除商品失败'}

product_api.add_resource(Product,'/product/<int:id>/')

@product_bp.route('/upload_img/',methods=['POST'])
def upload_img():
    """
    上传图片
    """
    # 获取图片
    img_file = request.files.get('file')
    # 判断图片是否存在
    if(not img_file):
        return {'sattus':500,'msg':'图片不存在'}
    # 判断图片类型是否可上传
    if allowed_img(img_file.filename):
        # 保存图片  文件名重复问题
        # 获取文件保存路径
        folder = current_app.config.get('UPLOAD_FOLDER')
        # 打印
        print(folder)
        # 生成文件名
        file_name = md5_file() + '.' + img_file.filename.rsplit('.',1)[1]
        # 打印
        print(file_name)
        # 保存文件
        img_file.save(f'{folder}/{file_name}')
        
        # 封装数据
        data = {
            'path' : f'static/upload/{file_name}',
            'url' : f'http://127.0.0.1:5000/static/upload/{file_name}'
        }
        # 返回结果
        return {'status':200,'msg':'上传文件成功','data':data}
    else:
        return {'status':500,'msg':'图片类型不允许上传'}

def allowed_img(filename):
    """
    判断文件名是否允许的文件名
    :param filename: 文件名    1.png   aaa.jpg
    """
    # 获取文件的后缀
    suffix = filename.rsplit('.',1)[1]
    if '.' in filename:
        # 判断文件的后缀是否在允许上传的文件类型中
        if suffix in current_app.config.get('ALLOWED_EXTENSIONS'):
            return True
        return False
    else:
        return False
    
def md5_file():
    """
    通过md5算法，对时间戳加密，返回字符串
    """
    # 创建一个hashlib对象
    md5 = hashlib.md5()
    # 获取当前时间戳
    timestamp = str(time())
    # 对时间戳进行加密
    md5.update(timestamp.encode())
    # 获取加密后的字符串
    file_name = md5.hexdigest()
    return file_name
