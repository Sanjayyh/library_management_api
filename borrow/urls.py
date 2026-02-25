from django.urls import path
from .views import BorrowBookView, ReturnBookView, MyBorrowsView

urlpatterns = [
    path('borrow/<int:book_id>/', BorrowBookView.as_view()),
    path('return/<int:book_id>/', ReturnBookView.as_view()),
    path('my-borrows/', MyBorrowsView.as_view()),
]