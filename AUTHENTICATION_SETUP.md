# Django Todo App - Authentication & Authorization System

## What Has Been Implemented

### 1. **User Authentication**
- User Registration with email and name fields
- Secure login with password validation
- Logout functionality
- Session-based authentication

### 2. **Authorization System**
- Tasks are now linked to individual users via ForeignKey
- Users can only view and manage their own tasks
- Authorization checks on all task operations (edit, delete, mark done/undone)
- Role-based permissions through Django's built-in User model

### 3. **Updated Models**
- **Task Model**: Added `user = models.ForeignKey(User, on_delete=models.CASCADE)`
- Ensures data isolation between users

### 4. **New Forms** (`forms.py`)
- **UserRegistrationForm**: Custom registration form with Bootstrap styling
- **UserLoginForm**: Streamlined login form
- **TaskForm**: Form for creating/editing tasks

### 5. **Enhanced Views**
- `register()`: User registration view
- `user_login()`: User login view
- `user_logout()`: User logout view
- All task views now require authentication and authorization

### 6. **Security Features**
- `@login_required` decorators on all protected views
- User ownership validation before allowing task modifications
- CSRF protection on all forms
- Password validation with Django's built-in validators

### 7. **Updated Templates**
- **login.html**: Beautiful login page with gradient styling
- **register.html**: Registration page with password requirements
- **home.html**: Enhanced dashboard with:
  - User info and logout button
  - Message display system
  - Task statistics (pending/completed counts)
  - Improved UI with Font Awesome icons
- **edit_task.html**: Improved task editing interface

### 8. **URL Configuration**
- `/todo/register/` - User registration
- `/todo/login/` - User login
- `/todo/logout/` - User logout
- All task URLs now with authentication protection

## Setup Instructions

### Step 1: Create Database Migration
Since the Task model now has a ForeignKey to User, you need to create a migration:

```bash
# Activate your virtual environment (if not already activated)
cd c:\Users\naker\OneDrive\Desktop\Django\ToDo

# Create migration
python manage.py makemigrations

# Apply migration
python manage.py migrate
```

**Important**: When prompted during migration, Django will ask how to handle existing tasks without a user. Choose option 1 (provide a default) and select an existing user, or you can delete the database and start fresh.

### Step 2: Create a Superuser (Optional, for admin access)
```bash
python manage.py createsuperuser
```

### Step 3: Run the Development Server
```bash
python manage.py runserver
```

### Step 4: Access the App
- Navigate to: `http://localhost:8000/`
- You'll be redirected to the login page
- Create a new account by clicking "Sign up here"
- Log in with your credentials
- Start managing your tasks!

## User Flows

### Registration Flow
1. User visits the app → Redirected to login page
2. User clicks "Sign up here"
3. Fills out registration form
4. Account is created and user is notified
5. User clicks link to login

### Login Flow
1. User enters credentials
2. Django authenticates the username and password
3. Session is created
4. User is redirected to homepage with their tasks

### Task Management
1. User logs in and sees their tasks
2. Can create, edit, mark done, or delete only their own tasks
3. Each task is associated with the logged-in user
4. Tasks are isolated - users can only see their own

## Security Features

✓ **Password Security**: Django's strong password validators
✓ **User Isolation**: Each user sees only their tasks
✓ **Authorization Checks**: Server-side validation prevents unauthorized actions
✓ **CSRF Protection**: Built into all forms
✓ **Session Management**: Proper login/logout handling
✓ **Encrypted Passwords**: Django uses PBKDF2 by default

## Project Structure

```
ToDo/
├── todo/
│   ├── models.py          (Task model with User ForeignKey)
│   ├── forms.py           (NEW - Registration, Login, Task forms)
│   ├── views.py           (Authentication views + protected task views)
│   ├── urls.py            (Auth URL routes)
│   └── migrations/
├── todo_main/
│   ├── settings.py        (Updated with LOGIN_URL config)
│   ├── urls.py
│   └── views.py           (Updated home view with auth)
├── templates/
│   ├── login.html         (NEW)
│   ├── register.html      (NEW)
│   ├── home.html          (Updated)
│   └── edit_task.html     (Updated)
└── manage.py
```

## Features Overview

### For Users
- **Secure Account**: Password protected accounts
- **Personal Dashboard**: See only your tasks
- **Task Management**: Create, edit, mark complete, delete
- **Session Management**: Stay logged in across page reloads
- **Beautiful UI**: Modern, responsive design

### For Developers
- **Django Built-in Auth**: Uses Django's proven authentication system
- **Extensible Forms**: Easy to add more fields to registration
- **Reusable Components**: Forms can be used in other views
- **Clean Code**: Well-organized views with proper decorators

## Customization Options

### Change Password
Add this view for password changes:
```python
from django.contrib.auth.views import PasswordChangeView
```

### User Profile
Create a UserProfile model to store additional user info

### Email Verification
Add email verification during registration

### Remember Me
Implement "Remember Me" functionality

### Two-Factor Authentication
Add 2FA for enhanced security

## Troubleshooting

**Q: I get "user" is not allowed error during migration**
- This is normal. When Django finds existing tasks without users, choose option 1 and select a default user.

**Q: Users can see other users' tasks**
- This shouldn't happen if migrations were applied correctly. Verify Task.user filter is in place.

**Q: Login redirects to login page in a loop**
- Ensure LOGIN_URL = 'login' is set in settings.py and this URL exists.

**Q: Tasks from before authentication are gone**
- They might exist without users. Run: `Task.objects.filter(user__isnull=True).delete()`

## Next Steps

1. ✅ Run migrations
2. ✅ Test registration and login
3. ✅ Test task creation and management
4. Consider: Email verification, password reset, user profiles
5. Deploy with proper security settings (DEBUG=False, etc.)

## Support

For Django documentation:
- Django Auth: https://docs.djangoproject.com/en/6.0/topics/auth/
- User Model: https://docs.djangoproject.com/en/6.0/ref/contrib/auth/#user-model
- Decorators: https://docs.djangoproject.com/en/6.0/topics/auth/default/#the-login-required-decorator

Enjoy your secure Todo app! 🎉
