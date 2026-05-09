from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Book
from .serilizers import BookSerializer

# Create your views here.

class BookList(APIView):

    def get(self, request):
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    
class BookDetailView(APIView):
    

    def get_object(self, pk):
        try:
            return Book.objects.get(pk=pk)
        except Book.DoesNotExist:
            return Response(status=404)
        
    def get(self, request, pk):
        book = self.get_object(pk)

        if not book:
            return Response(status=404)
        
        serializer = BookSerializer(book)
        return Response(serializer.data)
    
    def delete(self, request, pk):
        book = self.get_object(pk)
        if not book:
            return Response(status=404)
        book.delete()
        return Response(status=204)
    

    

