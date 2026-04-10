from django.contrib import admin
from django.urls import path

from mgtu.views import ListChatsView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', ListChatsView.as_view(), name="list_chats"),
]
