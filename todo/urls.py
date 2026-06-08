from django.urls import path
from .views import index_view, detail_view, create_view, update_view, delete_view, login_view, logout_view

app_name = 'todo'

urlpatterns = [
    path('', index_view, name='index'),
    path('<int:task_id>', detail_view, name='detail'),
    path('create', create_view, name='create'),
    path('<int:task_id>/update', update_view, name='update'),
    path('<int:task_id>/delete', delete_view, name='delete'),
    path('login', login_view, name='login'),
    path('logout', logout_view, name='logout'),
]

