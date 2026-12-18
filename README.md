# 拾光博客：Django 课程项目三

一个包含文章发布、编辑、用户注册登录与作者权限控制的 Django 博客系统。模型、表单和页面按照课程第 18、19 章的要求实现。

GitHub 仓库：<https://github.com/Double0630/szu-python-project3-blog>

## 实验报告

- Overleaf 源码：[report/main.tex](report/main.tex)
- 编译后的报告：[report/main.pdf](report/main.pdf)
- 报告目录说明：[report/README.md](report/README.md)

## 功能

- 首页按 `date_added` 时间顺序展示全部文章
- 文章详情页公开访问
- 注册、登录和退出
- 登录用户发布文章，系统自动绑定作者
- “我的文章”只展示当前用户内容
- 仅作者本人可编辑文章，其他用户访问返回 404
- Django Admin 管理文章和用户
- 响应式页面样式，不依赖外部前端框架

## 页面预览

![博客首页](docs/screenshots/home.jpg)

## 环境要求

- Python 3.10 或更高版本
- Django 5.2.20（由 `requirements.txt` 自动安装）

## 一键运行（Windows PowerShell）

在当前目录执行：

```powershell
.\setup.ps1
.\run.ps1
```

浏览器访问 <http://127.0.0.1:8000/>。

如果 PowerShell 提示“禁止运行脚本”，改用：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\setup.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File .\run.ps1
```

## 一键运行（macOS / Linux）

```bash
chmod +x setup.sh run.sh
./setup.sh
./run.sh
```

## 手动运行

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

macOS / Linux 将激活命令替换为：

```bash
source .venv/bin/activate
```

## 演示账号

- 用户名：`admin`
- 密码：`Admin12345!`

该账号同时是 Django Admin 超级用户，可访问 <http://127.0.0.1:8000/admin/>。

## 测试

```powershell
.\.venv\Scripts\python.exe manage.py test
```

测试覆盖公开访问、登录保护、文章创建、作者绑定、编辑权限、个人文章过滤与注册登录流程。

## 主要目录

```text
blog_project/       项目配置与顶层路由
blogs/              BlogPost 模型、表单、视图、模板、静态样式和测试
accounts/           注册、登录、退出
docs/screenshots/   README 页面预览图片
templates/          基础模板与认证模板
report/             实验报告 LaTeX 源码、彩色截图与 PDF
```

## 数据初始化

仓库不包含本地数据库。运行 `setup.ps1` 或执行 `python manage.py seed_demo` 会自动：

1. 创建超级用户 `admin`；
2. 创建 3 篇演示文章；
3. 生成 `db.sqlite3` 本地数据库。

> `db.sqlite3`、虚拟环境和缓存文件已加入 `.gitignore`，不会提交到 GitHub。