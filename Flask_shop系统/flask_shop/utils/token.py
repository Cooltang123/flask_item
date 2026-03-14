"""
1. 要加密的数据
    userid
2. 加密的算法
    pip install pyjwt
3. 加密的密钥
    SECRET_KEY
"""
import jwt

from functools import wraps

from flask import current_app,request

import time
# 加密token
def generate_token(data):
    """
    data 要加密的数据 类型为字典
    """ 
    # 设置数据的过期时间，秒为单位
    data.update({'exp': time.time()+current_app.config['JWT_EXPIRATION_DELTA']})
    # 数据的加密  algorithm='HS256' 加密的算法
    token = jwt.encode(data,current_app.config['SECRET_KEY'],algorithm='HS256')
    return token

# 解密token
def verify_token(token):
    # 数据的解密
    try:
    #  这个algorithms='HS256'是个列表  解密的算法
        data = jwt.decode(token,current_app.config['SECRET_KEY'],algorithms=['HS256'])
    except Exception as e:
        return None
    return data

def login_required(view_func):
    @wraps(view_func)
    def verify_token_info(*args,**kwargs):
        # 获取用户传递来的token
        token = request.headers.get("token")
        # 解析 token
        if verify_token(token):
            return view_func(*args,**kwargs)
        else:
            return {'status':401,'msg':'token无效!!'}
    # 返回函数
    return verify_token_info
        

