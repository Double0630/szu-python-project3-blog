from django import forms

from .models import BlogPost


class BlogPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ["title", "text"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "请输入文章标题"}),
            "text": forms.Textarea(attrs={"placeholder": "写下你的学习记录……", "rows": 10}),
        }