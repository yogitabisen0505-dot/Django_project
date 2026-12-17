files_to_check = [
    "manage.py",
    "stayfinder_project/settings.py",
    "stayfinder_project/urls.py",
    "stayfinder_project/wsgi.py",
    "stayfinder_project/asgi.py",
    "stayfinder_project/models.py",
]

for file_path in files_to_check:
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            lines = file.readlines()
            print(f"{file_path}: {len(lines)} lines")
    except FileNotFoundError:
        print(f"{file_path}: MISSING")