from django.urls import path
from .import views
urlpatterns=[
    path('',views.book_list,name='Book_list'),
    path('book/<int:id>/',views.book_details,name='Book_details'),
    path('category/<str:category_name>/', views.books_by_category, name='books_by_category'),
    path('book/<int:id>/view/', views.view_book_pdf, name='view_book_pdf'),

]