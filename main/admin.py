from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import Inquiry

@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'email',
        'phone',
        'service',
        'created_at'
    )

    search_fields = ('name', 'email')

    list_filter = ('service', 'created_at')
