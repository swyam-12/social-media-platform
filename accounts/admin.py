from django.contrib import admin
from .models import User, FriendRequest, Follow, Notification

admin.site.register(User)
admin.site.register(FriendRequest)
admin.site.register(Follow)
admin.site.register(Notification)
