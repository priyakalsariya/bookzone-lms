"""
Comprehensive data population: Users, Books, Categories, and Transactions
Run with: python manage.py populate_complete
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta
from decimal import Decimal
from core.models import Category, Book, Transaction


class Command(BaseCommand):
    help = 'Populates the database with complete realistic data: users, books, categories, and transactions'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting comprehensive data population...'))
        
        # Get or create categories
        categories = {}
        category_names = [
            'Fiction', 'Non-Fiction', 'Science Fiction', 'Mystery & Thriller',
            'Romance', 'Biography', 'History', 'Science', 'Technology', 'Philosophy',
            'Fantasy', 'Horror', 'Adventure', 'Classic Literature', 'Poetry',
            'Self-Help', 'Business', 'Education', 'Art & Design', 'Cooking'
        ]
        
        for cat_name in category_names:
            category, _ = Category.objects.get_or_create(name=cat_name)
            categories[cat_name] = category
        
        # Create fictional users
        users_data = [
            {'username': 'john_doe', 'email': 'john.doe@email.com', 'first_name': 'John', 'last_name': 'Doe'},
            {'username': 'sarah_smith', 'email': 'sarah.smith@email.com', 'first_name': 'Sarah', 'last_name': 'Smith'},
            {'username': 'mike_johnson', 'email': 'mike.j@email.com', 'first_name': 'Mike', 'last_name': 'Johnson'},
            {'username': 'emily_williams', 'email': 'emily.w@email.com', 'first_name': 'Emily', 'last_name': 'Williams'},
            {'username': 'david_brown', 'email': 'david.b@email.com', 'first_name': 'David', 'last_name': 'Brown'},
            {'username': 'lisa_davis', 'email': 'lisa.d@email.com', 'first_name': 'Lisa', 'last_name': 'Davis'},
            {'username': 'james_wilson', 'email': 'james.w@email.com', 'first_name': 'James', 'last_name': 'Wilson'},
            {'username': 'anna_martinez', 'email': 'anna.m@email.com', 'first_name': 'Anna', 'last_name': 'Martinez'},
        ]
        
        created_users = {}
        for user_data in users_data:
            user, created = User.objects.get_or_create(
                username=user_data['username'],
                defaults={
                    'email': user_data['email'],
                    'first_name': user_data['first_name'],
                    'last_name': user_data['last_name']
                }
            )
            if created:
                user.set_password('password123')  # Default password for all test users
                user.save()
                self.stdout.write(self.style.SUCCESS(f'Created user: {user.username}'))
            created_users[user_data['username']] = user
        
        # Additional books to ensure all categories have books
        additional_books = [
            # Poetry
            {'title': 'The Complete Poems of Emily Dickinson', 'author': 'Emily Dickinson', 'isbn': '978-0-316-18414-5', 'category': 'Poetry', 'publisher': 'Little, Brown', 'total_copies': 3, 'available_copies': 3},
            {'title': 'Leaves of Grass', 'author': 'Walt Whitman', 'isbn': '978-0-14-042199-6', 'category': 'Poetry', 'publisher': 'Penguin Classics', 'total_copies': 2, 'available_copies': 2},
            
            # Adventure
            {'title': 'Treasure Island', 'author': 'Robert Louis Stevenson', 'isbn': '978-0-14-132100-4', 'category': 'Adventure', 'publisher': 'Penguin Classics', 'total_copies': 4, 'available_copies': 4},
            {'title': 'The Count of Monte Cristo', 'author': 'Alexandre Dumas', 'isbn': '978-0-14-044926-6', 'category': 'Adventure', 'publisher': 'Penguin Classics', 'total_copies': 3, 'available_copies': 3},
            
            # Art & Design
            {'title': 'The Story of Art', 'author': 'E.H. Gombrich', 'isbn': '978-0-7148-3247-0', 'category': 'Art & Design', 'publisher': 'Phaidon Press', 'total_copies': 2, 'available_copies': 2},
            {'title': 'Design as Art', 'author': 'Bruno Munari', 'isbn': '978-0-14-103581-9', 'category': 'Art & Design', 'publisher': 'Penguin Books', 'total_copies': 3, 'available_copies': 3},
            
            # Cooking
            {'title': 'The Joy of Cooking', 'author': 'Irma S. Rombauer', 'isbn': '978-0-7432-4626-2', 'category': 'Cooking', 'publisher': 'Scribner', 'total_copies': 4, 'available_copies': 4},
            {'title': 'Salt, Fat, Acid, Heat', 'author': 'Samin Nosrat', 'isbn': '978-1-4767-5589-7', 'category': 'Cooking', 'publisher': 'Simon & Schuster', 'total_copies': 3, 'available_copies': 3},
            
            # Education
            {'title': 'Pedagogy of the Oppressed', 'author': 'Paulo Freire', 'isbn': '978-0-8264-1276-8', 'category': 'Education', 'publisher': 'Continuum', 'total_copies': 2, 'available_copies': 2},
            {'title': 'The Elements of Style', 'author': 'William Strunk Jr.', 'isbn': '978-0-205-30902-3', 'category': 'Education', 'publisher': 'Pearson', 'total_copies': 5, 'available_copies': 5},
            
            # More books in existing categories
            {'title': 'Dune', 'author': 'Frank Herbert', 'isbn': '978-0-441-17271-9', 'category': 'Science Fiction', 'publisher': 'Ace Books', 'total_copies': 4, 'available_copies': 4},
            {'title': 'The Martian', 'author': 'Andy Weir', 'isbn': '978-0-8041-3902-1', 'category': 'Science Fiction', 'publisher': 'Crown', 'total_copies': 5, 'available_copies': 5},
            {'title': 'Gone Girl', 'author': 'Gillian Flynn', 'isbn': '978-0-307-58836-4', 'category': 'Mystery & Thriller', 'publisher': 'Crown', 'total_copies': 4, 'available_copies': 4},
            {'title': 'The Girl on the Train', 'author': 'Paula Hawkins', 'isbn': '978-1-59463-366-9', 'category': 'Mystery & Thriller', 'publisher': 'Riverhead Books', 'total_copies': 3, 'available_copies': 3},
            {'title': 'Me Before You', 'author': 'Jojo Moyes', 'isbn': '978-0-670-02668-5', 'category': 'Romance', 'publisher': 'Pamela Dorman Books', 'total_copies': 4, 'available_copies': 4},
            {'title': 'The Fault in Our Stars', 'author': 'John Green', 'isbn': '978-0-525-47881-2', 'category': 'Romance', 'publisher': 'Dutton Books', 'total_copies': 5, 'available_copies': 5},
            {'title': 'Einstein: His Life and Universe', 'author': 'Walter Isaacson', 'isbn': '978-0-7432-6473-0', 'category': 'Biography', 'publisher': 'Simon & Schuster', 'total_copies': 3, 'available_copies': 3},
            {'title': 'The Diary of a Young Girl', 'author': 'Anne Frank', 'isbn': '978-0-553-29698-2', 'category': 'Biography', 'publisher': 'Bantam Books', 'total_copies': 4, 'available_copies': 4},
            {'title': 'Guns, Germs, and Steel', 'author': 'Jared Diamond', 'isbn': '978-0-393-31755-8', 'category': 'History', 'publisher': 'W.W. Norton', 'total_copies': 3, 'available_copies': 3},
            {'title': 'Sapiens', 'author': 'Yuval Noah Harari', 'isbn': '978-0-06-231609-7', 'category': 'History', 'publisher': 'Harper', 'total_copies': 4, 'available_copies': 4},
            {'title': 'A Brief History of Time', 'author': 'Stephen Hawking', 'isbn': '978-0-553-10953-5', 'category': 'Science', 'publisher': 'Bantam Books', 'total_copies': 4, 'available_copies': 4},
            {'title': 'Cosmos', 'author': 'Carl Sagan', 'isbn': '978-0-345-30343-3', 'category': 'Science', 'publisher': 'Random House', 'total_copies': 3, 'available_copies': 3},
            {'title': 'The Pragmatic Programmer', 'author': 'Andrew Hunt', 'isbn': '978-0-201-61622-4', 'category': 'Technology', 'publisher': 'Addison-Wesley', 'total_copies': 5, 'available_copies': 5},
            {'title': 'Design Patterns', 'author': 'Gang of Four', 'isbn': '978-0-201-63361-7', 'category': 'Technology', 'publisher': 'Addison-Wesley', 'total_copies': 4, 'available_copies': 4},
            {'title': 'Meditations', 'author': 'Marcus Aurelius', 'isbn': '978-0-486-29823-6', 'category': 'Philosophy', 'publisher': 'Dover Publications', 'total_copies': 4, 'available_copies': 4},
            {'title': 'The Republic', 'author': 'Plato', 'isbn': '978-0-14-044914-3', 'category': 'Philosophy', 'publisher': 'Penguin Classics', 'total_copies': 3, 'available_copies': 3},
            {'title': 'The Hobbit', 'author': 'J.R.R. Tolkien', 'isbn': '978-0-544-00035-5', 'category': 'Fantasy', 'publisher': 'Houghton Mifflin', 'total_copies': 5, 'available_copies': 5},
            {'title': 'Game of Thrones', 'author': 'George R.R. Martin', 'isbn': '978-0-553-57340-4', 'category': 'Fantasy', 'publisher': 'Bantam Books', 'total_copies': 4, 'available_copies': 4},
            {'title': 'It', 'author': 'Stephen King', 'isbn': '978-0-670-81302-5', 'category': 'Horror', 'publisher': 'Viking', 'total_copies': 3, 'available_copies': 3},
            {'title': 'Dracula', 'author': 'Bram Stoker', 'isbn': '978-0-14-143984-6', 'category': 'Horror', 'publisher': 'Penguin Classics', 'total_copies': 4, 'available_copies': 4},
            {'title': 'The Power of Now', 'author': 'Eckhart Tolle', 'isbn': '978-1-57731-480-6', 'category': 'Self-Help', 'publisher': 'New World Library', 'total_copies': 5, 'available_copies': 5},
            {'title': 'Atomic Habits', 'author': 'James Clear', 'isbn': '978-0-7352-1129-2', 'category': 'Self-Help', 'publisher': 'Avery', 'total_copies': 4, 'available_copies': 4},
            {'title': 'Good to Great', 'author': 'Jim Collins', 'isbn': '978-0-06-662099-2', 'category': 'Business', 'publisher': 'HarperBusiness', 'total_copies': 3, 'available_copies': 3},
            {'title': 'Rich Dad Poor Dad', 'author': 'Robert Kiyosaki', 'isbn': '978-1-61268-018-7', 'category': 'Business', 'publisher': 'Plata Publishing', 'total_copies': 4, 'available_copies': 4},
        ]
        
        # Create additional books
        books_created = 0
        all_books = list(Book.objects.all())
        
        for book_data in additional_books:
            if Book.objects.filter(isbn=book_data['isbn']).exists():
                continue
            
            category = categories.get(book_data['category'])
            if category:
                book = Book.objects.create(
                    title=book_data['title'],
                    author=book_data['author'],
                    isbn=book_data['isbn'],
                    category=category,
                    publisher=book_data['publisher'],
                    total_copies=book_data['total_copies'],
                    available_copies=book_data['available_copies']
                )
                all_books.append(book)
                books_created += 1
        
        self.stdout.write(self.style.SUCCESS(f'Created {books_created} additional books'))
        
        # Get existing books if any
        if not all_books:
            all_books = list(Book.objects.all())
        
        if not all_books:
            self.stdout.write(self.style.ERROR('No books available. Please run populate_data first.'))
            return
        
        # Create realistic transactions
        now = timezone.now()
        transactions_created = 0
        
        # User 1: John Doe - Has 2 active loans, 1 overdue (with fine estimate)
        if 'john_doe' in created_users and len(all_books) >= 3:
            user = created_users['john_doe']
            # Active loan (due in 5 days)
            Transaction.objects.get_or_create(
                user=user,
                book=all_books[0],
                status='ISSUED',
                defaults={
                    'borrow_date': now - timedelta(days=9),
                    'due_date': now + timedelta(days=5),
                    'fine_amount': Decimal('0.00')
                }
            )
            transactions_created += 1
            
            # Overdue loan (5 days overdue = ₹25 fine)
            Transaction.objects.get_or_create(
                user=user,
                book=all_books[1],
                status='ISSUED',
                defaults={
                    'borrow_date': now - timedelta(days=20),
                    'due_date': now - timedelta(days=5),
                    'fine_amount': Decimal('0.00')
                }
            )
            transactions_created += 1
            
            # Returned on time (no fine)
            Transaction.objects.get_or_create(
                user=user,
                book=all_books[2],
                status='RETURNED',
                defaults={
                    'borrow_date': now - timedelta(days=30),
                    'due_date': now - timedelta(days=16),
                    'return_date': now - timedelta(days=15),
                    'fine_amount': Decimal('0.00'),
                    'days_overdue': 0
                }
            )
            transactions_created += 1
        
        # User 2: Sarah Smith - Has 1 active loan, 1 returned with fine
        if 'sarah_smith' in created_users and len(all_books) >= 5:
            user = created_users['sarah_smith']
            # Active loan
            Transaction.objects.get_or_create(
                user=user,
                book=all_books[3],
                status='ISSUED',
                defaults={
                    'borrow_date': now - timedelta(days=7),
                    'due_date': now + timedelta(days=7),
                    'fine_amount': Decimal('0.00')
                }
            )
            transactions_created += 1
            
            # Returned late (3 days overdue = ₹15 fine)
            Transaction.objects.get_or_create(
                user=user,
                book=all_books[4],
                status='RETURNED',
                defaults={
                    'borrow_date': now - timedelta(days=25),
                    'due_date': now - timedelta(days=11),
                    'return_date': now - timedelta(days=8),
                    'fine_amount': Decimal('15.00'),
                    'days_overdue': 3
                }
            )
            transactions_created += 1
        
        # User 3: Mike Johnson - Has 2 overdue books (with fines)
        if 'mike_johnson' in created_users and len(all_books) >= 7:
            user = created_users['mike_johnson']
            # Overdue (7 days = ₹35)
            Transaction.objects.get_or_create(
                user=user,
                book=all_books[5],
                status='ISSUED',
                defaults={
                    'borrow_date': now - timedelta(days=22),
                    'due_date': now - timedelta(days=7),
                    'fine_amount': Decimal('0.00')
                }
            )
            transactions_created += 1
            
            # Overdue (10 days = ₹50)
            Transaction.objects.get_or_create(
                user=user,
                book=all_books[6],
                status='ISSUED',
                defaults={
                    'borrow_date': now - timedelta(days=25),
                    'due_date': now - timedelta(days=10),
                    'fine_amount': Decimal('0.00')
                }
            )
            transactions_created += 1
        
        # User 4: Emily Williams - Has returned books, some with fines)
        if 'emily_williams' in created_users and len(all_books) >= 9:
            user = created_users['emily_williams']
            # Returned late (2 days = ₹10)
            Transaction.objects.get_or_create(
                user=user,
                book=all_books[7],
                status='RETURNED',
                defaults={
                    'borrow_date': now - timedelta(days=20),
                    'due_date': now - timedelta(days=6),
                    'return_date': now - timedelta(days=4),
                    'fine_amount': Decimal('10.00'),
                    'days_overdue': 2
                }
            )
            transactions_created += 1
            
            # Returned on time
            Transaction.objects.get_or_create(
                user=user,
                book=all_books[8],
                status='RETURNED',
                defaults={
                    'borrow_date': now - timedelta(days=18),
                    'due_date': now - timedelta(days=4),
                    'return_date': now - timedelta(days=4),
                    'fine_amount': Decimal('0.00'),
                    'days_overdue': 0
                }
            )
            transactions_created += 1
        
        # User 5: David Brown - Active loans
        if 'david_brown' in created_users and len(all_books) >= 11:
            user = created_users['david_brown']
            Transaction.objects.get_or_create(
                user=user,
                book=all_books[9],
                status='ISSUED',
                defaults={
                    'borrow_date': now - timedelta(days=10),
                    'due_date': now + timedelta(days=4),
                    'fine_amount': Decimal('0.00')
                }
            )
            transactions_created += 1
        
        # User 6: Lisa Davis - Returned with large fine
        if 'lisa_davis' in created_users and len(all_books) >= 12:
            user = created_users['lisa_davis']
            # Returned very late (15 days = ₹75)
            Transaction.objects.get_or_create(
                user=user,
                book=all_books[10],
                status='RETURNED',
                defaults={
                    'borrow_date': now - timedelta(days=35),
                    'due_date': now - timedelta(days=21),
                    'return_date': now - timedelta(days=6),
                    'fine_amount': Decimal('75.00'),
                    'days_overdue': 15
                }
            )
            transactions_created += 1
        
        # Update available copies for books that are currently issued
        issued_transactions = Transaction.objects.filter(status='ISSUED')
        for trans in issued_transactions:
            if trans.book.available_copies > 0:
                trans.book.available_copies -= 1
                trans.book.save()
        
        self.stdout.write(self.style.SUCCESS(
            f'\nComplete data population finished!\n'
            f'Categories: {Category.objects.count()}\n'
            f'Books: {Book.objects.count()}\n'
            f'Users: {len(created_users)}\n'
            f'Transactions: {Transaction.objects.count()}\n'
            f'   - Active Loans: {Transaction.objects.filter(status="ISSUED").count()}\n'
            f'   - Returned: {Transaction.objects.filter(status="RETURNED").count()}\n'
            f'   - With Fines: {Transaction.objects.filter(fine_amount__gt=0).count()}\n\n'
            f'Test User Passwords: password123\n'
            f'Login as admin to see all the data!'
        ))
