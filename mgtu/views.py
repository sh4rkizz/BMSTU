from django.http import JsonResponse
from django.views import View
# from django.views.generic.base import FormView
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.utils import IntegrityError

from chats.models import ChatMember, Chat

# utils.py
def str_to_int(uid, default=None):
    try:
        return int(uid)
    except ValueError:
        return default


class ListChatsView(LoginRequiredMixin, TemplateView):
    template_name = "chats/list_chats.html"

    def get_context_data(self, **kwargs):
        # [O(N) + 1 sql query]
        # select c.id, c.title, c.is_active from chats_chat c ...
        # select cr.id, cr.username from auth_user where id = 1
        # select cr.id, cr.username from auth_user where id = 2
        # select cr.id, cr.username from auth_user where id = 3
        # select cr.id, cr.username from auth_user where id = 4
        # ...

        # SELECT_RELATED [1 sql query]
        # select c.id, c.title, c.is_active, cr.id, cr.username from chats_chat c left join auth_user cr ON c.creator_id = cr.id ...

        # PREFETCH_RELATED [2 sql query]
        # select c.id, c.title, c.is_active from chats_chat c ...
        # creator_ids: list = [chat.author_id for chat in chats]
        # select u.id, u.username from auth_user where id in (creator_ids)

        uid = str_to_int(request.POST.get('uid'), default=0)

        context = super().get_context_data(**kwargs)
        available_chats = Chat.objects \
            .available_for_user(self.request.user.pk) \
            .prefetch_related("chatmember_set__user")
        context["chats"] = available_chats
        return context


class AddToChatView(View):
    http_method_names = ["post"]

    def post(self, request, chat_id, user_id, *args, **kwargs):
        if not request.user.is_authenticated:
            return JsonResponse({}, status=401)

        available_chats = Chat.objects.available_for_user(self.request.user.pk)
        if not available_chats.filter(id=chat_id).exists():
            return JsonResponse({"error": "Not your chat to edit"}, status=403)

        chatmember = ChatMember.objects.create_unique_member(chat_id=chat_id, user_id=user_id)
        return JsonResponse({"detail": "User added successfully", "chatmember_id": chatmember.pk}, status=200)

class DeactivateChatView(View):
    http_method_names = ["post"]

    def post(self, request, chat_id, *args, **kwargs):
        if not request.user.is_authenticated:
            return JsonResponse({}, status=401)

        available_chat = Chat.objects.available_for_user(self.request.user.pk).filter(id=chat_id).first()
        available_chat.set_not_active() # <- инкапсулированный SQL-запрос на insert
        return JsonResponse({"detail": "Chat deactivated successfully", "chat_id": available_chat.pk}, status=200)
