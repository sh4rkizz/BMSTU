# import time
# from django.contrib.auth.models import User
# from django.db.models import Count, Avg, Max, Q
# from django.core.management.base import BaseCommand
# import psycopg2

# from chats.models import Chat, ChatMember, ChatMessage


# def get_psql_connection():
#     connection = psycopg2.connect(
#         dbname="mgtu",
#         user='admin',
#         password='admin',
#         host='127.0.0.1',
#         port='5432'
#     )
#     # connection.autocommit = True
#     return connection


# class Command(BaseCommand):
#     def fetch(self):
#         connection = get_psql_connection()

#         with connection.cursor() as cursor:
#             cursor.execute("""
#                 SELECT DISTINCT u.id, u.username, u.date_joined FROM auth_user u;
#             """)
#             for user in cursor.fetchall():
#                 # user_id, username = user
#                 print(user)

#         connection.close()

#     def handle(self, *args, **options):
#         # for c in Chat.objects.all():
#         #     print(c.chatmember_set.all())

#         Chat.objects.filter(title="123").count()




#         # chat = Chat(title="Perl")
#         # chat.title = "Perl2"
#         # chat.save() # insert

#         # chat.title = "Perl3"
#         # chat.save() # update ..., title = 'Perl3' where id = chat.id
#         # chat.save(update_fields=["title"]) # update title = 'Perl3' where id = chat.id

#         # chat_qs = Chat.objects.filter(title__startswith="Python").filter(id=1)[0:10]
#         # if not user.is_admin:
#         #     chat_qs = chat_qs.filter(is_archived=False)

#         # print(chat_qs)


#         # for chat in chat_qs:
#         #     ...
#         # print(chat2)

#         # PYTHON
#         # PERL3

#         # : PYTHON



#         # chat = .filter.first()
#         # if not chat:
#         #     ...


#         # select from Post where category_id = <c.id>
#         # select from Post where title like %css%;
#         # title__icontains
#         # css

# #
#         # p = Post(title="Intro", text="...", category=c)
#         # p = Post(title="Intro", text="...", category_id=c.id)



#         # message = ChatMessage.objects.filter.first()
#         # message.viewed_by = User.objects.filter()...[:]

#         # message.viewed_by.add(1, 2, 3, 4, 5)
#         # update set ... ON CONFLICT IGNORE

#         # LIMIT 3
#         # [:3]

#         # LIMIT 9 OFFSET 1
#         # [1:10]

#     # message.v = Tag.objects.all()[:3]

#         # chat = Chat.objects.first()
#         # select_related : o2m, o2o

#         # User.objects.filter(id=chat.user_id)

#         # chat: Chat .id = 1
#         # print(chat.chatmember_set.all())




#         # (id , user_id , chat_id , username, last_login, is_superuser)

#         # print(chat.user.username)


#         # self.fetch()

#         # for user in User.objects.only("id", "username", "date_joined"):
#         #     print(user.email_user())

#         # (id, username, date_joined) : User(id=id, username=username, date_joined=date_joined)



#         # SELECT DISTINCT u.id, u.username, u.date_joined FROM auth_user u;
#         # list(Chat.objects.filter().order_by("-id"))

#         # sodfmgksmdfgklmsklgfd


#         # user = User.objects.filter(id=3).first()
#         # user.delete() <-

#         # begin
#         # ChatMember.objects.filter(user_id=3).delete()
#         # ChatMessage.objects.filter(user_id=3).delete()
#         # ...
#         # User.objects.filter(id=3).delete()
#         # commit

#         # TO DELETE
#         # VOID :

#         # PROTECT:
#         # ERROR:  update or delete on table "auth_user" violates foreign key constraint "django_admin_log_user_id_c564eba6_fk_auth_user_id" on table "django_admin_log"
#         # DETAIL:  Key (id)=(1) is still referenced from table "django_admin_log".


#         # SET NULL
#         # User.objects.filter(id=3).delete()
#         # ChatMember.objects.filter(user_id=3) .user_id = NULL
#         #

