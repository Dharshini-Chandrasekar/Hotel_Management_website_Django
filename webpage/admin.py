from django.contrib import admin
from .models import contact_page

@admin.register(contact_page)
class ContactPageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'added_on')
    search_fields = ('name', 'email', 'message')
    list_filter = ('added_on',)
