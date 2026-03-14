from flask import Blueprint
from flask_restful import Api
# 创建蓝图对象
role_bp = Blueprint('role',__name__)
# 创建api对象
role_api = Api(role_bp)

from . import views
