from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),   # <--- here
    path('', views.all_list, name='home'),
    path('add-to-cart/<int:pk>/', views.add_to_cart_item, name='add_to_cart'),
    path('cart/', views.add_cart_view, name='add_cart_view'),
    path('buy-now/<int:pk>/', views.buy_now, name='buy_now'),

    path('remove-cart/<int:pk>/', views.remove_cart, name='remove_cart'),
    path('category/<str:category_name>/', views.category_view, name='category_view'),
    path('contact/', views.contact, name='contact'),
    path('chat/', views.restaurant_faq_chat, name='restaurant_faq_chat'),
    path('points/',views.points_view,name="points"),

    path("profile/", views.profile_dashboard, name="profile"),

]
