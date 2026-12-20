![Social Space — Share ideas. Connect. Start conversations.](./assets/social-space-banner.svg)

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-6.1.4-092E20?logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3?logo=bootstrap&logoColor=white)](https://getbootstrap.com/)
[![Database](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Status](https://img.shields.io/badge/Status-In%20Development-C49B5A)](#development-notes)

**A Django-powered social space for sharing ideas, publishing posts, and building conversations.**

[Overview](#-overview) · [Features](#-features) · [Tech Stack](#-tech-stack) · [Getting Started](#-getting-started) · [Project Structure](#-project-structure)


---

## ✦ Overview

**Social Space** is a web-based social platform built with Django. It provides the foundations of a small online community: users can create accounts, publish short posts, explore content, and take part in conversations through comments and replies.

The project is also a practical exploration of Django's class-based views, forms, authentication, ORM relationships, model signals, and template system — brought together in a responsive interface styled with Bootstrap.

## ✨ Features

| Area | What the project includes |
|---|---|
| **Accounts** | User registration, login, and logout using Django authentication |
| **Profiles** | User profile pages with editable profile information |
| **Posts** | Create, view, update, and delete text-based posts |
| **Conversations** | Add comments and reply to existing comments |
| **Discovery** | Search posts by matching text in their content |
| **Community relationships** | A follow relationship model and follow/unfollow views |
| **Feedback** | A post-like model and view (currently under development) |
| **Interface** | Responsive layouts, reusable templates, Bootstrap components, and Bootstrap Icons |
| **Admin** | Django admin integration for registered models |

> **Project status:** Social Space is a learning project in active development. Some community interactions and account flows still need refinement; see [Development Notes](#-development-notes) before using it as a production application.

## 🧰 Tech Stack

- **Backend:** Python, Django 6.1.4
- **Frontend:** Django Templates, HTML, CSS, Bootstrap 5.3.9
- **Icons:** Bootstrap Icons 1.13.2
- **Database:** SQLite (default local configuration)
- **Authentication:** Django's built-in authentication system

## 🚀 Getting Started

### Prerequisites

- Python 3.12 or a compatible Python version
- `pip`
- Git

### 1. Clone the repository

```bash
git clone https://github.com/nargesetehadian/social_media.git
cd social_media
```

### 2. Create and activate a virtual environment

**Windows (PowerShell)**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Django

There is currently no dependency lockfile or `requirements.txt` in the repository. The settings file identifies Django 6.1.4 as the version used to generate the project, so you can start with:

```bash
python -m pip install "Django==6.1.4"
```

Install any additional packages required by your local environment as the project evolves.

### 4. Check the project and apply migrations

```bash
python manage.py check
python manage.py makemigrations
python manage.py migrate
```

If Django reports a model or migration error, review the [Development Notes](#-development-notes) before continuing.

### 5. Create an admin account (optional)

```bash
python manage.py createsuperuser
```

### 6. Run the development server

```bash
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

## 🗺️ Application Areas

| Area | URL pattern | Purpose |
|---|---|---|
| Home | `/home/` | Browse and search posts |
| Registration | `/account/register/` | Create an account |
| Login | `/account/login/` | Sign in |
| Logout | `/account/logout/` | Sign out |
| Profile | `/account/profile/<user_id>/` | View a member profile and their posts |
| Edit profile | `/account/profile/edit/` | Update profile details |
| Create post | `/post/create/` | Publish a post |
| Post details | `/details/<post_id>/<post_slug>` | Read a post and its conversation |
| About | `/about/` | About page |

The root URL configuration includes the `core` and `user` applications. The patterns above are a guide to the current routes; individual actions may change as the project develops.

## 🧱 Project Structure

```text
social_media/
│
├── core/                   # Posts, comments, votes, forms, and views
│   ├── migrations/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   └── urls.py
│
├── user/                   # Accounts, profiles, and relationships
│   ├── migrations/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   ├── authenticate.py
│   └── signals.py
│
├── social/                 # Django project configuration
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── templates/              # Shared templates and navigation
├── manage.py
└── README.md
```

## 🧠 Django Concepts in Practice

This codebase brings together several core Django concepts:

- Functionality organized with **class-based views** (`View`, `TemplateView`, and `RedirectView`).
- Data modeling with **ForeignKey** and **OneToOneField** relationships.
- Form handling with **Forms** and **ModelForms**.
- User sessions and authentication through Django's authentication framework.
- Automatic profile creation using a **`post_save` signal**.
- Querying and filtering data through the **Django ORM**.
- Reusable layouts using the **Django template inheritance** system.

## ⚙️ Development Notes

Before treating this repository as a deployable application, review these items in the current source:

1. **Database file:** `db.sqlite3` is currently tracked in the repository. A shared development database should generally not be committed; remove it from version control and add it to `.gitignore` after preserving any data you need.
2. **Secret key and debug mode:** the current settings contain a hard-coded `SECRET_KEY` and `DEBUG = True`. Rotate the exposed key, load secrets from environment variables, and disable debug mode before any public deployment.
3. **Vote model:** `core/models.py` currently uses `models.Case` as the `on_delete` argument for `Vote.post`. This is not a valid deletion handler; choose the intended behavior (for example, `models.CASCADE`) before generating or applying migrations.
4. **Permissions and HTTP methods:** review ownership checks and use POST/CSRF-protected requests for state-changing actions such as deleting posts, liking, following, and unfollowing.
5. **Authentication configuration:** `social/settings.py` contains a misspelled authentication-backend setting. The custom email backend is therefore not configured through that setting as written.
6. **Dependencies:** add and maintain a `requirements.txt` (or another dependency-management file) so that other developers can reproduce the environment reliably.

These notes describe the repository as currently inspected and may become outdated as fixes are committed.

## 🔭 Possible Next Steps

- Complete and test follow/unfollow and like interactions.
- Add authorization checks for post editing and deletion.
- Improve form validation and authentication flows.
- Add automated tests for models, views, and permissions.
- Move secrets and environment-specific settings out of source control.
- Add screenshots and deployment instructions when the application is ready.

## 🤝 Contributing

This is an evolving project. Suggestions, bug reports, and constructive feedback are welcome. For substantial changes, consider opening an issue first to discuss the proposed improvement.

---

**Built with Django · Made for meaningful conversations.**

