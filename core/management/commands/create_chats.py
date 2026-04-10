from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from chats.models import Chat, ChatMember


class Command(BaseCommand):
    def add_arguments(self, parser):
        parser.add_argument('--ratio', dest="ratio", type=int, required=True)

    def handle(self, *args, **options):
        user_id = 1
        chats_cnt = options["ratio"]

        # for i in range(chats_cnt):
        #     chat = Chat(title=f"chat_fb_${i}")
        #     chat.save() # <- SQL insert
            # insert (user_id=1, ..., ...)

        #     chatmember = ChatMember(user_id=user_id, chat_id=chat.id)
        #     chatmember.save()  # <- SQL insert

        # ratio == 50 : 100 SQL запросов
        # ratio == 500 : 1000 SQL запросов
        # ratio == 5000 : 10000 SQL запросов

        #
        new_chats_qs = Chat.objects.filter(title__contains=f"chat_fb_#")
        chats_to_update = []

        LIMIT = 50_000
        for chat in new_chats_qs:
            chat.title = chat.title.replace("chat_fb_$", "chat_fb_#")
            chats_to_update.append(chat)

            if len(chats_to_update) >= LIMIT:
                Chat.objects.bulk_update(chats_to_update, batch_size=250, fields=["title"])
                chats_to_update.clear()
                # chats_to_update = []

        if len(chats_to_update):
            Chat.objects.bulk_update(chats_to_update, batch_size=250, fields=["title"])
