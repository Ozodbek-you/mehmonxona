
from django.urls import path
from .views import  *

urlpatterns = [
    path('', index, name='home'),
    path('add_users/', add_users, name='add_users'),
    path('add_employee/', add_employee, name='add_employee'),
    path('detail_rooms/<int:room_id>/', detail_rooms, name='detail_rooms'),
    path('add_rooms/', add_rooms, name='add_rooms'),
    path('view_users/', view_users, name='view_users'),
    path('employees/', view_employee, name='view_employee'),
]