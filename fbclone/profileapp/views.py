import datetime
from django.contrib import messages
from django.shortcuts import redirect, render
from .forms import PostForm, ProfilePictureForm
from .models import Post, Profile


def get_profile():
    """Create the profile (and first post) the first time the page is opened."""
    profile, created = Profile.objects.get_or_create(
        name="Justine Batumbakal",
        defaults={
            "bio": "Living my best life 🎶✨ | Music lover | Missing someone special 💔",
            "birthdate": datetime.date(2003, 5, 14),  # change to the real birthdate
            "lives_in": "San Pablo, Laguna",
            "works_at": "Student at BSIT-3C",
        },
    )
    if created:
        Post.objects.create(profile=profile, content="missyou babyko")
    return profile


def profile_view(request):
    profile = get_profile()
    context = {
        "profile": profile,
        "posts": profile.posts.all(),
        "post_form": PostForm(),
        "picture_form": ProfilePictureForm(),
    }
    return render(request, "profileapp/profile.html", context)


def upload_picture(request):
    if request.method == "POST":
        profile = get_profile()
        form = ProfilePictureForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile picture updated.")
        else:
            messages.error(request, "Choose a valid image file and try again.")
    return redirect("profile")


def add_post(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.profile = get_profile()
            post.save()
    return redirect("profile")
