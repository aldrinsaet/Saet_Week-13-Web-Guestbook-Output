# Web Guestbook (Week 13 – Django Views & Form Handling)

CSRF-protected guestbook built with a Django ModelForm.

## Run
    pip install django
    python manage.py migrate
    python manage.py createsuperuser   # optional, for /admin/
    python manage.py runserver
Open http://127.0.0.1:8000/

## Test
    python manage.py test

## Key files
- guestbook/models.py   – Entry model (name, message, created_at)
- guestbook/forms.py    – EntryForm (ModelForm)
- guestbook/views.py    – guestbook view (GET -> unbound form, POST -> bound form, is_valid() before save())
- guestbook/templates/guestbook.html – form with csrf_token
