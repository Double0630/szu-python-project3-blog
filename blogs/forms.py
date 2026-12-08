from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "text"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "请输入文章标题"}),
            "text": forms.Textarea(attrs={"placeholder": "写下你的学习记录……", "rows": 10}),
        }