# Django Todo App

A feature-rich **Todo List Web Application** built using the **Django Web Framework** with user authentication and authorization.

This project allows users to create accounts, securely log in, and manage their personal todo tasks with full CRUD operations.

---

## 🚀 Features

### Core Todo Functionality
* ✅ Add new tasks
* ✅ View all personal tasks
* ✅ Edit existing tasks
* ✅ Mark tasks as completed/incomplete
* ✅ Delete tasks
* ✅ Task statistics (pending/completed counts)

### Authentication & Security
* 🔐 User Registration with password validation
* 🔐 Secure Login/Logout functionality
* 🔐 Session-based authentication
* 🔐 CSRF protection on all forms
* 🔐 User-specific task isolation - users can only access their own tasks
* 🔐 Authorization checks on all task operations

### User Interface
* 🎨 Beautiful gradient-styled login and registration pages
* 🎨 Responsive dashboard with user info
* 🎨 Font Awesome icons for better UX
* 🎨 Clean and intuitive task management interface
* 🎨 Message system for user feedback

---

## 🛠️ Technologies Used

* **Python 3.x** - Programming language
* **Django 6.0+** - Web framework
* **SQLite** - Database
* **HTML5** - Markup
* **CSS3** - Styling
* **Font Awesome** - Icons

---

## 📋 Requirements

```
Django>=6.0
sqlparse
asgiref
tzdata
```

---

## 📁 Project Structure

```
ToDo/
│
├── manage.py
├── db.sqlite3
├── README.md
├── AUTHENTICATION_SETUP.md
│
├── env1/                           # Virtual environment
│   └── ...
│
├── todo_main/                      # Project settings
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   ├── wsgi.py
│   └── views.py
│
├── todo/                           # Django app
│   ├── models.py                   # Task and User models
│   ├── views.py                    # Views with auth decorators
│   ├── urls.py                     # App URL routing
│   ├── forms.py                    # Registration, login, and task forms
│   ├── admin.py                    # Admin panel configuration
│   ├── apps.py
│   ├── tests.py
│   └── migrations/                 # Database migrations
│
├── templates/                      # HTML templates
│   ├── home.html                   # Main dashboard
│   ├── login.html                  # Login page
│   ├── register.html               # Registration page
│   └── edit_task.html              # Task edit form
│
└── media/                          # Media files
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd ToDo
```

### 2. Create and Activate Virtual Environment
```bash
# Create virtual environment
python -m venv env1

# Activate virtual environment
# On Windows:
env1\Scripts\activate
# On macOS/Linux:
source env1/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Optional - for admin panel)
```bash
python manage.py createsuperuser
```

### 6. Run Development Server
```bash
python manage.py runserver
```

The app will be available at `http://localhost:8000/`

---

## 🔐 User Flows

### Registration
1. Navigate to the app homepage
2. You'll be redirected to the login page
3. Click **"Sign up here"**
4. Fill out the registration form with your details
5. Account is created successfully
6. Log in with your credentials

### Login
1. Enter your username and password
2. Click **"Login"**
3. Access your personal todo dashboard
4. Start managing your tasks

### Managing Tasks
1. Click **"Add Task"** to create a new task
2. Click **"Edit"** to modify a task
3. Check the tick box to mark tasks as complete
4. Click **"Delete"** to remove a task
5. View task statistics on the dashboard

---

## 📝 API Endpoints

- `GET /` - Homepage (redirects to todo)
- `GET /todo/` - Dashboard (requires login)
- `POST /todo/add/` - Create new task (requires login)
- `GET /todo/<id>/edit/` - Edit task page (requires login)
- `POST /todo/<id>/edit/` - Update task (requires login)
- `GET /todo/<id>/delete/` - Delete task (requires login)
- `GET /todo/register/` - Registration page
- `POST /todo/register/` - Create new account
- `GET /todo/login/` - Login page
- `POST /todo/login/` - Authenticate user
- `GET /todo/logout/` - Logout user (requires login)

---

## 🔒 Security Features

- **@login_required** decorator on all protected views
- User ownership validation before task modifications
- CSRF protection on all forms
- Password validation with Django's built-in validators
- Session-based authentication
- User-specific data isolation

---

## 📄 Additional Documentation

For detailed authentication and setup information, see [AUTHENTICATION_SETUP.md](AUTHENTICATION_SETUP.md)

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```
git clone https://github.com/ashok-nakerekanti/Django---ToDo-app.git
```

### 2. Navigate to the Project Folder

```
cd Django---ToDo-app
```

### 3. Create a Virtual Environment

```
python -m venv env
```

### 4. Activate Virtual Environment

**Windows**

```
env\Scripts\activate
```

**Mac/Linux**

```
source env/bin/activate
```

### 5. Install Dependencies

```
pip install -r requirements.txt
```

### 6. Run Migrations

```
python manage.py migrate
```
