from django.contrib import admin
from django.urls import path, include

urlpatterns = [

    path(
        "admin/",
        admin.site.urls
    ),

    path(
        "",
        include("menu.urls")
    ),

    path(
        "orders/",
        include("orders.urls")
    ),

    path(
        "accounts/",
        include("django.contrib.auth.urls")
    ),

    # 🤖 AI Food Recommendations
    path(
        "recommendations/",
        include("recommendations.urls")
    ),

]