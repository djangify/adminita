import re

import django
import pytest
from django.contrib.auth import get_user_model

pytestmark = pytest.mark.django_db


def test_login_page_renders_adminita_template(client):
    response = client.get("/admin/login/")
    assert response.status_code == 200
    assert "adminita" in response.templates[0].origin.name


def test_superuser_login_reaches_adminita_index(client):
    get_user_model().objects.create_superuser("admin", "admin@example.com", "pw-12345-test")
    response = client.post(
        "/admin/login/",
        {"username": "admin", "password": "pw-12345-test", "next": "/admin/"},
        follow=True,
    )
    assert response.status_code == 200
    assert any("adminita" in t.origin.name for t in response.templates if t.origin)


def test_help_text_is_shown_in_both_kinds_of_inline(admin_client, rf, django_user_model):
    """Inline forms print the note written for each field, as a normal form does."""
    from django.contrib import admin
    from django.contrib.auth.models import Group

    for base in (admin.StackedInline, admin.TabularInline):

        class PermissionInline(base):
            model = Group.permissions.through
            extra = 1
            fieldsets = ((None, {"fields": ("permission",), "description": "About these boxes"}),)

            def formfield_for_dbfield(self, db_field, request, **kwargs):
                field = super().formfield_for_dbfield(db_field, request, **kwargs)
                if db_field.name == "permission":
                    field.help_text = "Pick only one please"
                return field

        class GroupAdmin(admin.ModelAdmin):
            inlines = [PermissionInline]

        request = rf.get("/admin/")
        request.user = django_user_model.objects.get(username="admin")
        group = Group.objects.create(name=base.__name__)
        response = GroupAdmin(Group, admin.site).change_view(request, str(group.pk))
        html = response.render().content.decode()
        assert "Pick only one please" in html, base.__name__
        if base is admin.StackedInline:
            assert "About these boxes" in html


@pytest.mark.skipif(django.VERSION < (6, 1), reason="Edit page actions arrived in Django 6.1")
def test_edit_page_shows_its_actions_and_runs_them(admin_client, monkeypatch):
    from django.contrib import admin
    from django.contrib.admin.options import ActionLocation
    from django.contrib.auth.models import Group

    ran_on = []

    @admin.action(description="Mark as checked")
    def mark_checked(modeladmin, request, queryset):
        ran_on.extend(queryset.values_list("name", flat=True))

    mark_checked.locations = [ActionLocation.CHANGE_FORM]
    group_admin = admin.site._registry[Group]
    monkeypatch.setattr(group_admin, "actions", [mark_checked])
    group = Group.objects.create(name="Editors")
    Group.objects.create(name="Others")
    url = f"/admin/auth/group/{group.pk}/change/"

    html = admin_client.get(url).content.decode()
    assert "Mark as checked" in html
    # A separate form, closed before the edit form, so Enter in a field saves.
    assert html.index('id="change-form-actions"') < html.index('id="group_form"')
    assert "</form>" in html[html.index('id="change-form-actions"') : html.index('id="group_form"')]

    names = re.findall(r'<select name="([^"]*action)"', html)
    assert len(names) == 1
    data = {names[0]: "mark_checked", "_selected_action": group.pk, "index": 0}
    assert admin_client.post(url, data).status_code == 302
    assert ran_on == ["Editors"]


def test_edit_page_without_actions_has_no_action_bar(admin_client):
    from django.contrib.auth.models import Group

    group = Group.objects.create(name="Editors")
    html = admin_client.get(f"/admin/auth/group/{group.pk}/change/").content.decode()
    assert "change-form-actions" not in html


@pytest.mark.skipif(django.VERSION < (6, 1), reason="_source_model arrived in Django 6.1")
def test_popup_form_passes_on_the_page_that_opened_it(admin_client):
    html = admin_client.get("/admin/auth/group/add/?_popup=1&_source_model=auth.user")
    assert '<input type="hidden" name="_source_model" value="auth.user">' in html.content.decode()


