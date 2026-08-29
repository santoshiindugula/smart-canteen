from django.contrib import admin
from .models import FoodItem


@admin.register(FoodItem)
class FoodItemAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'category',
        'price',
        'available',
        'popularity',
    )

    list_filter = (
        'category',
        'available',
    )

    search_fields = (
        'name',
        'description',
    )