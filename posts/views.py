from django.db.models import Q
from django.db.models.query import QuerySet
from django.forms.models import BaseModelForm
from django.http.request import HttpRequest
from django.http.response import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from posts.form import PostEditForm, PostModelForm
from posts.models import Post

def about(request):
    return render(request, "about.html")

def home(request):
    return render(request, "home.html")

def me(request):
    return render(request, "me.html")

def post(request):
    text = "some post"
    return HttpResponse(text)


class PostListView(ListView):
    model = Post
    template_name = "posts/post_list.html"
    context_object_name = "posts"
    paginate_by = 5

    def get_queryset(self) -> QuerySet[Post]:
        qs = super().get_queryset()
        q = self.request.GET.get("q", None)
        if q:
            qs = qs.filter(Q(title__icontains=q) | Q(content__icontains=q))

        return qs


class PostDetailView(DetailView):
    model = Post
    template_name = "posts/post_detail.html"
    context_object_name = "post"


class CreatePostView(LoginRequiredMixin, CreateView):
    model = Post
    template_name = "posts/create_post.html"
    form_class = PostModelForm
    success_url = reverse_lazy("posts")
    login_url = "login"

    def get(self, request: HttpRequest, *args: str, **kwargs) -> HttpResponse:
        if self.request.user.is_anonymous:
            return redirect("login")
        return super().get(request, *args, **kwargs)

    def form_valid(self, form: BaseModelForm) -> HttpResponse:
        form.instance.user = self.request.user
        return super().form_valid(form)


class PostEditView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    form_class = PostEditForm
    template_name = "posts/edit.html"
    pk_url_kwarg = "pk"
    login_url = "login"

    def test_func(self) -> bool:
        post = self.get_object()
        return post.user_id == self.request.user.id

    def get_success_url(self) -> str:
        return reverse_lazy("posts")

    def form_valid(self, form: BaseModelForm) -> HttpResponse:
        cleaned_data = form.cleaned_data
        post = form.instance
        post.title = cleaned_data["title"]
        post.content = cleaned_data["content"]
        if cleaned_data.get("image"):
            post.image = cleaned_data["image"]
        post.rate = cleaned_data["rate"]
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["post"] = self.object
        return context


class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    pk_url_kwarg = "pk"
    login_url = "login"
    success_url = reverse_lazy("posts")

    def test_func(self) -> bool:
        post = self.get_object()
        return post.user_id == self.request.user.id

    def get(self, request: HttpRequest, *args, **kwargs) -> HttpResponse:
        post = self.get_object()
        return redirect("edit_post", post.pk)

    def post(self, request: HttpRequest, *args, **kwargs) -> HttpResponse:
        return self.delete(request, *args, **kwargs)