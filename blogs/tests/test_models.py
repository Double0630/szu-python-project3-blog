from django.contrib.auth.models import User
from django.test import TestCase

from blogs.models import Post


class PostModelTests(TestCase):
    def test_post_string_returns_title(self):
        user = User.objects.create_user(username="alice", password="Pass12345!")
        post = Post.objects.create(title="我的第一篇博客", text="正文", owner=user)
        self.assertEqual(str(post), "我的第一篇博客")