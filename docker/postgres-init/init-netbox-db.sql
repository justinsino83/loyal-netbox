# NetBox PostgreSQL 数据库初始化脚本
# 用于 Docker 环境或全新 PostgreSQL 实例

# ============================================
# 1. 创建数据库用户和数据库
# ============================================

-- 创建 netbox 用户
CREATE USER netbox WITH PASSWORD 'netbox123';

-- 创建 netbox 数据库 (编码 UTF-8)
CREATE DATABASE netbox WITH OWNER netbox ENCODING 'UTF8' TEMPLATE template0;

-- 授予权限
GRANT ALL PRIVILEGES ON DATABASE netbox TO netbox;

-- 切换到 netbox 数据库
\c netbox netbox

-- ============================================
# 2. 创建必要的扩展
# ============================================

-- 启用 pg_trgm 扩展 (用于模糊搜索)
CREATE EXTENSION IF NOT EXISTS pg_trgm;

-- 启用 btree_gin 扩展 (用于 GIN 索引)
CREATE EXTENSION IF NOT EXISTS btree_gin;

-- 启用 hstore 扩展 (用于 JSON 字段)
CREATE EXTENSION IF NOT EXISTS hstore;

-- ============================================
# 3. 配置连接限制和参数
# ============================================

-- 设置最大连接数 (根据实际情况调整)
ALTER USER netbox CONNECTION LIMIT 100;

-- 设置默认搜索路径
ALTER USER netbox SET search_path TO public;

-- ============================================
# 4. 验证安装
# ============================================

-- 验证扩展
SELECT extname, extversion FROM pg_extension WHERE extname IN ('pg_trgm', 'btree_gin', 'hstore');

-- 验证数据库
SELECT datname, datowner, encoding FROM pg_database WHERE datname = 'netbox';

-- ============================================
# 5. NetBox 初始化命令 (在容器内执行)
# ============================================
-- 
-- 以下命令需要在 NetBox 容器内执行:
--
-- # 执行数据库迁移
-- python manage.py migrate
--
-- # 创建超级用户
-- python manage.py createsuperuser
--
-- # 创建跟踪路径
-- python manage.py trace_paths
--
-- # 收集静态文件
-- python manage.py collectstatic --noinput
--
-- # 重建搜索索引
-- python manage.py reindex --lazy
--
-- # 清理过期会话
-- python manage.py clearsessions

# ============================================
# 6. 备份脚本示例
# ============================================
--
-- # 完整备份
-- pg_dump -h localhost -U netbox -d netbox -F c -b -v -f netbox_backup_$(date +%Y%m%d).dump
--
-- # 仅结构备份
-- pg_dump -h localhost -U netbox -d netbox --schema-only -F c -b -v -f netbox_schema_$(date +%Y%m%d).dump
--
-- # 仅数据备份
-- pg_dump -h localhost -U netbox -d netbox --data-only -F c -b -v -f netbox_data_$(date +%Y%m%d).dump

# ============================================
# 7. 恢复脚本示例
# ============================================
--
-- # 恢复完整备份
-- pg_restore -h localhost -U netbox -d netbox -v netbox_backup_20260405.dump
--
-- # 清理后恢复 (慎用!)
-- pg_restore -h localhost -U netbox -d netbox -c -v netbox_backup_20260405.dump
