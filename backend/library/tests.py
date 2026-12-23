import json

from django.test import TestCase

from .models import Book, Member


class BorrowBookTests(TestCase):
  def test_borrowing_a_book_that_is_already_on_loan(self):
    member = Member.objects.create(name="Test Member", email="test@example.com")
    book = Book.objects.create(
      title="Test Book",
      author="Test Author",
      available=False,
    )

    response = self.client.post(
      "/api/books/borrow",
      data=json.dumps({"member_id": member.id, "book_id": book.id}),
      content_type="application/json",
    )

    self.assertEqual(response.status_code, 400)
    self.assertEqual(
      response.json(),
      {"error": "This book is already on loan"},
    )
