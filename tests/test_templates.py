import json
import re
from pathlib import Path

from django.template.loader import get_template, render_to_string


def test_popup_response_escapes_object_repr():
    data = json.dumps({"value": "1", "obj": "</script><script>alert(1)</script>"})
    html = render_to_string("admin/popup_response.html", {"popup_response_data": data})
    assert "<script>alert(1)" not in html


def test_registration_templates_use_adminita_versions():
    for name in ("logged_out", "password_change_form", "password_change_done"):
        template = get_template(f"registration/{name}.html")
        assert "adminita" in template.origin.name


def test_sidebar_sections_are_collapsible_and_current_one_is_open():
    shop = {
        "name": "Shop",
        "app_label": "shop",
        "models": [{"name": "Products", "admin_url": "/admin/shop/product/"}],
    }
    blog = {
        "name": "Blog",
        "app_label": "blog",
        "models": [{"name": "Posts", "admin_url": "/admin/blog/post/"}],
    }

    class Req:
        path = "/admin/shop/product/"

    html = render_to_string("admin/base.html", {"available_apps": [shop, blog], "request": Req()})
    assert html.count('<details class="sb-group"') == 2
    assert 'data-group="shop" open data-active="1"' in html
    assert 'data-group="blog">' in html
    assert 'data-sb-action="expand"' in html
    assert 'data-sb-action="collapse"' in html
    assert "adminita-sidebar.js" in html and "adminita-sidebar.css" in html


def test_theme_files_carry_the_release_version():
    """Sites cache static files for a year, so each release must change their addresses."""
    root = Path(__file__).resolve().parent.parent
    version = re.search(r'^version = "([^"]+)"', (root / "pyproject.toml").read_text(), re.M)[1]
    refs = []
    for template in (root / "adminita" / "templates").rglob("*.html"):
        refs += re.findall(
            r"\{% static 'adminita/[^']+' %\}(\S{0,12})", template.read_text("utf-8")
        )
    assert refs
    assert all(ref.startswith(f"?v={version}") for ref in refs), refs


def test_date_and_time_popups_have_a_solid_background():
    """Django 6.1 opens them over a dimmed page; see-through, they can't be read."""
    root = Path(__file__).resolve().parent.parent
    css = (root / "adminita" / "static" / "adminita" / "action-fix.css").read_text("utf-8")
    rule = re.search(r"\.calendarbox\.module,\s*\.clockbox\.module \{([^}]*)\}", css)
    assert rule and "background-color: white" in rule[1]


def test_tabular_inline_matches_what_djangos_script_looks_for():
    """Without these classes Django adds no "Add another" link."""
    source = get_template("admin/edit_inline/tabular.html").template.source
    assert re.search(r'class="tabular inline-related[^"]*">\s*<table', source)
    # The stacked form's style must not hide the tabular form's Delete column.
    stacked = get_template("admin/edit_inline/stacked.html").template.source
    assert ".inline-related:not(.tabular) .delete" in stacked
