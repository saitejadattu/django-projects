from django.shortcuts import render
from .models import Authors,Books
from .serializers import AuthorSerializer, BooksSerializer
from rest_framework.decorators import api_view 
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from rest_framework.response import Response
# Create your views here.
from rest_framework import viewsets
@api_view(["POST"])
@csrf_exempt
def register(request):
    data = request.data
    serializer = AuthorSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return JsonResponse({"message":"registration successful", "data": serializer.data}, status=201)
    return JsonResponse({"err":serializer.errors}, status=400)


@api_view(["POST"])
@csrf_exempt
def add_book(request):
    data = request.data
    # try:
    #     author = Authors.objects.get(id=id)
    # except Authors.DoesNotExist:
    #     return JsonResponse({"err":"Author Not Found"}, status=404)
    serializer = BooksSerializer(data=data)
    if serializer.is_valid():
        book = serializer.save()
        return JsonResponse({"message":"book added successfully", "data": BooksSerializer(book).data}, status=201)
    return JsonResponse({"err": serializer.errors}, status=400)

@api_view(["GET"])
@csrf_exempt
def get_books(request):
    books = Books.objects.all()
    serializer = BooksSerializer(books, many=True)
    return JsonResponse({"message": serializer.data}, status=200)

@api_view(["GET"])
@csrf_exempt
def get_book(request):
    book_name = request.GET.get("book_name")
    book = Books.objects.filter(name=book_name)
    serializer = BooksSerializer(book, many=True)
    return JsonResponse({"message": serializer.data}, status=200)
    

@api_view(["GET"])
@csrf_exempt
def get_all_authors(request):
    authors = Authors.objects.all()
    print(authors)
    serializer = AuthorSerializer(authors, many=True)
    return JsonResponse({"message": serializer.data}, status=200)



@api_view(["PUT"])
def add_author_to_book(request, author_id):
    try:
        author = Authors.objects.get(id=author_id)
    except Authors.DoesNotExist:
        return JsonResponse({"err": "Author Not Found"})
    book_id = request.GET.get("book_id")
    action = request.GET.get("action")
    if not book_id:
        return JsonResponse({"err":"invalid book details"}, status=400)
    try:
        book = Books.objects.get(id=book_id)
    except Books.DoesNotExist:
        return JsonResponse({"err": "Boon Not Found"}, status=400)
    if action == "add":
        book.author_id.add(author)
    elif action == "remove":
        book.author_id.remove(author) 
    # book.refresh_from_db()
    serializer = BooksSerializer(book)
    return JsonResponse({"message": author_id, "data": serializer.data}, status=201)



class BookViewSet(viewsets.ModelViewSet):
    queryset = Books.objects.all()
    serializer_class = BooksSerializer
    