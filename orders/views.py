from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Sum, Count

from .models import Order, OrderItem
from menu.models import FoodItem


@login_required
def checkout(request):

    cart = request.session.get("cart", {})

    if not cart:
        messages.warning(
            request,
            "Your cart is empty."
        )
        return redirect("home")

    order = Order.objects.create(
        customer=request.user,
        status="Pending",
        total_amount=0
    )

    total = 0

    for food_id, quantity in cart.items():

        food = FoodItem.objects.get(
            id=food_id
        )

        item_total = food.price * quantity

        OrderItem.objects.create(
            order=order,
            food_item=food,
            quantity=quantity,
            price=food.price
        )

        total += item_total

    order.total_amount = total
    order.save()

    # Empty cart
    request.session["cart"] = {}
    request.session.modified = True

    messages.success(
        request,
        f"Order #{order.id} placed successfully!"
    )

    return redirect("order_history")


@login_required
def order_history(request):

    orders = Order.objects.filter(
        customer=request.user
    ).prefetch_related("items").order_by(
        "-created_at"
    )

    return render(
        request,
        "order_history.html",
        {
            "orders": orders
        }
    )


@login_required
def cancel_order(request, order_id):

    order = Order.objects.get(
        id=order_id,
        customer=request.user
    )

    # Only allow cancellation before completion
    if order.status not in ['Completed', 'Cancelled']:

        order.status = 'Cancelled'
        order.save()

        messages.success(
            request,
            f"Order #{order.id} has been cancelled."
        )

    else:

        messages.warning(
            request,
            "This order cannot be cancelled."
        )

    return redirect("order_history")


# ==========================================================
# ADMIN ANALYTICS
# ==========================================================

def is_admin(user):
    return user.is_authenticated and user.is_staff


@user_passes_test(is_admin)
def analytics_dashboard(request):

    # Total orders
    total_orders = Order.objects.count()

    # Total revenue
    total_revenue = (
        Order.objects
        .filter(status__in=[
            "Pending",
            "Preparing",
            "Ready",
            "Completed"
        ])
        .aggregate(total=Sum("total_amount"))
        ["total"]
        or 0
    )

    # Pending orders
    pending_orders = Order.objects.filter(
        status="Pending"
    ).count()

    # Completed orders
    completed_orders = Order.objects.filter(
        status="Completed"
    ).count()

    # Cancelled orders
    cancelled_orders = Order.objects.filter(
        status="Cancelled"
    ).count()

    # Most popular foods
    top_foods = (
        OrderItem.objects
        .values(
            "food_item__name"
        )
        .annotate(
            total_sold=Sum("quantity")
        )
        .order_by(
            "-total_sold"
        )[:5]
    )

    # Most popular single food
    most_popular = top_foods[0] if top_foods else None

    # Food inventory
    total_food_items = FoodItem.objects.count()

    available_food_items = FoodItem.objects.filter(
        available=True
    ).count()

    context = {

        "total_orders": total_orders,

        "total_revenue": total_revenue,

        "pending_orders": pending_orders,

        "completed_orders": completed_orders,

        "cancelled_orders": cancelled_orders,

        "top_foods": top_foods,

        "most_popular": most_popular,

        "total_food_items": total_food_items,

        "available_food_items": available_food_items,

    }

    return render(
        request,
        "analytics.html",
        context
    )