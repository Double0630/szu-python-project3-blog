from django.contrib.auth.models import User
from django.db import models


class BlogPost(models.Model):
    """A blog post owned by exactly one user."""

    title = models.CharField("标题", max_length=200)
    text = models.TextField("正文")
    date_added = models.DateTimeField("创建时间", auto_now_add=True)
    updated_at = models.DateTimeField("更新时间", auto_now=True)
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="blog_posts",
        verbose_name="作者",
    )

    class Meta:
        ordering = ["date_added"]
        verbose_name = "文章"
        verbose_name_plural = "文章"

    def __str__(self):
        return self.title