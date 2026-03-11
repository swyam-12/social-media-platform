from django.contrib import admin
from django.urls import path
from django.http import HttpResponse
from django.contrib.auth import views as auth_views
from accounts.views import register
from accounts.views import send_friend_request
from accounts.views import search_users
from posts.views import post_list_api




def home(request):
    return HttpResponse("Welcome to Social Media Platform")


urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('register/', register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('search/', search_users, name='search_users'),

    path('api/posts/', post_list_api, name='post_api'),
]
