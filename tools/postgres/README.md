# PostgreSQL 工具

本目录包含 PostgreSQL 客户端工具，用于数据库管理和备份。

## 工具列表

| 工具 | 说明 |
|------|------|
| pg_dump.exe | 数据库备份工具 |
| pg_restore.exe | 数据库恢复工具 |
| psql.exe | PostgreSQL 命令行客户端 |
| createdb.exe | 创建数据库 |
| dropdb.exe | 删除数据库 |
| createuser.exe | 创建用户 |
| dropuser.exe | 删除用户 |
| clusterdb.exe | 集群数据库 |
| initdb.exe | 初始化数据库集群 |

## 使用示例

### 备份数据库
```cmd
pg_dump -h localhost -U netbox -d netbox -F c -b -v -f backup.dump
```

### 恢复数据库
```cmd
pg_restore -h localhost -U netbox -d netbox -v backup.dump
```

### 连接数据库
```cmd
psql -h localhost -U netbox -d netbox
```

## Windows 环境变量配置

可选：将工具目录添加到 PATH
```cmd
setx PATH "%PATH%;F:\project\loyal-netbox\tools\postgres"
```
