# Django E-commerce (MongoDB)

Simple Django e-commerce example using MongoDB (djongo) and image uploads.

Requirements
- Python 3.8+
- MongoDB server (URI in `.env`)

Setup
1. Create a virtualenv and activate it.
2. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

3. Create `.env` (copy from `.env.example`) and fill values.

4. Run migrations (note: djongo lets Django migrations work against MongoDB):

```powershell
python manage.py migrate
python manage.py createsuperuser
```

5. Run dev server:

```powershell
python manage.py runserver
```

Uploads are saved to the `media/` folder. When DEBUG=True the development server will serve media files.

Notes
- This project uses `djongo` to let Django ORM work with MongoDB so the admin and ImageField work as expected. If you prefer `mongoengine`, additional integration is required.
