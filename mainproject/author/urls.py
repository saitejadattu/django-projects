from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views


router = DefaultRouter()
router.register(r"books", views.BookViewSet)


urlpatterns =[
    path("register/", views.register, name="register"),
    path("add_book/", views.add_book, name='add_book'),
    path("get_books/", views.get_books, name="get_books"),
    path("book/", views.get_book, name="get_book"),
    path("all/", views.get_all_authors, name="get_all_authors"),
    path("add_author_to_book/<int:author_id>/", views.add_author_to_book, name="add_author_to_book"),
    path("", include(router.urls)),
    
]