# 🎯 Online Quiz System

A full-featured **Online Quiz System** built with **Django** that allows teachers to create quizzes, students to take quizzes, and administrators to manage the entire platform.

This project is being developed as a professional portfolio project following Django best practices, clean architecture, and modular design.

---

## 📌 Features

### 👨‍💼 Admin

- Manage users
- Manage teachers and students
- Manage subjects
- Manage quizzes
- Monitor quiz activities
- View reports and analytics

### 👨‍🏫 Teacher

- Register/Login
- Create subjects
- Create quizzes
- Add questions
- Publish quizzes
- View student results
- Generate reports

### 👨‍🎓 Student

- Register/Login
- View available quizzes
- Attempt quizzes
- Automatic scoring
- View results
- Quiz history
- Leaderboard

---

# 🚀 Tech Stack

| Technology            | Version      |
| --------------------- | ------------ |
| Python                | 3.12+        |
| Django                | 5.x / 6.x    |
| SQLite                | Development  |
| PostgreSQL            | Production   |
| Bootstrap 5           | UI           |
| HTML5                 | Frontend     |
| CSS3                  | Styling      |
| JavaScript            | Quiz Timer   |
| Pillow                | Image Upload |
| Django REST Framework | (Upcoming)   |

---

# 📂 Project Structure

```
Quiz App/
│
├── academics/
├── accounts/
├── attempts/
├── config/
├── dashboard/
├── media/
├── questions/
├── quizzes/
├── reports/
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/
│
├── venv/
│
├── db.sqlite3
├── manage.py
├── requirements.txt
└── README.md
```

---

# ✨ Features

- ✅ Custom User Model
- ✅ Role-Based Authentication
- ✅ Teacher Dashboard
- ✅ Student Dashboard
- ✅ Admin Dashboard
- ✅ Subject Management
- ✅ Quiz Management
- ✅ Question Management
- ✅ Quiz Timer
- ✅ Auto Evaluation
- ✅ Result Generation
- ✅ Leaderboard
- ✅ Reports
- ✅ CSV Export
- ✅ PDF Export
- ✅ Responsive Bootstrap UI
- ✅ REST API (Upcoming)

---

# 🗄 Database Design

Main Models

- User
- TeacherProfile
- StudentProfile
- Subject
- Quiz
- Question
- Choice
- QuizAttempt
- StudentAnswer

---

# 🏗 Development Roadmap

## Phase 1

- [x] Project Setup
- [x] Custom User Model
- [x] Django Configuration

## Phase 2

- [ ] Authentication
- [ ] User Profiles
- [ ] Django Admin Customization

## Phase 3

- [ ] Subject Management

## Phase 4

- [ ] Quiz Management

## Phase 5

- [ ] Question Management

## Phase 6

- [ ] Quiz Attempt System

## Phase 7

- [ ] Automatic Evaluation

## Phase 8

- [ ] Results & Leaderboard

## Phase 9

- [ ] Reports & Analytics

## Phase 10

- [ ] REST API

## Phase 11

- [ ] Deployment

---

# ⚙ Installation

## 1. Clone the Repository

```bash
git clone https://github.com/your-username/online-quiz-system.git
```

## 2. Navigate to Project

```bash
cd online-quiz-system
```

## 3. Create Virtual Environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 6. Create Superuser

```bash
python manage.py createsuperuser
```

---

## 7. Run the Server

```bash
python manage.py runserver
```

Open

```
http://127.0.0.1:8000/
```

Admin

```
http://127.0.0.1:8000/admin/
```

---

# 📸 Screenshots

Screenshots will be added as the project progresses.

---

# 📖 Learning Objectives

This project demonstrates:

- Django Project Structure
- Custom User Model
- Authentication & Authorization
- Role-Based Access Control
- CRUD Operations
- ORM Relationships
- Django Forms
- Class-Based Views
- Bootstrap Integration
- JavaScript Timer
- Query Optimization
- REST APIs
- Deployment

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push the branch
5. Open a Pull Request

---

# 👨‍💻 Author

**Pukar Bade**

- GitHub: https://github.com/pukarst
- Portfolio: https://pukarbade.com.np

---

# 📜 License

This project is licensed under the MIT License.

---

⭐ If you found this project useful, consider giving it a star on GitHub.
