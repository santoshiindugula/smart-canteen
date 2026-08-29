from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count

from menu.models import FoodItem
from orders.models import OrderItem


@login_required
def recommendations(request):

    # --------------------------------------------------
    # 1. Get the customer's previous ordered food items
    # --------------------------------------------------

    previous_items = OrderItem.objects.filter(
        order__customer=request.user
    ).select_related(
        "food_item"
    )

    # --------------------------------------------------
    # 2. Count how many times each food was ordered
    # --------------------------------------------------

    food_frequency = {}

    for item in previous_items:

        food_id = item.food_item.id

        if food_id not in food_frequency:
            food_frequency[food_id] = 0

        food_frequency[food_id] += item.quantity

    # --------------------------------------------------
    # 3. Find customer's favourite categories
    # --------------------------------------------------

    category_frequency = {}

    for item in previous_items:

        category = item.food_item.category

        if category not in category_frequency:
            category_frequency[category] = 0

        category_frequency[category] += item.quantity

    # --------------------------------------------------
    # 4. Get currently available food
    # --------------------------------------------------

    foods = FoodItem.objects.filter(
        available=True
    )

    recommendations_list = []

    # --------------------------------------------------
    # 5. Calculate recommendation score
    # --------------------------------------------------

    for food in foods:

        score = 0
        reasons = []

        # Popularity score
        score += food.popularity

        if food.popularity > 0:
            reasons.append("Popular choice")

        # Previous order score
        previous_count = food_frequency.get(
            food.id,
            0
        )

        if previous_count > 0:

            score += previous_count * 20

            reasons.append(
                "You ordered this before"
            )

        # Category preference score
        category_count = category_frequency.get(
            food.category,
            0
        )

        if category_count > 0:

            score += category_count * 10

            reasons.append(
                f"You often choose {food.category}"
            )

        # If there is no reason yet
        if not reasons:

            reasons.append(
                "Popular item on today's menu"
            )

        recommendations_list.append(
            {
                "food": food,
                "score": score,
                "reasons": reasons
            }
        )

    # --------------------------------------------------
    # 6. Sort by highest recommendation score
    # --------------------------------------------------

    recommendations_list.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    # --------------------------------------------------
    # 7. Show top 6 recommendations
    # --------------------------------------------------

    recommendations_list = recommendations_list[:6]

    # --------------------------------------------------
    # 8. Personalized message
    # --------------------------------------------------

    if previous_items.exists():

        message = (
            "🤖 Based on your previous orders "
            "and food preferences, here are "
            "your personalized picks."
        )

    else:

        message = (
            "👋 You're new here! We've selected "
            "popular items from today's menu "
            "for you."
        )

    return render(
        request,
        "recommendations.html",
        {
            "recommendations": recommendations_list,
            "message": message,
        }
    )