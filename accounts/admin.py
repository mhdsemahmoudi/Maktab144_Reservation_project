from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser

    list_display = (
        'phone',
        'email',
        'first_name',
        'last_name',
        'role',
        'is_active',
        'is_staff',
    )
    list_filter = ('role', 'is_active', 'is_staff', 'gender')
    search_fields = ('phone', 'email', 'first_name', 'last_name')
    ordering = ('-created_at',)

    readonly_fields = (
        'created_at',
        'updated_at',
        'last_login',
        'date_joined',
    )

    fieldsets = (
        (None, {'fields': ('phone', 'password')}),
        (
            'Personal Info',
            {
                'fields': (
                    'first_name',
                    'last_name',
                    'email',
                    'gender',
                    'birth',
                    'address',
                )
            },
        ),
        (
            'Role & Permissions',
            {
                'fields': (
                    'role',
                    'is_active',
                    'is_staff',
                    'is_superuser',
                    'groups',
                    'user_permissions',
                )
            },
        ),
        (
            'Dates',
            {
                'fields': (
                    'last_login',
                    'date_joined',
                    'created_at',
                    'updated_at',
                )
            },
        ),
    )

    add_fieldsets = (
        (
            None,
            {
                'classes': ('wide',),
                'fields': (
                    'phone',
                    'email',
                    'first_name',
                    'last_name',
                    'role',
                    'is_active',
                    'password1',
                    'password2',
                ),
            },
        ),
    )