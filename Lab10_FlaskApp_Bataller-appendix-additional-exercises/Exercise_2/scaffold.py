import os

os.makedirs("templates", exist_ok=True)
os.makedirs("static/css", exist_ok=True)
os.makedirs("static/images", exist_ok=True)
os.makedirs("static/uploads", exist_ok=True)

files = [
    "app.py",
    "models.py",
    "forms.py",
    "templates/base.html",
    "templates/home.html",
    "templates/register.html",
    "templates/login.html",
    "templates/dashboard.html",
    "templates/edit_profile.html",
    "templates/404.html",
]

for file in files:
    with open(file, "w") as f:
        pass

print("Project structure created.")