from datetime import date, datetime, timedelta

from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.db.models import Q, Sum
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import (
    BookForm,
    CategoryForm,
    UserIssueBookForm,
    UserProfileForm,
    UserRegisterForm,
)
from .models import Book, Category, Transaction,Like


# ----------------- HELPERS -----------------
def is_admin(user):
    return user.is_staff or user.is_superuser


def _calculate_overdue_and_fine(due_date, reference_time=None, rate=5):
    """
    Shared helper to compute overdue days and fine.
    Returns (overdue_days, fine_amount).
    """
    if reference_time is None:
        reference_time = timezone.now()

    if not due_date or reference_time <= due_date:
        return 0, 0

    delta = reference_time - due_date
    overdue_days = delta.days + 1  # count partial days as full day
    fine = overdue_days * rate
    return overdue_days, fine


# ----------------- GENERAL -----------------
def home(request):
    """
    Redirect logged-in users to their dashboards, otherwise show landing page.
    """
    if request.user.is_authenticated:
        if is_admin(request.user):
            return redirect("admin_dashboard")
        return redirect("user_dashboard")

    return render(request, "core/home.html")



def search_books(request):
    """
    Public / user search page with optional query and category filters
    and heart like feature.
    """
    books = Book.objects.all()
    categories = Category.objects.all()

    # Search query
    query = request.GET.get("q")
    if query:
        books = books.filter(
            Q(title__icontains=query) |
            Q(author__icontains=query) |
            Q(publisher__icontains=query)
        )

    # Category filter
    cat_id = request.GET.get("category")
    if cat_id:
        books = books.filter(category__id=cat_id)

    # Get liked books of current user
    liked_books = []
    if request.user.is_authenticated:
        liked_books = Like.objects.filter(user=request.user)\
                                   .values_list('book_id', flat=True)

    return render(
        request,
        "core/search.html",
        {
            "books": books,
            "categories": categories,
            "liked_books": liked_books,
        },
    )

def about(request):
    return render(request, "core/about.html")


def contact(request):
    return render(request, "core/contact.html")


def register(request):
    """
    User registration using Django's UserCreationForm wrapper.
    """
    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(
                request,
                f"Account created for {user.username}! You can now log in.",
            )
            return redirect("login")
    else:
        form = UserRegisterForm()

    return render(request, "core/register.html", {"form": form})


# ----------------- ADMIN -----------------
@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    """
    Admin overview with key stats and inventory.
    """
    total_books = Book.objects.count()
    users_count = User.objects.count()
    active_issues = Transaction.objects.filter(status="ISSUED").count()
    overdue_issues = Transaction.objects.filter(
        status="ISSUED", due_date__lt=timezone.now()
    ).count()
    books = Book.objects.all()

    context = {
        "total_books": total_books,
        "users_count": users_count,
        "active_issues": active_issues,
        "overdue_issues": overdue_issues,
        "books": books,
    }
    return render(request, "core/admin_dashboard.html", context)


@login_required
@user_passes_test(is_admin)
def add_book(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Book added successfully!")
            return redirect("admin_dashboard")
    else:
        form = BookForm()
    return render(
        request,
        "core/book_form.html",
        {"form": form, "title": "Add Book"},
    )


@login_required
@user_passes_test(is_admin)
def edit_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, "Book updated successfully!")
            return redirect("admin_dashboard")
    else:
        form = BookForm(instance=book)

    return render(
        request,
        "core/book_form.html",
        {"form": form, "title": "Edit Book"},
    )


@login_required
@user_passes_test(is_admin)
def delete_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    book.delete()
    messages.success(request, "Book deleted successfully!")
    return redirect("admin_dashboard")


@login_required
@user_passes_test(is_admin)
def manage_users(request):
    users = User.objects.all().order_by("-date_joined")
    transactions = Transaction.objects.all().order_by("-borrow_date")
    return render(
        request,
        "core/manage_users.html",
        {"users": users, "transactions": transactions},
    )


