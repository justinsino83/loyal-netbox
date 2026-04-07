# Loyal NetBox

基于 NetBox v4.5.7 的定制版本，包含中文汉化和运维工具。

## 📦 内容说明

```
loyal-netbox/
├── docker/                     # Docker 配置
│   ├── docker-compose.yml      # Docker Compose 配置
│   └── postgres-init/          # PostgreSQL 初始化脚本
│       └── init-netbox-db.sql
├── docs/                       # 文档
│   ├── 操作手册.md              # 用户操作手册
│   └── 运维手册.md              # 运维人员手册
├── netbox/                     # NetBox 源码 (v4.5.7)
│   ├── netbox/                 # Django 项目配置
│   │   └── configuration.py    # 配置文件 (需自行创建)
│   ├── dcim/                   # 设备管理模块
│   ├── ipam/                   # IP 地址管理模块
│   ├── virtualization/         # 虚拟化模块
│   ├── vpn/                    # VPN 模块
│   ├── wireless/               # 无线模块
│   └── ...
├── README.md
└── .gitignore
```

## 🚀 快速开始

### Docker 部署 (推荐)

```bash
# 克隆仓库
git clone https://github.com/justinsino83/loyal-netbox.git
cd loyal-netbox

# 启动服务
docker-compose up -d

# 初始化数据库 (首次)
docker-compose exec netbox python manage.py migrate
docker-compose exec netbox python manage.py createsuperuser
docker-compose exec netbox python manage.py trace_paths
docker-compose exec netbox python manage.py collectstatic --noinput
docker-compose exec netbox python manage.py reindex --lazy

# 访问
open http://localhost:8000
```

### 本地部署 (Windows)

详细步骤请参考 [运维手册](docs/运维手册.md)。

```powershell
# 1. 安装依赖
# - Python 3.12+
# - PostgreSQL 16+
# - Git

# 2. 克隆仓库
git clone https://github.com/justinsino83/loyal-netbox.git
cd loyal-netbox/netbox

# 3. 创建虚拟环境
python -m venv venv
.\venv\Scripts\activate

# 4. 安装依赖
pip install -r requirements.txt
pip install psycopg2-binary

# 5. 配置
copy netbox\configuration_example.py netbox\configuration.py
# 编辑 configuration.py 设置数据库连接

# 6. 初始化
python manage.py migrate
python manage.py createsuperuser
python manage.py trace_paths
python manage.py collectstatic --noinput
python manage.py reindex --lazy

# 7. 启动
python manage.py runserver 0.0.0.0:8000
```

## 📚 文档

- [操作手册](docs/操作手册.md) - 面向最终用户，介绍如何使用 NetBox
- [运维手册](docs/运维手册.md) - 面向运维人员，介绍部署、维护和故障排查

## 🔧 定制功能

本版本包含以下定制：

1. **中文界面** - 已汉化大部分界面文字
2. **运维脚本** - 包含常用运维脚本
3. **Docker 支持** - 提供 Docker Compose 一键部署

## 🐛 问题反馈

如发现问题，请通过 GitHub Issues 反馈。

## 📄 许可证

本项目基于 [NetBox Community License](https://github.com/netbox-community/netbox/blob/develop/LICENSE.txt) 开源。

## 🔗 相关链接

- [NetBox 官方文档](https://docs.netbox.dev/)
- [NetBox GitHub](https://github.com/netbox-community/netbox)
- [NetBox 社区](https://github.com/netbox-community/netbox/discussions)
