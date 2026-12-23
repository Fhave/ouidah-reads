from django.shortcuts import render
from .models import Book, Member, Loan
from django.http import JsonResponse

# Create your views here.
def book_list(request):
  books = list(Book.objects.values())
  return JsonResponse({"books": books})
