from django.contrib import admin
from .models import Payroll, Contact


@admin.register(Payroll)
class PayrollAdmin(admin.ModelAdmin):
    list_display = ('payroll_name', 'dep_name', 'phone', 'salary', 'created_at')
    search_fields = ('payroll_name', 'dep_name')
    list_filter = ('dep_name', 'created_at')
    ordering = ('-created_at',)
    readonly_fields = ('created_at',)
    list_per_page = 25


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'contact_number', 'email', 'created_at')
    search_fields = ('first_name', 'last_name', 'email')
    list_filter = ('created_at',)
    ordering = ('-created_at',)
    readonly_fields = ('created_at',)
    list_per_page = 25
