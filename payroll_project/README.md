# Payroll Management App (Django Student Project)

A simple Django web app built for the assignment. It has:

1. **Homepage** — `/` — shows quick stats and links.
2. **Payroll register page** — `/payroll/register/` — form to add a new
   payroll entry (Payroll Name, Dep name, Phone, Salary). Requires login.
3. **Payroll list page** — `/payroll/list/` — retrieves all payroll rows
   from the database and displays them in a table. Requires login.
4. **Contact page** — `/contact/` — form with FNAME, LNAME, Contact
   number, Email. Submits to the database, then retrieves and displays
   all contacts on the same page.
5. **Login** — `/login/` and **Logout** — `/logout/`, plus a **Sign up**
   page (`/signup/`) so you can create a user to log in with.

## Requirements met

- 4+ pages: homepage, payroll-register-page, payroll-list page, contact
  page, plus login/logout as required.
- Payroll entry has: Payroll Name, Dep name, Phone, Salary.
- You can register a payroll and view the payroll list.
- Payroll list retrieves data from the database and displays it.
- Contact page has first-name, last-name, contact-number, email, submits
  to the database, and retrieves/displays it on the same page.

## Setup instructions

1. **Create and activate a virtual environment** (recommended):

   ```bash
   python3 -m venv venv
   source venv/bin/activate      # on Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Run migrations** (creates the SQLite database and tables):

   ```bash
   python manage.py migrate
   ```

4. **Create a superuser** so you can log in and access the admin panel:

   ```bash
   python manage.py createsuperuser
   ```

   (Or use the "Sign up" link on the login page to create a regular
   account.)

5. **Run the development server:**

   ```bash
   python manage.py runserver
   ```

6. Open your browser at **http://127.0.0.1:8000/**

   - Admin panel: **http://127.0.0.1:8000/admin/**

## Project structure

```
payroll_project/
├── manage.py
├── requirements.txt
├── db.sqlite3               (created after running migrate)
├── payroll_project/         # project settings
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── payroll/                 # the app
    ├── models.py            # Payroll, Contact models
    ├── views.py             # home, register, list, contact, login, logout
    ├── forms.py             # ModelForms for Payroll & Contact
    ├── urls.py
    ├── admin.py
    ├── migrations/
    └── templates/payroll/   # HTML templates
        ├── base.html
        ├── home.html
        ├── register.html
        ├── payroll_list.html
        ├── contact.html
        ├── login.html
        └── signup.html
```

## Notes

- Uses SQLite by default (no extra database setup needed).
- Styling is plain CSS embedded in `base.html` — no external dependencies.
- `payroll_register` and `payroll_list` require you to be logged in
  (`@login_required`); the contact page is open to everyone.
