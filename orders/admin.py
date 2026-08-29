from django.contrib import admin
from .models import Order, OrderItem


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'customer',
        'status',
        'total_amount',
        'created_at'
    )

    list_filter = (
        'status',
        'created_at'
    )


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):

    list_display = (
        'order',
        'food_item',
        'quantity',
        'price'
    )