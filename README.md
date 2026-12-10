# keshihua
影视剧口碑与市场分析可视化平台

Django + ECharts 实现的影视数据可视化大屏，包含 7 个统计接口与 6 张 DWS 统计表。

## 运行
1. 安装依赖：`pip install Django djangorestframework django-cors-headers pymysql`
2. 在 `backend/` 目录执行：`python manage.py runserver 0.0.0.0:8000`
3. 浏览器访问：http://127.0.0.1:8000/

## 内容
- `backend/`：Django 后端与统计接口
- `frontend/`：ECharts 大屏页面
- `code/`：数据生成与清洗脚本
- `data/`：影视原始数据
- `项目运行测试文档.md`：运行与测试说明
