from django.db import models
from django.db.utils import IntegrityError


class ChatManager(models.Manager):
    def available_for_user(self, user_id):
        from chats.models import ChatMember

        # select ... from chats_chatmember where user_id = <user_id>
        chat_member_qs = ChatMember.objects.filter(user_id=user_id)
        chat_ids = list(chat_member_qs.values_list("chat_id", flat=True))

        # select ... from chats_chat where id in <chat_ids> and is_active is true ...
        return self.filter(id__in=chat_ids, is_active=True)

    def active(self):
        return self.filter(is_active=True)


class ChatMemberManager(models.Manager):
    def create_unique_member(self, chat_id, user_id):
        # (user_id=1, chat_id=1)
        # (user_id=1, chat_id=1)
        # (user_id=1, chat_id=1)
        chatmember_props = {"user_id": user_id, "chat_id": chat_id}

        chatmember = self.filter(**chatmember_props).first()
        if chatmember is not None:
            return chatmember

        try:
            chatmember = self.create(**chatmember_props)
            # (user_id=1, chat_id=1)
            return chatmember

        except IntegrityError:
            # (user_id=1, chat_id=1)
            # (user_id=1, chat_id=1)
            chatmember = self.filter(**chatmember_props).first()
            return chatmember
