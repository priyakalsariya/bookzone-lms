"""
Utility command to remove demo user/transaction data while keeping books and categories.

Run with:
    python manage.py reset_user_data
"""

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User

from core.models import Book, Transaction


class Command(BaseCommand):
    help = "Deletes non-admin users and all transactions, and resets book availability."

    def handle(self, *args, **options):
        # Delete all transactions
        trans_count = Transaction.objects.count()
        Transaction.objects.all().delete()

        # Delete all non-staff, non-superuser accounts (demo members)
        demo_users = User.objects.filter(is_staff=False, is_superuser=False)
        user_count = demo_users.count()
        demo_users.delete()

        # Reset book availability to full stock
        books = Book.objects.all()
        for book in books:
            book.available_copies = book.total_copies
            book.save(update_fields=["available_copies"])

        self.stdout.write(
            self.style.SUCCESS(
                f"Removed {user_count} member users and {trans_count} transactions. "
                f"Reset availability for {books.count()} books."
            )
        )

