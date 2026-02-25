"""Verify database data"""
from django.core.management.base import BaseCommand
from core.models import Category, Book, Transaction, User


class Command(BaseCommand):
    help = 'Verify database data'

    def handle(self, *args, **options):
        print('\n=== DATABASE SUMMARY ===')
        print(f'Categories: {Category.objects.count()}')
        print(f'Books: {Book.objects.count()}')
        print(f'Regular Users: {User.objects.filter(is_staff=False, is_superuser=False).count()}')
        print(f'Total Transactions: {Transaction.objects.count()}')
        print(f'Active Loans: {Transaction.objects.filter(status="ISSUED").count()}')
        print(f'Returned: {Transaction.objects.filter(status="RETURNED").count()}')
        print(f'With Fines: {Transaction.objects.filter(fine_amount__gt=0).count()}')
        
        print('\n=== CATEGORIES WITH BOOKS ===')
        for cat in Category.objects.all().order_by('name'):
            count = cat.books.count()
            if count > 0:
                print(f'{cat.name}: {count} books')
        
        print('\n=== USERS WITH TRANSACTIONS ===')
        for user in User.objects.filter(is_staff=False, is_superuser=False):
            trans_count = user.transactions.count()
            if trans_count > 0:
                active = user.transactions.filter(status='ISSUED').count()
                fines = user.transactions.filter(fine_amount__gt=0).count()
                print(f'{user.username}: {trans_count} transactions ({active} active, {fines} with fines)')
