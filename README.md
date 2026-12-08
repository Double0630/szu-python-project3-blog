# 拾光博客：Django 课程项目三

一个包含文章发布、编辑、用户注册登录与作者权限控制的 Django 博客系统。

## 功能

- 首页按创建时间顺序展示全部文章
- 文章详情页公开访问
- 注册、登录和退出
- 登录用户发布文章，系统自动绑定作者
- “我的文章”只展示当前用户内容
- 仅作者本人可编辑文章，其他用户访问返回 404
- 响应式原创页面样式，不依赖外部前端框架

## 本地运行

```powershell
python -m venv ll_env
.\ll_env\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

浏览器访问 `http://127.0.0.1:8000/`。

## 演示账号

- 用户名：`admin`
- 密码：`Admin12345!`

该账号同时是 Django Admin 超级用户，可访问 `http://127.0.0.1:8000/admin/`。

## 测试

```powershell
python manage.py test
```

测试覆盖公开访问、登录保护、文章创建、作者绑定、编辑权限、个人文章过滤与注册登录流程。

## 主要目录

```text
blog_project/       项目配置与顶层路由
blogs/              文章模型、表单、视图、模板、静态样式和测试
accounts/           注册、登录、退出
templates/          基础模板与认证模板
```

> 报告正文只保留 6 页以内的核心设计与结果，完整实现以本项目源码为准。