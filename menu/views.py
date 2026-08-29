from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import FoodItem


def home(request):
    foods = FoodItem.objects.filter(available=True)

    return render(request, "home.html", {
        "foods": foods
    })


def add_to_cart(request, food_id):
    food = get_object_or_404(
        FoodItem,
        id=food_id,
        available=True
    )

    cart = request.session.get("cart", {})

    food_id = str(food_id)

    if food_id in cart:
        cart[food_id] += 1
    else:
        cart[food_id] = 1

    request.session["cart"] = cart
    request.session.modified = True

    messages.success(
        request,
        f"{food.name} added to cart!"
    )

    return redirect("home")


def cart(request):
    cart_data = request.session.get("cart", {})

    cart_items = []
    total = 0

    for food_id, quantity in cart_data.items():

        food = get_object_or_404(
            FoodItem,
            id=food_id
        )

        item_total = food.price * quantity

        cart_items.append({
            "food": food,
            "quantity": quantity,
            "item_total": item_total
        })

        total += item_total

    return render(request, "cart.html", {
        "cart_items": cart_items,
        "total": total
    })


def remove_from_cart(request, food_id):

    cart = request.session.get("cart", {})

    food_id = str(food_id)

    if food_id in cart:
        del cart[food_id]

    request.session["cart"] = cart
    request.session.modified = True

    return redirect("cart")