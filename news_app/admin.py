from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User, Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.db.models.signals import post_migrate
from django.dispatch import receiver

from .models import Category, News


@receiver(post_migrate)
def create_manager_group(sender, **kwargs):
    if sender.name != 'news_app':
        return
    group, _ = Group.objects.get_or_create(name='Менеджеры')
    ct = ContentType.objects.get_for_model(News)
    permissions = Permission.objects.filter(
        content_type=ct,
        codename__in=['add_news', 'change_news', 'view_news'],
    )
    group.permissions.set(permissions)


admin.site.unregister(User)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'email', 'get_role', 'is_active']
    list_filter = ['groups', 'is_staff', 'is_superuser', 'is_active']
    search_fields = ['username', 'email']

    def get_role(self, obj):
        if obj.is_superuser:
            return 'Суперадмин'
        if obj.groups.filter(name='Менеджеры').exists():
            return 'Менеджер'
        return '-'
    get_role.short_description = 'Роль'

    def get_fieldsets(self, request, obj=None):
        if not obj:
            return self.add_fieldsets
        if request.user.is_superuser:
            return [
                (None, {'fields': ('username', 'password')}),
                ('Личные данные', {'fields': ('first_name', 'last_name', 'email')}),
                ('Права доступа', {'fields': ('is_active', 'is_staff', 'is_superuser')}),
            ]
        return super().get_fieldsets(request, obj)

    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        if not request.user.is_superuser:
            for field in ['is_superuser', 'user_permissions', 'groups']:
                if field in form.base_fields:
                    del form.base_fields[field]
        return form

    def has_view_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_add_permission(self, request):
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        if not change and not obj.is_superuser:
            group = Group.objects.get(name='Менеджеры')
            obj.groups.add(group)
            obj.is_staff = True
            obj.save()


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'slug']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'created_at', 'updated_at']
    list_filter = ['category', 'created_at']
    search_fields = ['title', 'content']
    list_select_related = ['category']
    date_hierarchy = 'created_at'

    def get_readonly_fields(self, request, obj=None):
        if not request.user.is_superuser:
            return ['created_at', 'updated_at', 'category']
        return ['created_at', 'updated_at']

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser
