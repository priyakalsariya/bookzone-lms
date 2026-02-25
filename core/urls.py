from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [

    # ---------------- AUTH ----------------
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('register/', views.register, name='register'),

    # ---------------- GENERAL ----------------
    path('', views.home, name='home'),
    path('search/', views.search_books, name='search'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),

    # ---------------- ADMIN ----------------
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),

    path('add-book/', views.add_book, name='add_book'),
    path('edit-book/<int:book_id>/', views.edit_book, name='edit_book'),
    path('delete-book/<int:book_id>/', views.delete_book, name='delete_book'),

    path('issue-book/', views.admin_issue_book, name='admin_issue_book'),
    path('issued-books/', views.view_issued_books, name='view_issued_books'),
    path('admin-return/<int:trans_id>/', views.admin_return_book, name='admin_return_book'),

    path('fines/', views.view_fines, name='view_fines'),

    path('manage-users/', views.manage_users, name='manage_users'),
    path('toggle-user/<int:user_id>/', views.toggle_user_status, name='toggle_user_status'),
    path('toggle-staff/<int:user_id>/', views.toggle_staff_status, name='toggle_staff_status'),
    path('delete-user/<int:user_id>/', views.delete_user, name='delete_user'),

    path('manage-categories/', views.manage_categories, name='manage_categories'),
    path('add-category/', views.add_category, name='add_category'),
    path('edit-category/<int:cat_id>/', views.edit_category, name='edit_category'),
    path('delete-category/<int:cat_id>/', views.delete_category, name='delete_category'),

    # ---------------- USER ----------------
    path('user-dashboard/', views.user_dashboard, name='user_dashboard'),
    path('borrow/<int:book_id>/', views.borrow_book, name='borrow_book'),
    path('my-books/', views.my_books, name='my_books'),
    path('profile/', views.profile, name='profile'),
    path('fine-details/<int:trans_id>/', views.fine_details, name='fine_details'),
    path('return-book/<int:trans_id>/', views.return_book, name='return_book'),

    path('user-issue-book/', views.user_issue_book, name='user_issue_book'),

    # ---------------- LIKE / WISHLIST ----------------
    path('like-book/<int:book_id>/', views.like_book, name='like_book'),
    path('wishlist/<int:book_id>/', views.toggle_wishlist, name='toggle_wishlist'),
]