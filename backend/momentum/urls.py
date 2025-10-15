from django.urls import path
from .views import chatView
urlpatterns = [
  # path('create-jpg/',createJpg),
  path('chat/',chatView),
]