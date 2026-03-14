# Django---ToDo-app
# Django Todo App

A simple **Todo List Web Application** built using the **Django Web Framework**.
This project allows users to create, update, mark tasks as completed, and delete tasks.

---

## 🚀 Features

* Add new tasks
* View all tasks
* Mark tasks as completed
* Delete tasks
* Clean and simple user interface
* Built with Django backend

---

## 🛠️ Technologies Used

* Python
* Django
* HTML
* CSS
* SQLite Database

---

## 📁 Project Structure

```
Django-ToDo-app/
│
├── manage.py
├── requirements.txt
│
├── todo/                # Django app
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── migrations/
│
├── templates/           # HTML templates
│   └── todo.html
│
└── db.sqlite3
```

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
