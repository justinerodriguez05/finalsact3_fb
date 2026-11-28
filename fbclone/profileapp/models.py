from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    birthdate = models.DateField()
    lives_in = models.CharField(max_length=100, blank=True)
    works_at = models.CharField(max_length=100, blank=True)
    profile_picture = models.ImageField(upload_to="profile_pics/", blank=True, null=True)
    cover_photo = models.ImageField(upload_to="covers/", blank=True, null=True)

    def __str__(self):
        return self.name


class Post(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="posts")
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.content[:40]
