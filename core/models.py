from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = "Categories"

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    isbn = models.CharField(max_length=20, unique=True, help_text="e.g. 978-3-16-148410-0")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='books')
    publisher = models.CharField(max_length=200, default="Unknown")
    total_copies = models.PositiveIntegerField(default=1)
    available_copies = models.PositiveIntegerField(default=1)
    image_url = models.URLField(max_length=500, blank=True, null=True)

    # 🆕 NEW FIELDS
    created_at = models.DateTimeField(auto_now_add=True)
    rating = models.IntegerField(default=0)

    likes = models.ManyToManyField(
        User,
        related_name="liked_books",
        blank=True
    )

    wishlist = models.ManyToManyField(
        User,
        related_name="wishlist_books",
        blank=True
    )

    def total_likes(self):
        return self.likes.count()

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.pk and self.available_copies == 1 and self.total_copies > 1:
            self.available_copies = self.total_copies
        super().save(*args, **kwargs)

class Transaction(models.Model):
    STATUS_CHOICES = [
        ('ISSUED', 'Issued'),
        ('RETURNED', 'Returned'),
        ('OVERDUE', 'Overdue'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='transactions')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='transactions')
    borrow_date = models.DateTimeField(auto_now_add=True)
    due_date = models.DateTimeField()
    return_date = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ISSUED')
    fine_amount = models.DecimalField(max_digits=6, decimal_places=2, default=0.00)
    days_overdue = models.PositiveIntegerField(default=0, null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.book.title}"

    def save(self, *args, **kwargs):
        if not self.due_date:
            # Default to 14 days borrowing period
            self.due_date = timezone.now() + timezone.timedelta(days=14)
        super().save(*args, **kwargs)


class IssueBook(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    issue_date = models.DateTimeField(auto_now_add=True)
    return_date = models.DateTimeField(null=True, blank=True)
    returned = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} - {self.book.title}"


class Fine(models.Model):
    issue = models.OneToOneField(IssueBook, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=6, decimal_places=2)
    paid = models.BooleanField(default=False)

    def __str__(self):
        return f"Fine for {self.issue.user.username}"
    
class Like(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('user', 'book')