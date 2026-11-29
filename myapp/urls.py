from django.urls import path
from .views import main, persons_list, delete_person
urlpatterns = [
    path('', main, name='main'),
    path('list/', persons_list, name='persons_list'),
    path('delete/<int:pk>/', delete_person, name='delete_person'),
]