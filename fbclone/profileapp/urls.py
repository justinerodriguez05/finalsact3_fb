from django.urls import path
from . import views

urlpatterns = [
    path("", views.profile_view, name="profile"),
    path("upload-picture/", views.upload_picture, name="upload_picture"),
    path("add-post/", views.add_post, name="add_post"),
]