#         # DO NOTHING
#         # User.objects.filter(id=3).delete()
#         #  - ChatMember.objects.filter(user_id=3) .user_id = 3

#         # user_id : int = 3
#         # fk


#         # ChatMember(user_id=3, chat_id=1)
#         # ChatMember(user_id=3, chat_id=2)
#         # ChatMember(user_id=3, chat_id=3)


#         # ChatMessage(author_id=3, chat_id=1, content="Привет")
#         # ChatMessage(author_id=3, chat_id=2, content="Привет")
#         # ChatMessage(author_id=3, chat_id=3, content="Привет")



#         # try:
#         #     Chat.objects.get(title="123")
#         #     Chat.objects.get(title="123")
#         # except Chat.DoesNotExist:
#         #     ...
#         # except Chat.MultipleObjectsReturned:
#         #     ...

#         # # for chat in Chat.objects.order_by("id").annotate(member_cnt=Count("chatmember")):
#         # #     print(chat.id, chat.member_cnt)
#         # message = ChatMessage.objects.last()
#         # # print(message.viewed_by.all())
#         # message.viewed_by.remove(*[1])

#         # (1)
#         # (1)

#         # ChatMessage




#         # chat_qs = Chat.objects.values_list("id", flat=True)

#             # .annotate(member_cnt=Count("chatmember", filter=Q(chatmember__user__username="a.mahonsdfgin"))) \
#             # .aggregate(avg_member_cnt=Avg("member_cnt"), max_member_cnt=Max("member_cnt"))

#         # FROM (SELECT COUNT("chats_chatmember"."id") FILTER (WHERE "auth_user"."username" = 'a.mahonin')
#         # print(list(chat_qs))
#         # [(), (), ()] -> [1, 3, 5]


#         # # print(chat_qs)

#         # # for chat in Chat.objects.order_by("id").annotate(member_cnt=Count("chatmember")):
#         # #     ...

#         # # chat_qs = Chat.objects \
#         # #     .filter(title__iendswith="aaa") \
#         # #     .filter(title__istartswith="aaa")
#         # # # list(chat_qs)

#         # # Chat.objects.filter(title__iendswith="aaa").first()
#         # # set(Chat.objects.filter(title__iendswith="aaa"))
#         # # list(Chat.objects.filter(title__iendswith="aaa"))

#         # # for I in Chat.objects.filter(title__iendswith="aaa"):
#         # #     ...
#         # # # AAA === AAA

#         # # Post.objects.best_posts()

#         # # chat = Chat.objectsskjdfng.filter(creator__email__="z@m.ru").first()
#         # # select chat where creator.email = "z@m.ru"

#         # # .filter(title="123",)

#         # # not None -> .update(title="123", is_active: False)
#         # # None -> .create(title="123", is_active: False)


#         # select * WHERE title="123", description="123"
#         # insert values

#         chat, is_created = Chat.objects.get_or_create(
#             title="123", description="123",
#             defaults={"is_active": False}
#         )

#         chat = Chat.objects.create(title="123", description="123", is_active=False)
#         is_created = True

#         # select title="123", description="123",
#         chat = Chat.objects.create(title="123", description="123", is_active=False)
#         is_created = True
#         # insert values

#         # update set defaults={"is_active": False} where title="123", description="123",
#         is_created = False

#         # add(tag)
#         # chat, is_created = Chat.objects.update_or_create(
#         #     title="123",
#         #     defaults={"is_active": False}
#         # )

#         # Post.objects.create_draft(title="123")
#         # # print(chats_cnt)

#         tags_ids = list(Tag.objects.values_list("id", flat=True))
#         [1, 2, 3, 4, 5]
#         p.tags.add(1, 2, 3, 4, 5)
#         p.tags.remove(1, 2, 3, 4, 5)

#         tag1 < (1, 2) > post2

#         post1.tags.clear()

#         # p.tags.create(title="")

#         # # # list(chat.creator.chat_set.all())

#         # # # print(chat.creator)


#         # # # for i in range(10):
#         # # #     user_obj = User.objects.filter(id=i).first()
#         # # #     user_obj.delete()
#         # # #     time.sleep(1)
