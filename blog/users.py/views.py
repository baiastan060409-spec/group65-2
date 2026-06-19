import uuid
from django.contrib.auth import login, logout
from django.contrib.auth.models import User
from django.db.utils import IntegrityError
from django.http.request import HttpRequest
from django.http.response import HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import FormView

from users.form import LoginForm, UserForm


class RegisterUserView(FormView):
    template_name = "users/register.html"
    form_class = UserForm
    success_url = reverse_lazy("posts")

    def form_valid(self, form: UserForm) -> HttpResponse:
        try:
            user = User(email=form.cleaned_data["email"])
            user.username = str(uuid.uuid4())
            raw_password = form.cleaned_data["password"]
            user.set_password(raw_password)
            user.save()
            login(self.request, user)
            return redirect("posts")
        except IntegrityError as e:
            print(e)
            form.add_error("email", "Пользователь с таким email уже существует!")
            return self.form_invalid(form)


class LoginUserView(FormView):
    template_name = "users/login.html"
    form_class = LoginForm
    success_url = reverse_lazy("posts")

    def form_valid(self, form: LoginForm) -> HttpResponse:
        cleaned_data = form.cleaned_data
        user = User.objects.get(email=cleaned_data["email"])
        if user.check_password(cleaned_data["password"]):
            login(self.request, user)
            return redirect("posts")
        form.add_error("password", "Wrong password!")
        return self.form_invalid(form)


class LogoutUserView(View):
    def get(self, request: HttpRequest, *args, **kwargs) -> HttpResponse:
        if request.user.is_authenticated:
            logout(request)
        return redirect("posts")