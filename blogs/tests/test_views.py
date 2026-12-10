from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from blogs.models import BlogPost


class BlogViewTests(TestCase):
    def setUp(self):
        self.alice = User.objects.create_user(username="alice", password="Pass12345!")
        self.bob = User.objects.create_user(username="bob", password="Pass12345!")
        self.alice_post = BlogPost.objects.create(
            title="Alice 的文章", text="Alice 的内容", owner=self.alice
        )

    def test_index_is_public_and_chronological(self):
        BlogPost.objects.create(title="Bob 的文章", text="Bob 的内容", owner=self.bob)
        response = self.client.get(reverse("blogs:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Alice 的文章")
        self.assertContains(response, "Bob 的文章")
        self.assertEqual(
            [post.title for post in response.context["posts"]],
            ["Alice 的文章", "Bob 的文章"],
        )

    def test_post_detail_is_public(self):
        response = self.client.get(
            reverse("blogs:post_detail", args=[self.alice_post.id])
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Alice 的内容")

    def test_anonymous_cannot_create_post(self):
        response = self.client.get(reverse("blogs:new_post"))
        self.assertRedirects(
            response,
            f"{reverse('accounts:login')}?next={reverse('blogs:new_post')}",
        )

    def test_logged_in_user_can_create_owned_post(self):
        self.client.login(username="alice", password="Pass12345!")
        response = self.client.post(
            reverse("blogs:new_post"),
            {"title": "新文章", "text": "新的内容"},
        )
        post = BlogPost.objects.get(title="新文章")
        self.assertRedirects(response, reverse("blogs:post_detail", args=[post.id]))
        self.assertEqual(post.owner, self.alice)

    def test_owner_can_edit_post(self):
        self.client.login(username="alice", password="Pass12345!")
        response = self.client.post(
            reverse("blogs:edit_post", args=[self.alice_post.id]),
            {"title": "更新后的标题", "text": "更新后的正文"},
        )
        self.assertRedirects(
            response, reverse("blogs:post_detail", args=[self.alice_post.id])
        )
        self.alice_post.refresh_from_db()
        self.assertEqual(self.alice_post.title, "更新后的标题")

    def test_non_owner_gets_404_when_editing(self):
        self.client.login(username="bob", password="Pass12345!")
        response = self.client.get(
            reverse("blogs:edit_post", args=[self.alice_post.id])
        )
        self.assertEqual(response.status_code, 404)

    def test_my_posts_only_shows_current_users_posts(self):
        BlogPost.objects.create(title="Bob 的文章", text="Bob 的内容", owner=self.bob)
        self.client.login(username="alice", password="Pass12345!")
        response = self.client.get(reverse("blogs:my_posts"))
        self.assertContains(response, "Alice 的文章")
        self.assertNotContains(response, "Bob 的文章")

    def test_registration_logs_user_in(self):
        response = self.client.post(
            reverse("accounts:register"),
            {
                "username": "newuser",
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
            },
        )
        self.assertRedirects(response, reverse("blogs:index"))
        self.assertTrue(User.objects.filter(username="newuser").exists())
        self.assertEqual(int(self.client.session["_auth_user_id"]), User.objects.get(username="newuser").pk)