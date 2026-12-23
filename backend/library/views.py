from django.views.decorators.csrf import csrf_exempt

import json
from .models import Book, Member, Loan
from django.http import JsonResponse

# Create your views here.
def book_list(request):
  books = list(Book.objects.values())
  return JsonResponse({"books": books})

@csrf_exempt
def borrow_book(request):
  if request.method != "POST":
    return JsonResponse({"error": "Use POST"}, status=405)
  data = json.loads(request.body)
  try:
    member = Member.objects.get(id=data["member_id"])
    book = Book.objects.get(id=data["book_id"])
  except (Member.DoesNotExist, Book.DoesNotExist):
    return JsonResponse({"error": "Member or Book not found"}, status=404)
  if book.available == False:
    return JsonResponse({"error": "This book is already on loan"}, status=400)
  Loan.objects.create(member=member, book=book)
  book.available = False
  book.save()
  return JsonResponse({"message": "Borrowed", "available": book.available}, status=201)