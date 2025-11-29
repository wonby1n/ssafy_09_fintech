from django.urls import path
from . import views

app_name = 'news'

urlpatterns = [
    path('', views.index, name='index'),
    path('api/list/', views.news_list, name='news_list'),
    path('save/', views.save_news, name='save_news'),
    path('<int:news_pk>/bookmark/', views.bookmark_news, name='bookmark_news'),
]