@pytest.mark.parametrize("page", ["one", "selected"])
def test_delete_pages_escape_text_saved_in_related_records(admin_client, monkeypatch, page):
    """A record with no admin page is listed as plain text, which must be escaped."""
    from django.contrib import admin
    from django.contrib.auth.models import Group

    group = Group.objects.create(name="Editors")
    related = ["Group: Editors", ["Note: <script>alert(1)</script>", ["Reply: deeper"]]]
    monkeypatch.setattr(
        admin.site._registry[Group],
        "get_deleted_objects",
        lambda objs, request: (related, {"group": 1}, set(), []),
    )
    if page == "one":
        response = admin_client.get(f"/admin/auth/group/{group.pk}/delete/")
    else:
        data = {"action": "delete_selected", "_selected_action": group.pk}
        response = admin_client.post("/admin/auth/group/", data)
    html = response.content.decode()
    assert "<script>alert(1)" not in html
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in html
    assert "Reply: deeper" in html
    assert "[&#x27;" not in html and "['" not in html


def test_every_page_of_a_long_list_can_be_reached(admin_client, monkeypatch):
    from django.contrib import admin
    from django.contrib.auth.models import Group

    monkeypatch.setattr(admin.site._registry[Group], "list_per_page", 2)
    Group.objects.bulk_create(Group(name=f"Group {n}") for n in range(5))

    def links(number):
        html = admin_client.get(f"/admin/auth/group/?p={number}").content.decode()
        shown = re.search(r">\s*(\d+/\d+)\s*<", html)[1]
        return shown, re.findall(r'p=(\d+)"[^>]*>\s*(Previous|Next)', html)

    assert links(1) == ("1/3", [("2", "Next")])
    assert links(2) == ("2/3", [("1", "Previous"), ("3", "Next")])
    assert links(3) == ("3/3", [("2", "Previous")])


def _refused_delete(admin_client, monkeypatch, perms, protected, query=""):
    from django.contrib import admin
    from django.contrib.auth.models import Group

    group = Group.objects.create(name="Editors")
    monkeypatch.setattr(
        admin.site._registry[Group],
        "get_deleted_objects",
        lambda objs, request: (["Group: Editors"], {"group": 1}, perms, protected),
    )
    url = f"/admin/auth/group/{group.pk}/delete/{query}"
    return admin_client.get(url).content.decode()


def test_refused_delete_gives_the_right_reason(admin_client, monkeypatch):
    no_permission = _refused_delete(admin_client, monkeypatch, {"note"}, [])
    assert "have permission to delete the following types" in no_permission
    assert "would require deleting the following protected" not in no_permission


def test_protected_delete_gives_the_right_reason_and_a_way_back(admin_client, monkeypatch):
    in_use = _refused_delete(admin_client, monkeypatch, set(), ["Note: in use"])
    assert "would require deleting the following protected" in in_use
    assert "have permission to delete the following types" not in in_use
    assert re.search(r'<a href="/admin/auth/group/"[^>]*>\s*Go back', in_use)


def test_delete_in_a_popup_stays_a_popup(admin_client, monkeypatch):
    html = _refused_delete(admin_client, monkeypatch, set(), [], "?_popup=1&_to_field=id")
    assert '<input type="hidden" name="_popup" value="1">' in html
    assert '<input type="hidden" name="_to_field" value="id">' in html


def test_deleting_in_a_popup_closes_the_popup(admin_client):
    from django.contrib.auth.models import Group

    group = Group.objects.create(name="Editors")
    url = f"/admin/auth/group/{group.pk}/delete/?_popup=1&_to_field=id"
    html = admin_client.get(url).content.decode()
    form = html[html.index("Are you sure") :]
    fields = dict(re.findall(r'<input type="hidden" name="([^"]+)" value="([^"]*)"', form))
    response = admin_client.post(url.split("?")[0], fields)
    assert "admin/popup_response.html" in [t.name for t in response.templates]
    assert not Group.objects.filter(pk=group.pk).exists()


def test_changing_another_users_password_shows_a_title(admin_client, django_user_model):
    user = django_user_model.objects.create_user("sam", password="pw-12345-test")
    html = admin_client.get(f"/admin/auth/user/{user.pk}/password/").content.decode()
    assert re.search(r"<h1[^>]*>\s*Change password: sam\s*</h1>", html)


def test_pages_have_a_browser_tab_title(admin_client):
    for url in ("/admin/", "/admin/auth/group/", "/admin/auth/group/add/"):
        title = re.search(r"<title>(.*?)</title>", admin_client.get(url).content.decode())[1]
        assert title.strip(" |"), url
