from flask import Blueprint
from flask_restful import Api

# 创建蓝图对象
category_bp = Blueprint('category',__name__)
# 创建api对象
category_api = Api(category_bp)

attribute_bp= Blueprint('attribute',__name__)
# 创建api对象
attribute_api = Api(attribute_bp)

from . import views

