from django.db import models

from mgtu.managers import ChatManager, ChatMemberManager


# <app_name>_chat
class Chat(models.Model):
    objects = ChatManager()

    TYPE_GROUP = "group"
    TYPE_SECRET = "secret"

    CHAT_TYPES = [
        (TYPE_GROUP, "Групповой чат"),
        (TYPE_SECRET, "Секретный чат")
    ]

    title = models.CharField(verbose_name="Название", max_length=255)
    is_active = models.BooleanField(verbose_name="Активно?", default=True)

    creator = models.ForeignKey("auth.User", verbose_name="Создатель чата", on_delete=models.SET_NULL, null=True, blank=True)
    chat_type = models.CharField(verbose_name="Тип чата", max_length=32, choices=CHAT_TYPES, default=TYPE_SECRET)

    class Meta:
        verbose_name = "Чат"
        verbose_name_plural = "Чаты"

    def __str__(self):
        return f"Чат #{self.id}: {self.title}"

    def set_not_active(self):
        self.is_active = False
        self.save(update_fields=["is_active"])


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


class ChatMessage(models.Model):
    content = models.TextField(verbose_name="Текст сообщения", null=False)
    author = models.ForeignKey("auth.User", on_delete=models.CASCADE, related_name="written_by")
    chat = models.ForeignKey("chats.Chat", on_delete=models.CASCADE)

    # on conflict do nothing
    viewed_by = models.ManyToManyField("auth.User", verbose_name="Польщочатели, которые видели сообщение")
    is_active = models.BooleanField(verbose_name="Активно?", default=True)

    class Meta:
        verbose_name = "Сообщение в чате"
        verbose_name_plural = "Сообщения в чатах"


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