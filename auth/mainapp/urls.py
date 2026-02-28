from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('protected/', views.protected, name='protected'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register, name='register'),
    path('protected-1/', views.protected_1, name='protected_1'),
    path('protected-2/', views.protected_2, name='protected_2'),
    path('protected-3/', views.protected_3, name='protected_3'),
    path('forbidden/', views.forbidden, name='forbidden')
]