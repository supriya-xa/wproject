# weather/urls.py
from django.urls import path
from . import views

app_name = 'weather'

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('post/', views.CreatePhotoView.as_view(), name='post'),  
    path('post_done/',views.PostSuccessView.as_view(), name = 'post_done'),
    path('weather/<int:category>',views.CategoryView.as_view(),
         name = 'weathers_cat'),
    path('user-list/<int:user>',views.UserView.as_view(),
         name = 'user_list'),
    path('weather-detail/<int:pk>',views.DetailView.as_view(),
         name = 'weather_detail'),
    path('mypage/', views.MypageView.as_view(), name = 'mypage'),
    path('weather/<int:pk>/delete/',views.PhotoDeleteView.as_view(),
         name = 'weather_delete'),
]