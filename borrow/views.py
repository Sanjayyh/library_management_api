from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.utils.timezone import now
from books.models import Book
from .models import Borrow
from .serializers import BorrowSerializer

class BorrowBookView(APIView):
    def post(self, request, book_id):
        book = Book.objects.get(id=book_id)

        if book.available_copies < 1:
            return Response({"error": "Book not available"}, status=400)

        if Borrow.objects.filter(user=request.user, book=book, returned_at__isnull=True).exists():
            return Response({"error": "Already borrowed"}, status=400)

        Borrow.objects.create(user=request.user, book=book)
        book.available_copies -= 1
        book.save()

        return Response({"message": "Book borrowed successfully"})


class ReturnBookView(APIView):
    def post(self, request, book_id):
        borrow = Borrow.objects.filter(
            user=request.user,
            book_id=book_id,
            returned_at__isnull=True
        ).first()

        if not borrow:
            return Response({"error": "No active borrow"}, status=400)

        borrow.returned_at = now()
        borrow.save()

        borrow.book.available_copies += 1
        borrow.book.save()

        return Response({"message": "Book returned"})


class MyBorrowsView(APIView):
    def get(self, request):
        borrows = Borrow.objects.filter(user=request.user)
        serializer = BorrowSerializer(borrows, many=True)
        return Response(serializer.data)