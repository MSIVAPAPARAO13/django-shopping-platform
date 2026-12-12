from urllib.parse import urlencode

from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme

from .forms import ProfileForm, RegisterForm
from .models import Profile


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(
                request,
                f"Welcome, {user.username}! Your account has been created. Please log in.",
            )
            next_url = request.POST.get("next")
            if next_url and url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(f'{reverse("login")}?{urlencode({"next": next_url})}')
            return redirect("login")
    else:
        form = RegisterForm()

    next_url = request.POST.get("next") or request.GET.get("next", "")
    if form.errors:
        messages.error(request, "Registration failed. Please correct the errors below.")
    return render(
        request,
        "users/register.html",
        {"form": form, "next": next_url},
    )


@login_required
def profile(request):
    profile_model, _ = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        profile_form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile_model,
        )
        if profile_form.is_valid():
            profile_form.save()
            messages.success(request, "Your profile has been updated.")
            return redirect("profile")
    else:
        profile_form = ProfileForm(instance=profile_model)

    return render(
        request,
        "users/profile.html",
        {
            "profile_user": request.user,
            "profile": profile_model,
            "profile_form": profile_form,
        },
    )


def logout_view(request):
    if request.method == "POST":
        logout(request)
        messages.success(request, "You have been logged out.")
        return redirect("catalog:index")

    return render(request, "users/logout.html")