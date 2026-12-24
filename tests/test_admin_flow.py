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