@login_required
@user_passes_test(is_admin)
def toggle_user_status(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if user.is_superuser:
        messages.error(request, "Cannot deactivate superuser.")
        return redirect("manage_users")

    user.is_active = not user.is_active
    user.save()
    status = "activated" if user.is_active else "deactivated"
    messages.success(request, f"User {user.username} has been {status}.")
    return redirect("manage_users")


@login_required
@user_passes_test(is_admin)
def toggle_staff_status(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if user.is_superuser:
        messages.error(request, "Cannot change superuser status.")
        return redirect("manage_users")

    if user == request.user:
        messages.error(request, "Cannot change your own admin status.")
        return redirect("manage_users")

    user.is_staff = not user.is_staff
    user.save()
    status = "promoted to Admin" if user.is_staff else "demoted to Regular User"
    messages.success(request, f"User {user.username} has been {status}.")
    return redirect("manage_users")


@login_required
@user_passes_test(is_admin)
def delete_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if user.is_superuser:
        messages.error(request, "Cannot delete superuser.")
        return redirect("manage_users")

    user.delete()
    messages.success(request, "User deleted successfully.")
    return redirect("manage_users")


@login_required
@user_passes_test(is_admin)
def manage_categories(request):
    categories = Category.objects.all()
    return render(
        request,
        "core/manage_categories.html",
        {"categories": categories},
    )


@login_required
@user_passes_test(is_admin)
def add_category(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Category added successfully!")
            return redirect("manage_categories")
    else:
        form = CategoryForm()
    return render(
        request,
        "core/category_form.html",
        {"form": form, "title": "Add Category"},
    )


@login_required
@user_passes_test(is_admin)
def edit_category(request, cat_id):
    category = get_object_or_404(Category, id=cat_id)
    if request.method == "POST":
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, "Category updated successfully!")
            return redirect("manage_categories")
    else:
        form = CategoryForm(instance=category)
    return render(
        request,
        "core/category_form.html",
        {"form": form, "title": "Edit Category"},
    )


@login_required
@user_passes_test(is_admin)
def delete_category(request, cat_id):
    category = get_object_or_404(Category, id=cat_id)
    category.delete()
    messages.success(request, "Category deleted successfully!")
    return redirect("manage_categories")


@login_required
@user_passes_test(is_admin)
def admin_issue_book(request):
    """
    Admin issues a book to any user using the Transaction model.
    """
    if request.method == "POST":
        form = UserIssueBookForm(request.POST)
        if form.is_valid():
            book = form.cleaned_data["book"]
            due_date = form.cleaned_data.get("due_date")
            user_id = request.POST.get("user")
            user = get_object_or_404(User, id=user_id) if user_id else None

            if not user:
                messages.error(request, "Please select a user to issue the book to.")
                return redirect("admin_issue_book")

            if Transaction.objects.filter(
                user=user, book=book, status="ISSUED"
            ).exists():
                messages.warning(
                    request,
                    f"{user.username} already has '{book.title}' issued.",
                )
                return redirect("admin_issue_book")

            if book.available_copies < 1:
                messages.error(request, f"Book '{book.title}' is not available.")
                return redirect("admin_issue_book")

            if not due_date:
                due_date = date.today() + timedelta(days=14)

            Transaction.objects.create(
                user=user,
                book=book,
                due_date=timezone.make_aware(
                    datetime.combine(due_date, datetime.min.time())
                ),
                status="ISSUED",
            )

            book.available_copies -= 1
            book.save()

            messages.success(
                request,
                f"Book '{book.title}' issued to {user.username} successfully.",
            )
            return redirect("admin_dashboard")
    else:
        form = UserIssueBookForm()

    users = User.objects.all().order_by("username")
    return render(
        request,
        "core/admin_issue_book.html",
        {"form": form, "users": users},
    )


@login_required
@user_passes_test(is_admin)
def view_issued_books(request):
    """
    List all transactions for admin, newest first.
    """
    transactions = Transaction.objects.all().order_by("-borrow_date")
    return render(
        request,
        "core/admin_issued_books.html",
        {"transactions": transactions},
    )


@login_required
@user_passes_test(is_admin)
def admin_return_book(request, trans_id):
    """
    Admin confirms a return and records the fine.
    """
    transaction = get_object_or_404(Transaction, id=trans_id)

    overdue_days, fine = _calculate_overdue_and_fine(transaction.due_date)

    if request.method == "POST":
        transaction.status = "RETURNED"
        transaction.return_date = timezone.now()
        transaction.fine_amount = fine
        transaction.days_overdue = overdue_days
        transaction.save()

        book = transaction.book
        book.available_copies += 1
        book.save()

        messages.success(
            request,
            f"Book '{book.title}' returned. Fine recorded: ₹{fine}",
        )
        return redirect("view_issued_books")

    context = {
        "transaction": transaction,
        "overdue_days": overdue_days,
        "fine": fine,
    }
    return render(request, "core/return_confirm.html", context)


@login_required
@user_passes_test(is_admin)
def view_fines(request):
    """
    Show only transactions with a recorded fine.
    """
    fines = Transaction.objects.filter(fine_amount__gt=0).order_by("-return_date")
    return render(request, "core/fines_list.html", {"fines": fines})


# ----------------- USER -----------------
@login_required
def user_dashboard(request):
    """
    User dashboard with stats and recent issues.
    """
    total_books = Book.objects.count()
    user_transactions = Transaction.objects.filter(user=request.user)
    issued_qs = user_transactions.filter(status="ISSUED")
    now = timezone.now()

    issued_books = issued_qs.count()
    overdue_books = issued_qs.filter(due_date__lt=now).count()

    # Total fine = recorded fines + estimated fines for currently overdue active issues
    recorded_fines = (
        user_transactions.filter(status="RETURNED")
        .aggregate(total=Sum("fine_amount"))
        .get("total")
        or 0
    )

    estimated_fine = 0
    recent_books = []
    for tx in issued_qs.order_by("-borrow_date")[:5]:
        overdue_days, fine = _calculate_overdue_and_fine(tx.due_date, now)
        estimated_fine += fine
        tx.is_overdue = overdue_days > 0
        tx.issue_date = tx.borrow_date
        recent_books.append(tx)

    total_fine = recorded_fines + estimated_fine

    context = {
        "total_books": total_books,
        "issued_books": issued_books,
        "overdue_books": overdue_books,
        "total_fine": total_fine,
        "recent_books": recent_books,
    }
    return render(request, "core/user_dashboard.html", context)


@login_required
def borrow_book(request, book_id):
    """
    Flow where user clicks 'Issue' from search results and confirms due date.
    """
    book = get_object_or_404(Book, id=book_id)

    if Transaction.objects.filter(
        user=request.user, book=book, status="ISSUED"
    ).exists():
        messages.warning(request, "You have already issued this book.")
        return redirect("user_dashboard")

    if book.available_copies <= 0:
        messages.error(request, "This book is currently unavailable.")
        return redirect("search")

    if request.method == "POST":
        form = UserIssueBookForm(request.POST)
        if form.is_valid():
            due_date = form.cleaned_data.get("due_date")
            if not due_date:
                due_date = date.today() + timedelta(days=14)

            Transaction.objects.create(
                user=request.user,
                book=book,
                due_date=timezone.make_aware(
                    datetime.combine(due_date, datetime.min.time())
                ),
                status="ISSUED",
            )

            book.available_copies -= 1
            book.save()

            messages.success(request, f"{book.title} issued successfully!")
            return redirect("my_books")
    else:
        form = UserIssueBookForm(initial={"book": book})

    return render(
        request,
        "core/issue_book.html",
        {"form": form, "book": book},
    )


@login_required
def user_issue_book(request):
    """
    Optional flow where user chooses a book from a dropdown to issue.
    """
    if request.method == "POST":
        form = UserIssueBookForm(request.POST)
        if form.is_valid():
            book = form.cleaned_data["book"]
            due_date = form.cleaned_data.get("due_date")

            if Transaction.objects.filter(
                user=request.user, book=book, status="ISSUED"
            ).exists():
                messages.warning(request, "You already issued this book.")
                return redirect("user_dashboard")

            if book.available_copies < 1:
                messages.error(request, "Book not available.")
                return redirect("user_dashboard")

            if not due_date:
                due_date = date.today() + timedelta(days=14)

            Transaction.objects.create(
                user=request.user,
                book=book,
                due_date=timezone.make_aware(
                    datetime.combine(due_date, datetime.min.time())
                ),
                status="ISSUED",
            )

            book.available_copies -= 1
            book.save()

            messages.success(request, f"{book.title} issued successfully!")
            return redirect("my_books")
    else:
        form = UserIssueBookForm()

    return render(request, "core/user_issue_book.html", {"form": form})


@login_required
def my_books(request):
    """
    Show all transactions for the logged-in user with live fine estimates.
    """
    transactions = Transaction.objects.filter(user=request.user).order_by(
        "-borrow_date"
    )

    now = timezone.now()
    for tx in transactions:
        if tx.status == "ISSUED":
            overdue_days, fine = _calculate_overdue_and_fine(tx.due_date, now)
            tx.display_fine = fine
        else:
            tx.display_fine = tx.fine_amount

    return render(request, "core/my_books.html", {"transactions": transactions})


@login_required
def return_book(request, trans_id):
    """
    User-initiated return. Marks transaction as returned and records fine.
    """
    transaction = get_object_or_404(
        Transaction,
        id=trans_id,
        user=request.user,
    )

    if transaction.status != "ISSUED":
        messages.info(request, "This book is already returned.")
        return redirect("my_books")

    overdue_days, fine = _calculate_overdue_and_fine(transaction.due_date)

    transaction.status = "RETURNED"
    transaction.return_date = timezone.now()
    transaction.fine_amount = fine
    transaction.days_overdue = overdue_days
    transaction.save()

    book = transaction.book
    book.available_copies += 1
    book.save()

    messages.success(
        request,
        f"Returned '{book.title}' successfully. Fine recorded: ₹{fine}",
    )
    return redirect("my_books")


@login_required
def fine_details(request, trans_id):
    """
    Detailed fine breakdown for a single transaction.
    """
    transaction = get_object_or_404(
        Transaction,
        id=trans_id,
        user=request.user,
    )

    rate = 5
    overdue_days = 0
    fine_amount = 0
    is_estimate = False

    if transaction.status == "ISSUED":
        overdue_days, fine_amount = _calculate_overdue_and_fine(
            transaction.due_date
        )
        is_estimate = True
    else:
        fine_amount = transaction.fine_amount
        overdue_days = transaction.days_overdue or 0
        if fine_amount > 0 and overdue_days == 0:
            overdue_days = int(fine_amount / rate)

    context = {
        "transaction": transaction,
        "overdue_days": overdue_days,
        "fine_amount": fine_amount,
        "rate": rate,
        "is_estimate": is_estimate,
    }
    return render(request, "core/fine_details.html", context)


@login_required
def profile(request):
    if request.method == "POST":
        form = UserProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Your profile has been updated!")
            return redirect("profile")
    else:
        form = UserProfileForm(instance=request.user)

    return render(request, "core/profile.html", {"form": form})


# ----------------- LIKE & WISHLIST -----------------
@login_required
def toggle_like(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if request.user in book.likes.all():
        book.likes.remove(request.user)
        liked = False
    else:
        book.likes.add(request.user)
        liked = True
    return JsonResponse({"liked": liked, "total_likes": book.total_likes()})

def like_book(request, book_id):
    book = Book.objects.get(id=book_id)
    like, created = Like.objects.get_or_create(user=request.user, book=book)

    if not created:
        like.delete()
        return JsonResponse({'liked': False})
    else:
        return JsonResponse({'liked': True})


@login_required
def toggle_wishlist(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if request.user in book.wishlist.all():
        book.wishlist.remove(request.user)
        wishlisted = False
    else:
        book.wishlist.add(request.user)
        wishlisted = True
    return JsonResponse({"wishlisted": wishlisted})