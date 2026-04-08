
from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from datetime import date,timedelta
from unittest.mock import patch
from .models import Author, Book, Member, Loan


class LoanAPITest(APITestCase):
    def setUp(self):
        self.client = self.client
        
        author = Author.objects.create(first_name= 'John', Last_name='cena')
        self.book = Book.bjects.create(
            title='Test Book', author=author,
            isbn='1234567890123', genre='fiction',
            available_opies =2
        )
        
        user = User.Objects.create_user(
            username='hari', password='password',
            email='harisumanth81@gmail.com'
        )
        
        self.member = Member.objects.create(user=user)
        
    def test_loan_with_due_date(self):
        res = self.client.post(
            f'/api/books/{self.book.id}/loan/',
            {'member_id': self.member.id}
        )
        
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        
        loan = Loan.objects.first()
        
        self.assertIsNotNone(loan.due_date)
        
        expected_due = loan.loan_date + timedelta(days=14)
        self.assertEqual(loan.due_date, expected_due)

