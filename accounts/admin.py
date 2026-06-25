from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUsers

class CustomUserAdmin(UserAdmin):
    model = CustomUsers
    # Display columns in the admin user list view
    list_display = ['username', 'email', 'phone_number', 'role']
    
    # Expose custom fields when editing a user profile
    fieldsets = UserAdmin.fieldsets + (
        ('Extra Info', {'fields': ('role', 'phone_number')}),
    )
    # Expose custom fields when creating a user profile
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Extra Info', {'fields': ('role', 'phone_number')}),
    )

admin.site.register(CustomUsers, CustomUserAdmin)