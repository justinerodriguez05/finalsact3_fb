from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True
    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Profile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=100)),
                ("bio", models.TextField(blank=True)),
                ("birthdate", models.DateField()),
                ("lives_in", models.CharField(blank=True, max_length=100)),
                ("works_at", models.CharField(blank=True, max_length=100)),
                ("profile_picture", models.ImageField(blank=True, null=True, upload_to="profile_pics/")),
                ("cover_photo", models.ImageField(blank=True, null=True, upload_to="covers/")),
            ],
        ),
        migrations.CreateModel(
            name="Post",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("content", models.TextField()),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("profile", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="posts", to="profileapp.profile")),
            ],
            options={"ordering": ["-created_at"]},
        ),
    ]
