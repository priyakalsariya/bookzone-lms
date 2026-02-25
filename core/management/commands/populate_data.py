"""
Management command to populate the database with categories and famous books.
Run with: python manage.py populate_data
"""
from django.core.management.base import BaseCommand
from core.models import Category, Book


class Command(BaseCommand):
    help = 'Populates the database with book categories and famous books'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting data population...'))
        
        # Define categories
        categories_data = [
            'Fiction',
            'Non-Fiction',
            'Science Fiction',
            'Mystery & Thriller',
            'Romance',
            'Biography',
            'History',
            'Science',
            'Technology',
            'Philosophy',
            'Fantasy',
            'Horror',
            'Adventure',
            'Classic Literature',
            'Poetry',
            'Self-Help',
            'Business',
            'Education',
            'Art & Design',
            'Cooking',
        ]
        
        # Create categories
        categories = {}
        for cat_name in categories_data:
            category, created = Category.objects.get_or_create(name=cat_name)
            categories[cat_name] = category
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created category: {cat_name}'))
            else:
                self.stdout.write(self.style.WARNING(f'Category already exists: {cat_name}'))
        
        # Define famous books
        books_data = [
            {
                'title': 'To Kill a Mockingbird',
                'author': 'Harper Lee',
                'isbn': '978-0-06-112008-4',
                'category': 'Classic Literature',
                'publisher': 'J.B. Lippincott & Co.',
                'total_copies': 5,
                'available_copies': 5,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/81aY1lxk+9L.jpg'
            },
            {
                'title': '1984',
                'author': 'George Orwell',
                'isbn': '978-0-452-28423-4',
                'category': 'Science Fiction',
                'publisher': 'Secker & Warburg',
                'total_copies': 4,
                'available_copies': 4,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/81WStQ4+7OL.jpg'
            },
            {
                'title': 'Pride and Prejudice',
                'author': 'Jane Austen',
                'isbn': '978-0-14-143951-8',
                'category': 'Classic Literature',
                'publisher': 'T. Egerton',
                'total_copies': 3,
                'available_copies': 3,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/71Q1tPupKjL.jpg'
            },
            {
                'title': 'The Great Gatsby',
                'author': 'F. Scott Fitzgerald',
                'isbn': '978-0-7432-7356-5',
                'category': 'Classic Literature',
                'publisher': 'Charles Scribner\'s Sons',
                'total_copies': 4,
                'available_copies': 4,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/81QuEGw8VPL.jpg'
            },
            {
                'title': 'The Catcher in the Rye',
                'author': 'J.D. Salinger',
                'isbn': '978-0-316-76948-0',
                'category': 'Fiction',
                'publisher': 'Little, Brown and Company',
                'total_copies': 3,
                'available_copies': 3,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/81OthjkJBuL.jpg'
            },
            {
                'title': 'The Lord of the Rings',
                'author': 'J.R.R. Tolkien',
                'isbn': '978-0-544-00035-4',
                'category': 'Fantasy',
                'publisher': 'Allen & Unwin',
                'total_copies': 5,
                'available_copies': 5,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/51EstVXM1UL.jpg'
            },
            {
                'title': 'Harry Potter and the Philosopher\'s Stone',
                'author': 'J.K. Rowling',
                'isbn': '978-0-7475-3269-6',
                'category': 'Fantasy',
                'publisher': 'Bloomsbury',
                'total_copies': 6,
                'available_copies': 6,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/81YOuOGFCJL.jpg'
            },
            {
                'title': 'The Da Vinci Code',
                'author': 'Dan Brown',
                'isbn': '978-0-385-50420-5',
                'category': 'Mystery & Thriller',
                'publisher': 'Doubleday',
                'total_copies': 4,
                'available_copies': 4,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/71Q1tPupKjL.jpg'
            },
            {
                'title': 'The Alchemist',
                'author': 'Paulo Coelho',
                'isbn': '978-0-06-112241-5',
                'category': 'Fiction',
                'publisher': 'HarperOne',
                'total_copies': 5,
                'available_copies': 5,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/71aFt4+OTOL.jpg'
            },
            {
                'title': 'Sapiens: A Brief History of Humankind',
                'author': 'Yuval Noah Harari',
                'isbn': '978-0-06-231609-7',
                'category': 'History',
                'publisher': 'Harper',
                'total_copies': 4,
                'available_copies': 4,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/81WStQ4+7OL.jpg'
            },
            {
                'title': 'The Hunger Games',
                'author': 'Suzanne Collins',
                'isbn': '978-0-439-02352-8',
                'category': 'Science Fiction',
                'publisher': 'Scholastic',
                'total_copies': 5,
                'available_copies': 5,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/71Q1tPupKjL.jpg'
            },
            {
                'title': 'The Girl with the Dragon Tattoo',
                'author': 'Stieg Larsson',
                'isbn': '978-0-307-26975-1',
                'category': 'Mystery & Thriller',
                'publisher': 'Knopf',
                'total_copies': 3,
                'available_copies': 3,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/81aY1lxk+9L.jpg'
            },
            {
                'title': 'The Kite Runner',
                'author': 'Khaled Hosseini',
                'isbn': '978-1-59448-000-3',
                'category': 'Fiction',
                'publisher': 'Riverhead Books',
                'total_copies': 4,
                'available_copies': 4,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/71Q1tPupKjL.jpg'
            },
            {
                'title': 'Steve Jobs',
                'author': 'Walter Isaacson',
                'isbn': '978-1-4516-4853-9',
                'category': 'Biography',
                'publisher': 'Simon & Schuster',
                'total_copies': 3,
                'available_copies': 3,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/81aY1lxk+9L.jpg'
            },
            {
                'title': 'The Immortal Life of Henrietta Lacks',
                'author': 'Rebecca Skloot',
                'isbn': '978-1-4000-5217-2',
                'category': 'Science',
                'publisher': 'Crown',
                'total_copies': 3,
                'available_copies': 3,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/71Q1tPupKjL.jpg'
            },
            {
                'title': 'Clean Code',
                'author': 'Robert C. Martin',
                'isbn': '978-0-13-235088-4',
                'category': 'Technology',
                'publisher': 'Prentice Hall',
                'total_copies': 4,
                'available_copies': 4,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/81aY1lxk+9L.jpg'
            },
            {
                'title': 'The Art of War',
                'author': 'Sun Tzu',
                'isbn': '978-0-486-42557-4',
                'category': 'Philosophy',
                'publisher': 'Dover Publications',
                'total_copies': 5,
                'available_copies': 5,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/71Q1tPupKjL.jpg'
            },
            {
                'title': 'Thinking, Fast and Slow',
                'author': 'Daniel Kahneman',
                'isbn': '978-0-374-27563-1',
                'category': 'Non-Fiction',
                'publisher': 'Farrar, Straus and Giroux',
                'total_copies': 4,
                'available_copies': 4,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/81aY1lxk+9L.jpg'
            },
            {
                'title': 'The 7 Habits of Highly Effective People',
                'author': 'Stephen R. Covey',
                'isbn': '978-0-7432-6951-3',
                'category': 'Self-Help',
                'publisher': 'Free Press',
                'total_copies': 5,
                'available_copies': 5,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/71Q1tPupKjL.jpg'
            },
            {
                'title': 'The Lean Startup',
                'author': 'Eric Ries',
                'isbn': '978-0-307-88789-4',
                'category': 'Business',
                'publisher': 'Crown Business',
                'total_copies': 3,
                'available_copies': 3,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/81aY1lxk+9L.jpg'
            },
            {
                'title': 'The Shining',
                'author': 'Stephen King',
                'isbn': '978-0-385-12167-5',
                'category': 'Horror',
                'publisher': 'Doubleday',
                'total_copies': 4,
                'available_copies': 4,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/71Q1tPupKjL.jpg'
            },
            {
                'title': 'The Notebook',
                'author': 'Nicholas Sparks',
                'isbn': '978-0-446-60523-3',
                'category': 'Romance',
                'publisher': 'Warner Books',
                'total_copies': 5,
                'available_copies': 5,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/81aY1lxk+9L.jpg'
            },
            {
                'title': 'The Adventures of Sherlock Holmes',
                'author': 'Arthur Conan Doyle',
                'isbn': '978-0-14-043907-2',
                'category': 'Mystery & Thriller',
                'publisher': 'Penguin Classics',
                'total_copies': 4,
                'available_copies': 4,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/71Q1tPupKjL.jpg'
            },
            {
                'title': 'The Odyssey',
                'author': 'Homer',
                'isbn': '978-0-14-026886-7',
                'category': 'Classic Literature',
                'publisher': 'Penguin Classics',
                'total_copies': 3,
                'available_copies': 3,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/81aY1lxk+9L.jpg'
            },
            {
                'title': 'A Brief History of Time',
                'author': 'Stephen Hawking',
                'isbn': '978-0-553-10953-5',
                'category': 'Science',
                'publisher': 'Bantam Books',
                'total_copies': 4,
                'available_copies': 4,
                'image_url': 'https://images-na.ssl-images-amazon.com/images/I/71Q1tPupKjL.jpg'
            },
        ]
        
        # Create books
        books_created = 0
        books_skipped = 0
        
        for book_data in books_data:
            category = categories.get(book_data['category'])
            if not category:
                self.stdout.write(self.style.ERROR(f'Category not found: {book_data["category"]}'))
                continue
            
            # Check if book with same ISBN already exists
            if Book.objects.filter(isbn=book_data['isbn']).exists():
                self.stdout.write(self.style.WARNING(f'Book already exists: {book_data["title"]}'))
                books_skipped += 1
                continue
            
            book = Book.objects.create(
                title=book_data['title'],
                author=book_data['author'],
                isbn=book_data['isbn'],
                category=category,
                publisher=book_data['publisher'],
                total_copies=book_data['total_copies'],
                available_copies=book_data['available_copies'],
                image_url=book_data.get('image_url', '')
            )
            books_created += 1
            self.stdout.write(self.style.SUCCESS(f'Created book: {book.title}'))
        
        self.stdout.write(self.style.SUCCESS(
            f'\nData population complete!\n'
            f'Categories: {len(categories_data)}\n'
            f'Books created: {books_created}\n'
            f'Books skipped (already exist): {books_skipped}'
        ))
