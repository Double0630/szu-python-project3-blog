from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from blogs.models import BlogPost


class Command(BaseCommand):
    help = "Create an admin account and three demonstration posts."

    def handle(self, *args, **options):
        admin, created = User.objects.get_or_create(
            username="admin",
            defaults={"email": "admin@example.com", "is_staff": True, "is_superuser": True},
        )
        if created:
            admin.set_password("Admin12345!")
            admin.save()
            self.stdout.write(self.style.SUCCESS("超级用户 admin 已创建。"))

        samples = [
            (
                "Django 项目的第一行代码",
                "今天完成了 Django 项目的初始化。使用 startproject 创建项目骨架，"
                "startapp 建立博客应用，再通过 migrate 生成 SQLite 数据库。\n\n"
                "最有收获的是理解了项目配置与应用功能之间的分工：项目负责整体设置，"
                "应用负责一组具体的业务功能。",
            ),
            (
                "从请求到页面：理解 MTV 架构",
                "Django 的 MTV 分别对应模型、模板和视图。浏览器发出请求后，URL 路由先找到"
                "对应视图；视图查询模型、整理上下文，再交给模板渲染成 HTML。\n\n"
                "把这条链路画出来之后，排查页面问题时就不再只盯着模板，而是会沿着路由、"
                "视图和数据逐层检查。",
            ),
            (
                "表单、认证与数据归属",
                "ModelForm 可以根据模型自动生成表单字段。保存新文章时使用 commit=False，"
                "先补充 owner 字段，再写入数据库，从而保证文章一定属于当前登录用户。\n\n"
                "编辑文章前还要比较 post.owner 与 request.user。只有作者本人能够修改内容，"
                "这让我理解了认证与授权并不是同一件事。",
            ),
        ]
        for title, text in samples:
            post, was_created = BlogPost.objects.get_or_create(
                title=title, owner=admin, defaults={"text": text}
            )
            if was_created:
                self.stdout.write(f"已创建示例文章：{post.title}")

        self.stdout.write(self.style.SUCCESS("演示数据准备完成。"))