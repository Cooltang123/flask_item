from flask_shop import create_app,db

from flask_cors import CORS

from flask_migrate import Migrate

app = create_app('develop')

CORS(app, supports_credentials=True) # 解决跨域问题

# 创建同步迁移文件 （哪个应用和那个数据库）
Migrate(app,db)

"""
flask db init # 初始化数据库，只执行一次
flask db migrate # 生成迁移文件
flask db upgrade # 执行迁移文件
$env:FLASK_APP="manager" 
D:/python_env/flask_shop/Scripts/Activate.ps1  # 激活虚拟环境
python .\manager.py runserve  # 运行python
"""

if __name__ == "__main__":
    app.run()