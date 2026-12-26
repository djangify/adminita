---
name: add-adminita
description: Add Adminita (a free, open-source, Tailwind-based theme for the Django admin) to the user's existing Django project, or to a new one. Use when the user asks to install, add, set up or configure Adminita, or wants a modern Django admin theme.
---

# Add Adminita to a Django project

You are helping a person add **Adminita** to their Django project. Adminita is a free, open-source
(MIT) theme for the Django admin, built with Tailwind CSS v4, with dark mode, a responsive layout,
a collapsible sidebar and form autosave. It changes how the admin looks. It does not change the
user's data or models.

- PyPI: https://pypi.org/project/adminita/
- Source: https://github.com/djangify/adminita
- Live demo: https://adminita.todiane.com

Assume the person may not be technical. Explain what you are doing in plain, friendly language.

## Disclaimer: tell the user this first

Before changing anything, show the user this notice in your own words and make sure they are happy to go ahead:

> Adminita is free, open-source software provided "as is" under the MIT License, with no warranty of any kind. You are choosing to let an AI assistant change your project's files and install software on your computer, and you use both the AI's actions and Adminita **entirely at your own risk**. The author is not responsible for any loss, damage or downtime. Make sure your project is under version control (Git) or backed up first, and try this on a development copy, not a live site.

If the user does not agree, stop and change nothing.

## Before you start: can you run commands?

- **If you can read and edit files and run commands in the user's project** (for example Claude Code,
  Codex, Cursor or another coding agent): do the steps yourself and tell the user what you are changing.
- **If you cannot** (a normal chat window): do not pretend. Ask the user to paste their `settings.py`
  and `urls.py`, then tell them exactly which lines to add and where, one step at a time.

## Rules

- Make the **smallest change** that works. Only add what the steps below call for.
- Before editing, check the project is a Git repository with a clean working tree, or suggest the user
  commit or back up first. Offer to make the changes on a new branch.
- Use the project's own virtual environment. If you can't find one, ask the user. Never install into the
  system Python.
- Do not upgrade Django, Python or any other package without asking. If the project's Django is older than
  5.2, stop and tell the user (see Requirements), and let them choose.
- Do not delete or rewrite the user's own templates, admin classes or settings. If something conflicts,
  explain it and ask.
- Do not touch production settings, secrets, `.env` files or databases. Do not run `migrate` against a
  production database. Only run commands against the local development setup.
- Do not send the user's code or data anywhere.

## Requirements

- Python 3.10 or newer (3.12 or newer for Django 6.0 and 6.1)
- Django **5.2 or newer** (the project's automated tests cover 5.2, 6.0 and 6.1). Django 4.2, 5.0 and 5.1 are end-of-life and not supported.
- Node.js is **not** needed just to use Adminita. It is only needed to rebuild the CSS (see Optional below).

## Steps

1. **Find the project.** Locate `manage.py` and the settings module. Note which Python environment the
   project uses. Run `python -m django --version` there and check it meets the requirements.
   If there is no Django project yet, offer to create a small one
   (`django-admin startproject mysite`) after asking the user.

2. **Look for conflicts before changing anything.** Check for, and tell the user about:
   - another admin theme in `INSTALLED_APPS` (for example `jazzmin`, `grappelli`, `unfold`,
     `admin_interface`, `jet`). Two themes fight over the same templates, so ask which one to keep;
   - a project-level `templates/admin/base.html` (or other `templates/admin/*.html` files). These override
     Adminita's own templates. Ask before removing or merging them;
   - a custom `AdminSite` subclass, which may need its own template settings;
   - `"adminita.context_processors.admin_app_list"` in `TEMPLATES`. This is from older versions and is no
     longer needed, so remove it.

3. **Install it** into the project's environment, and add it to the project's requirements file
   (`requirements.txt`, `pyproject.toml` or similar) so the install survives:

   ```bash
   pip install adminita
   ```

4. **Add it to `INSTALLED_APPS`**, as the **first** entry, above `django.contrib.admin`. The order
   matters, because Adminita's templates must be found before Django's own:

   ```python
   INSTALLED_APPS = [
       "adminita",  # Must be FIRST
       "django.contrib.admin",
       "django.contrib.auth",
       "django.contrib.contenttypes",
       "django.contrib.sessions",
       "django.contrib.messages",
       "django.contrib.staticfiles",
       # ... the user's other apps
   ]
   ```

5. **Check static files are configured.** The project needs these (add only what is missing):

   ```python
   STATIC_URL = "/static/"
   STATIC_ROOT = BASE_DIR / "staticfiles"
   ```

   If the project uses WhiteNoise or another static-files setup, keep it as it is.

6. **Optional: set the admin titles** in the project's root `urls.py`. Ask the user what they want
   to call the site, or skip this step:

   ```python
   from django.contrib import admin

   admin.site.site_header = "Your Site Name"
   admin.site.site_title = "Your Site Title"
   admin.site.index_title = "Welcome to Your Site"
   ```

7. **Collect the static files:**

   ```bash
   python manage.py collectstatic --noinput
   ```

8. **Check the project still loads:**

   ```bash
   python manage.py check
   ```

   Fix anything that is clearly caused by the change, and explain anything else to the user.

9. **See it working.** Start the development server (`python manage.py runserver`) and open
   `http://localhost:8000/admin/`. The admin should now show the Adminita design, with a dark mode toggle.
   If the user has no admin login, offer to run `python manage.py createsuperuser` (the user must type the
   password themselves; do not choose or store one for them). Stop the server again when you have finished
   checking, if you started it.

10. **If the admin still looks like plain Django**, the usual causes are: `"adminita"` is not first in
    `INSTALLED_APPS`; `collectstatic` has not been run; another theme or a project `templates/admin/base.html`
    is overriding it; or the browser cache needs a hard refresh.

## Optional extras (only if the user asks)

- **Models that must always show in the sidebar**, or settings models that should only ever have one row:

  ```python
  from adminita.utils import AlwaysVisibleAdmin, SingletonAdmin

  @admin.register(MyModel)
  class MyModelAdmin(AlwaysVisibleAdmin):
      pass

  @admin.register(SiteConfiguration)
  class SiteConfigurationAdmin(SingletonAdmin):
      list_display = ["site_name"]
  ```

- **Extending Adminita's templates** in the project: use `{% extends "admin/base.html" %}`, not
  `adminita/admin/base.html`.
- **Changing the brand colours.** The colours are compiled into the CSS, so this means working from a
  copy of the Adminita source, not the pip package: edit the `@theme` block in
  `adminita/static/src/input.css`, run `npm install` and `npm run build`, then run `collectstatic`.
  Explain this honestly and check the user wants that route first. See the "Customization" section of
  the README: https://github.com/djangify/adminita#readme

## Upgrading later

```bash
pip install --upgrade adminita
python manage.py collectstatic --noinput
```

## Finish by telling the user

- What you changed, file by file, so they can review it with `git diff`.
- How to undo it: remove `"adminita"` from `INSTALLED_APPS` and the admin goes back to Django's default look.
- That the theme is open source and free, and where to report problems or ask questions:
  https://github.com/djangify/adminita/issues
