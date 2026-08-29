from django.urls import path
from . import views


urlpatterns = [

    path(
        "checkout/",
        views.checkout,
        name="checkout"
    ),

    path(
        "history/",
        views.order_history,
        name="order_history"
    ),

    path(
        "cancel/<int:order_id>/",
        views.cancel_order,
        name="cancel_order"
    ),

    path(
        "analytics/",
        views.analytics_dashboard,
        name="analytics_dashboard"
    ),

]