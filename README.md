# mUNiverse

mUNiverse is a web-based platform for managing Model United Nations conferences.

## Features

- Multi-conference management
- Delegate self-signup
- Committee roll call and attendance
- Voting
- Speaker and rapporteur records
- Announcements
- Rules of Procedure
- User management
- Bulk email
- Notifications
- Admin impersonation
- Feature flags

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirments.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 6796
```

Open `http://localhost:6796` and sign in with the superuser account.
