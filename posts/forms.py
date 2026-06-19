from django import forms

from posts.models import Post


class PostModelForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "content", "image", "rate"]


class PostEditForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "content", "image", "rate"]