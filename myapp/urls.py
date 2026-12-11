from django.urls import path
from . import views
app_name = 'myapp'
urlpatterns = [
    path('', views.index, name='index'),

    path('add/', views.create_item, name='create_item'),

    path('<int:item_id>/', views.detail, name='detail'),
    
    path('update/<int:item_id>/', views.update_item, name='update_item'),
    path('delete/<int:item_id>/', views.delete_item, name='delete_item'),
]
