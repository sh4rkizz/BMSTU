from datetime import datetime
from django.db import models

from mgtu.managers import ChatManager, ChatMemberManager


# <app_name>_chat
class Chat(models.Model):
    objects = ChatManager()
    objectsskjdfng = ChatManager()

    TYPE_GROUP = "group"
    TYPE_SECRET = "secret"

    CHAT_TYPES = [
        ("group", "Групповой чат"),
        (TYPE_SECRET, "Секретный чат")
    ]
    # uint_id = models.UUIDField(primary_key=True)

    title = models.CharField(verbose_name="Название", max_length=255, null=True, blank=False, db_index=True)
    is_active = models.BooleanField(verbose_name="Активно?", default=True)

    creator = models.ForeignKey("auth.User", verbose_name="Создатель чата", on_delete=models.CASCADE, null=True)
    chat_type = models.CharField(verbose_name="Тип чата", max_length=32, choices=CHAT_TYPES, default=TYPE_SECRET)

    is_deactivated_at = models.DateTimeField(_(""), auto_now=False, auto_now_add=False)

    # id title creator_id chat_type
    # (1, "123", 1, "secret")
    # (2, "123", 1, "secret")

    class Meta:
        verbose_name = "Чат"
        verbose_name_plural = "Чаты"
        ordering = ["id"] # ORDER BY id ASC

    def __str__(self):
        return f"Чат #{self.id}: {self.title}"

    def set_not_active(self):
        self.is_active = False
        self.is_deactivated_at = datetime.now()
        self.save(update_fields=["is_active", "is_deactivated_at"])


# "a.mahonin"
# Chat.objects.filter(creator__username="a.mahonin")



# chat: Chat
# chat.id -> id
# chat.pk -> uint_id


# blogposts
# <appname>_<modelname>


# class Posts(models.Model):
#     class Meta:
        # db_table = "blogposts"
        # chats_posts


# Posts.objects.exclude()

# chat = Chat.objects.filter().first()
# chat: Chat

# chat.id
# chat.title
# chat.pk # id

# blogposts

# chats_post <- blogposts

# m2m
# chats_chatmember


class ChatMember(models.Model):
    objects = ChatMemberManager()

    chat = models.ForeignKey("chats.Chat", verbose_name="Чат", on_delete=models.CASCADE)
    user = models.ForeignKey("auth.User", verbose_name="Пользователь", on_delete=models.CASCADE)

    class Meta:
        unique_together = [
            ["chat", "user"]
        ]
        verbose_name = "Пользователь в чате"
        verbose_name_plural = "Пользователи в чатах"

    def __str__(self):
        return f"Пользователь #{self.user_id} в чате #{self.chat_id}"

# 2.5 МБ

# message 1 [sdjfgjdsnfgojd
# sodfjgosdjf]

# message 2 [giosgsdfgsdf
# osjdnfgiojsdiofgj]


class ChatMessage(models.Model):
    content = models.TextField(verbose_name="Текст сообщения", null=False, max_length=4095)
    author = models.ForeignKey("auth.User", on_delete=models.CASCADE, related_name="written_by")
    chat = models.ForeignKey("chats.Chat", on_delete=models.CASCADE)

    # on conflict do nothing
    viewed_by = models.ManyToManyField("auth.User", verbose_name="Польщочатели, которые видели сообщение")
    is_active = models.BooleanField(verbose_name="Активно?", default=True)

    class Meta:
        verbose_name = "Сообщение в чате"
        verbose_name_plural = "Сообщения в чатах"

# chats_chatmessageviewed_by :
#     id : int
#     chatmessage_id :: fk
#     user_id :: fk




# chat: Chat
# chat_ids: list
# chat_ids: set

# chat_message_qs = ChatMessage.objects.filter(is_active=True)
# if not user.is_superuser:
#     chat_message_qs = chat_message_qs.filter(chat_id__in=chat_ids)



# queryset


# ChatMessage.objects.exclude()
# ChatMessage.objects.all()
# ChatMessage.objects.values()
# ChatMessage.objects.values_list()
# ChatMessage.objects.annotate()
# ChatMessage.objects.aggregate()