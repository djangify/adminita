![adminita header](https://github.com/djangify/adminita/blob/336735abb0e7679f4e2622615f891d178fd4bab3/adminita-homepage.png)


# Adminita

A modern, beautiful Django admin theme built with Tailwind CSS v4. Transform your Django admin interface into a sleek, responsive dashboard with dark mode support.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![Django](https://img.shields.io/badge/django-5.2%20to%206.1-green.svg)
![Tailwind CSS](https://img.shields.io/badge/tailwind-v4-38bdf8.svg)
![PyPI](https://img.shields.io/pypi/v/adminita.svg)

## ✨ Features

- 🎨 **Modern UI** - Clean, professional interface built with Tailwind CSS v4
- 🌓 **Dark Mode** - System preference detection with manual toggle
- 📱 **Responsive Design** - Works seamlessly on desktop. Responsive navigation and touch-friendly controls for phones and tablets
- 🎯 **Easy Integration** - Drop-in replacement for Django's default admin
- 💾 **Form Autosave** - Unsaved edits survive a refresh or closed tab, with a Restore/Discard prompt that never overwrites newer changes
- ⚡ **Fast** - Optimized CSS with no unnecessary bloat
- 🔧 **Customizable** - Easy to customize colors and styling
- 🆓 **Open Source** - MIT licensed, free to use and modify

## 📸 Screenshots

### Light Mode

![adminita light dashboard](https://github.com/djangify/adminita/blob/ac1e111dcf7ffae28dcdca60a78dbf32c848d035/adminita-lightdashboard.png)

### Dark Mode
![Dark Mode Dashboard](https://github.com/djangify/adminita/blob/93e527055807d5e6e05b2fa5724f97835ee53232/adminita-dark-mode.png)

## 🚀 Quick Start

### Installation

1. **Install via pip** (recommended for production):

```bash
pip install adminita
```

2. **Or install from source** (for development):

```bash
git clone https://github.com/djangify/adminita.git
cd adminita
pip install -r requirements.txt   # demo project dependencies
pip install -e .
python manage.py migrate
python manage.py createsuperuser
```

The demo project reads optional settings from a `.env` file (see `.env.example`); it runs without one for local use.

### Configuration

1. **Add to INSTALLED_APPS** in your Django settings (must be before `django.contrib.admin`):

```python
INSTALLED_APPS = [
    "adminita",  # Must be FIRST!
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # ... your other apps
]
```

2. **Configure static files**:

```python
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
```

3. **Add customization to project urls.py file**:
Adminita uses Django's built-in admin site customization. Add these lines to your `urls.py`:
```python
from django.contrib import admin

admin.site.site_header = "Your Site Name"
admin.site.site_title = "Your Site Title" 
admin.site.index_title = "Welcome to Your Site"
```

4. **Collect static files**:

```bash
python manage.py collectstatic --noinput
```

5. **Create the database tables and an admin user** (skip if your project already has them):

```bash
python manage.py migrate
python manage.py createsuperuser
```

6. **Run your server**:

```bash
python manage.py runserver
```

7. **Visit the admin** at `http://localhost:8000/admin/`

That's it! Your Django admin should now have the Adminita theme applied.

### Install with an AI assistant

Don't want to edit your settings by hand? Open **[INSTALL-WITH-AI.md](INSTALL-WITH-AI.md)**, copy everything in it, paste it into your AI coding assistant (Claude Code, Codex, Cursor or similar) and say: *"Follow these instructions and add Adminita to my Django project."* It checks for conflicts first (another admin theme, your own `admin/base.html`), makes the smallest change that works, and shows you what it changed. As with everything here, you use it at your own risk, so work on a copy of your project that is under Git or backed up. A normal chat window can't edit your files, but it can still tell you which lines to add if you paste in your `settings.py`.

## 🆕 What's New in 0.2.6

Read the release post: [Adminita 0.2.6: Django 6.1 Support and Safer Delete Pages](https://adminita.todiane.com/blog/adminita-026-django-61-and-safer-delete-pages/). It covers 0.2.5 and 0.2.6 together.

- **The right reason when a delete is refused.** The messages for "you do not have permission" and "something else depends on this" were the wrong way round. The Go back link on that page was broken and now returns to the list.
- **Deleting from a pop-up closes the pop-up** and updates the form behind it.
- **Changing another user's password.** The page now has a heading and a proper button.
- **Browser tab titles.** Every admin page now has a title in its tab.
- No settings and no template changes are needed.

## What's New in 0.2.5

- **Django 6.1 support.** Adminita is now tested on Django 5.2, 6.0 and 6.1.
- **Actions on the edit page.** Django 6.1 can offer an action on a single item's page as well as on the list. Adminita now shows them, above the form.
- **Readable date and time pickers.** Django 6.1 opens the calendar and clock over a dimmed page. They now have a solid background in light and dark mode.
- **Pop-up forms pass on where they were opened from,** so Django 6.1 can put a newly added item in the right group of the list.
- **Inline forms show more.** They now print each field's help text and the section's note, and a stacked item opens by itself when it holds an error.
- **Security fix: delete pages.** The list of related items is now escaped. Before, text saved in a related record could run as code when someone opened the delete page. Upgrading is recommended. The list is also indented, so you can see what belongs to what.
- **Every page of a long list can be reached.** The Next link stopped one page early and the page number was one too high.
- **"Add another" on table-style inlines.** Tabular inlines now have the link to add rows, and a link to remove a row you have not saved yet.
- No settings and no template changes are needed.

## What's New in 0.2.4

- **Upgrades show up straight away.** The theme's CSS and JavaScript addresses now carry the version number, so a browser that cached the old files fetches the new ones. This fixes the menu button from 0.2.3 doing only half its job on sites that cache static files for a long time.

## What's New in 0.2.3

- **Hide the menu.** The menu button in the top bar now works on computers as well as phones. Tap it to hide the sidebar, tap again to bring it back. On a computer your choice is remembered.

```bash
pip install --upgrade adminita
python manage.py collectstatic --noinput
```

## What's New in 0.2.2

- **Collapsible sidebar.** Each section (Shop, Blog, Authentication and so on) now folds and opens. The section you are on is always open, and the others remember how you left them in your browser. Works on desktop and phone.
- **Expand all / Collapse all** links at the top of the sidebar.
- No settings and no template changes are needed. If your project has its own copy of `templates/admin/base.html`, delete it (or merge the new `sidebar_content` block) to get the collapsible sidebar.

### Upgrading from 0.2.1

```bash
pip install --upgrade adminita
python manage.py collectstatic --noinput
```

## What's New in 0.2.1

- **Django 5.2 or newer is now required.** Django 4.2, 5.0 and 5.1 have reached end of life and are no longer supported or tested. Supported: Django 5.2 and 6.0.
- Setup instructions for running the demo project from a clone now work on a clean machine (dependencies, `migrate` and `createsuperuser` are included).
- The demo project reads `DEBUG` and `ALLOWED_HOSTS` from a `.env` file (see `.env.example`) and defaults to localhost only.
- Demo dependencies updated to a patched Django 5.2 release; unused demo dependencies removed.
- New automated tests: JavaScript tests for form autosave (`npm test`), admin login-flow tests, and a CI check that the published package contains its templates, static files and license.

### Upgrading from 0.2.0

```bash
pip install --upgrade adminita
python manage.py collectstatic --noinput
```

No template or settings changes are needed. If your project still runs Django 4.2, 5.0 or 5.1, upgrade Django to 5.2 or newer first, or stay on Adminita 0.2.0 (which no longer receives updates).

## What's New in 0.2.0

- **Security fix** for the "add related object" popup (XSS via object names)
- **Related-field popups fixed**: many-to-many fields keep existing selections, `filter_horizontal` / `filter_vertical` receive new items, and raw ID lookups work
- **Change list actions fixed**: selection counter, "Select all N across pages" and actions after searching or filtering
- **Safer form autosave** with a Restore / Discard prompt
- **Dark mode** now follows your system setting until you use the toggle
- **Logout and password change** pages now use Adminita's design
- Tested on Django 4.2 to 6.0

### Upgrading from 0.1.x (to 0.2.0)

1. Upgrade the package and re-collect static files:

```bash
pip install --upgrade adminita
python manage.py collectstatic --noinput
```

2. If your settings include `"adminita.context_processors.admin_app_list"` in `TEMPLATES`, remove it. It's no longer needed and now only raises a deprecation warning.

3. `AlwaysVisibleAdmin` and `SingletonAdmin` now follow Django's model permissions. Staff users who aren't superusers need view (and change) permission on those models to see them. Superusers are not affected.

## 🎨 Customization

### Changing Colors

Adminita uses Tailwind CSS v4's new `@theme` syntax. To customize colors:

1. **Edit the source CSS** at `adminita/static/src/input.css`:

```css
@theme {
  /* Change primary colors to match your brand */
  --color-primary-500: #10b981; /* Your brand color */
  --color-primary-600: #059669; /* Darker shade */
  --color-primary-700: #047857; /* Even darker */
}
```

2. **Rebuild the CSS**:

```bash
cd path/to/adminita
npm install  # If you haven't already
npm run build
```

3. **Collect static files** in your project:

```bash
python manage.py collectstatic --noinput
```

### Available Color Variables

```css
--color-primary-50 through --color-primary-950
--color-gray-50 through --color-gray-900
--color-gray-750 (custom for dark mode)
```
## 🔧 Utility Classes

Adminita provides utility classes to help with common admin patterns.

### AlwaysVisibleAdmin

Ensures models always appear in the admin index, even if the changelist redirects or add is disabled. Viewing and editing still follow Django's normal model permissions:
```python
from adminita.utils import AlwaysVisibleAdmin

@admin.register(MyModel)
class MyModelAdmin(AlwaysVisibleAdmin):
    pass
```

### SingletonAdmin

For models that should only have one instance (like Site Settings). The changelist goes straight to the existing instance, adding is blocked once one exists (or if the user lacks add permission), and deleting is disabled:
```python
from adminita.utils import SingletonAdmin

@admin.register(SiteConfiguration)
class SiteConfigurationAdmin(SingletonAdmin):
    list_display = ['site_name']
```

## 🛠️ Development

### Setting Up Development Environment

1. **Clone the repository**:

```bash
git clone https://github.com/djangify/adminita.git
cd adminita
```

2. **Create a virtual environment**:

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**:

```bash
pip install -r requirements.txt
pip install -e ".[dev]"   # Adminita itself plus pytest, ruff and black
npm install
```

4. **Build CSS**:

```bash
npm run build    # One-time build
npm run watch    # Auto-rebuild on changes
```

5. **Run the demo project**:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### Project Structure

```
adminita/
├── adminita/                  # The Django app package
│   ├── static/
│   │   ├── adminita/
│   │   │   ├── adminita-tailwind.css    # Generated CSS (don't edit)
│   │   │   ├── action-fix.css           # Styles for Django's own widget markup
│   │   │   ├── adminita-tailwind.js     # JavaScript for dark mode & mobile menu
│   │   │   └── adminita-autosave.js     # Keeps unsaved form edits (restore/discard banner)
│   │   └── src/
│   │       └── input.css     # Source CSS with Tailwind v4 syntax
│   ├── templates/
│   │   ├── admin/            # Template overrides
│   │   │   ├── base.html
│   │   │   ├── index.html
│   │   │   ├── login.html
│   │   │   ├── change_list.html
│   │   │   └── change_form.html
│   │   └── registration/     # Points Django's logout/password pages at Adminita's versions
│   ├── templatetags/         # adminita_tags (readonly field rendering)
│   ├── utils.py              # AlwaysVisibleAdmin, SingletonAdmin
│   ├── __init__.py
│   └── apps.py
├── config/                    # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── tests/                     # pytest suite
├── manage.py
├── package.json              # Node.js dependencies for Tailwind
├── pyproject.toml            # Python package configuration
└── README.md
```

## Known Limitations

Adminita is usable on mobile, but not yet optimized for it:

- Complex tables - Very wide tables still require horizontal scrolling
- Inline formsets - Tabular inlines are cramped; consider using stacked inlines for mobile-heavy use cases
- Rich text editors - TinyMCE and similar may have their own mobile issues
- Date/time pickers - Django's default widgets are desktop-focused

## Future Improvements (Community PRs Welcome)

 - Card-based table view option for mobile (instead of horizontal scroll)
 - Bottom navigation bar for common actions
 - Pull-to-refresh on list pages
 - Improved inline formset mobile layout
 - Native date/time inputs on mobile (<input type="date">)

## 📚 Documentation

### Tailwind CSS v4 Notes

Adminita uses Tailwind CSS v4, which has a different syntax than v3:

- Uses `@import "tailwindcss"` instead of `@tailwind` directives
- Theme customization uses `@theme {}` blocks in CSS
- More streamlined, CSS-first approach

### Template Inheritance

When extending Adminita templates in your own project:

```django
{% extends "admin/base.html" %}
```

**Not** `adminita/admin/base.html` - Django finds templates automatically because `adminita` is in `INSTALLED_APPS`.

## 🤝 Contributing

We welcome contributions! Adminita is an open-source project and we'd love your help making it better. See [CONTRIBUTING.md](CONTRIBUTING.md) for the full guide (setup, coding standards, PR process) and our [Code of Conduct](CODE_OF_CONDUCT.md).

### Priority Issues

We especially need help with:

- 📱 **Mobile Responsiveness** - Testing on various devices
- ♿ **Accessibility** - ARIA labels, keyboard navigation, screen reader support
- 🎨 **Additional Themes** - Creating alternative color schemes
- 🧪 **Test Coverage** - Expanding the test suite
- 📝 **Documentation** - Improving guides and examples

## 📦 Requirements

- Python 3.10+ (3.12+ for Django 6.0 and 6.1)
- Django 5.2, 6.0 or 6.1 (older releases are end-of-life and no longer supported)
- Node.js (for building CSS during development)
- npm (for managing Tailwind CSS)

## 🧪 Testing

```bash
pytest                   # Run the Python test suite
npm test                 # Run the JavaScript tests (needs `npm install` first)
ruff check .             # Lint
black --check .          # Formatting
```

Tests run automatically on every pull request via GitHub Actions across supported Python/Django versions. Manual checks worth doing before submitting a PR: multiple browsers (Chrome, Firefox, Safari, Edge), dark mode toggle, and responsive layout on mobile.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE.md) file for details.

## 👏 Acknowledgments

- Built with [Django](https://www.djangoproject.com/)
- Styled with [Tailwind CSS v4](https://tailwindcss.com/)
- Inspired by modern admin dashboards

## 🔗 Links

- **GitHub**: https://github.com/djangify/adminita
- **Issues**: https://github.com/djangify/adminita/issues
- **PyPI**: https://pypi.org/project/adminita/ 

- **Website - GitHub**: https://github.com/djangify/adminita_demo

- **Website**: https://adminita.todiane.com (demo user login available)


## 💬 Support

Having trouble? Here are some ways to get help:

- 📖 Check the [documentation](https://adminita.todiane.com/docs/)
- 🐛 [Open an issue](https://github.com/djangify/adminita/issues/new)
- 💡 [Start a discussion](https://github.com/djangify/adminita/discussions)

## 🗺️ Roadmap

- [x] Publish to PyPI
- [x] Fix dark mode toggle functionality
- [x] Django 6.0 support
- [x] Django 6.1 support
- [ ] Add more customization options
- [ ] Create additional color themes
- [ ] Improve accessibility (ARIA labels, keyboard navigation)
- [ ] Expand automated test coverage
- [ ] Create video tutorials
- [ ] Add support for Django inline forms
- [ ] Create a documentation website

## ⭐ Star History

If you find Adminita useful, please consider giving it a star on GitHub! It helps others discover the project.

---

Made with ❤️ by a Django enthusiast

**Note**: This is an open-source project. I appreciate your patience and contributions!

**Developer**: https://www.todiane.com 

**Developer LinkedIn**: https://linkedin.com/in/todianedev

**Buy Me A Tea**: https://thanks.dianecorriette.com/

**Coffee Always Welcome**: https://ko-fi.com/todianedev ❤️


Maintained by [Diane Corriette](https://github.com/todiane)