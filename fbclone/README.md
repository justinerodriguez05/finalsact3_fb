# Facebook Profile Clone (Django)

## Run locally
    pip install -r requirements.txt
    python manage.py makemigrations profileapp
    python manage.py migrate
    python manage.py runserver
Open http://127.0.0.1:8000/ — the profile "Justine Batumbakal" and the post "missyou babyko" are created automatically.
Click the 📷 icon on the avatar to upload the profile picture (saved in /media/profile_pics/).

## Deploy on PythonAnywhere
1. Upload/clone the project, create a virtualenv, `pip install -r requirements.txt`.
2. `python manage.py migrate` and `python manage.py collectstatic`.
3. Web tab > WSGI file: point to `fbclone.settings`, add project path.
4. Web tab > Static files:
   - URL `/static/`  -> `/home/<username>/fbclone/staticfiles`
   - URL `/media/`   -> `/home/<username>/fbclone/media`
5. In settings.py set `ALLOWED_HOSTS = ["<username>.pythonanywhere.com"]`, then Reload.
