from django.urls import path
from . import views


urlpatterns = [
    path("", views.shop_view, name="shop"),
    path("product/<int:product_id>/", views.product_detail_view, name="product_detail"),
    path("product/<int:product_id>/review/", views.post_review_view, name="post_review"),
    path("review/<int:review_id>/edit/", views.edit_review_view, name="edit_review"),
    path("review/<int:review_id>/delete/", views.delete_review_view, name="delete_review"),
]
