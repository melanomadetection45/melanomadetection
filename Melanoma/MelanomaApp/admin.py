from django.contrib import admin

from MelanomaApp.models import *

# Register your models here.
admin.site.register(LoginTable)
admin.site.register(UserTable)
admin.site.register(RepliesTable)
admin.site.register(FeedbackTable)