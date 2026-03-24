from django.contrib import admin
from app1.models import Board


@admin.register(Board)
class BoardAdmin(admin.ModelAdmin):
    list_display = ('user', 'location', 'piece')
    list_filter = ('user',)
    search_fields = ('user__username', 'location', 'piece')
