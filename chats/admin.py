from django.contrib import admin

from chats.models import Chat, ChatMember, ChatMessage

@admin.register(Chat)
class ChatAdmin(admin.ModelAdmin):
    list_display = ["__str__", "is_active"]
    list_filter = ["is_active", "chat_type"]
    readonly_fields = ["chat_type"]

    class ChatMemberInline(admin.TabularInline):
        model = ChatMember
        raw_id_fields = ["user"]
        fields = ["user"]
        extra = 0

        def has_add_permission(self, request, *args, **kwargs):
            return False

    inlines = [ChatMemberInline]


@admin.register(ChatMember)
class ChatMemberAdmin(admin.ModelAdmin):
    list_display = ["id", "user", "chat"]
    raw_id_fields = ["chat", "user"]
    search_fields = ["user__email", "user__username", "chat__title"]


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    ...
    # filter_horizontal = ["viewed_by"]
    # autocomplete_fields = ["viewed_by"]
