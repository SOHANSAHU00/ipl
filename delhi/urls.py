from django.urls import path
from delhi.views import *

app_name="newthing"
urlpatterns=[
    path('captain/',captain,name='captain'),
    path('vicecaptain/',vicecaptain,name='vicecaptain')
]
