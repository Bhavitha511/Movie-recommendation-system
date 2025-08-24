from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('genre/<str:genre>/', views.filter_by_genre, name='filter_by_genre'),
    path('login/', views.custom_login, name='login'),
    path('signup/', views.signup, name='signup'),
    path('logout/', views.user_logout, name='logout'),
    path('search/', views.search, name='search'),
    path('review/<int:show_id>/', views.add_review, name='add_review'),
    path('reviews/<int:show_id>/', views.view_reviews, name='view_reviews'),
    path('reviews/<int:review_id>/edit/', views.edit_review, name='edit_review'),
    path('reviews/<int:review_id>/delete/', views.delete_review, name='delete_review'),
    path('add-show/', views.add_show, name='add_show'),
]
