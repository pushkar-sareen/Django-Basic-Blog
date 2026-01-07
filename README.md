# Django Blog Application

A simple Django-based blog application that demonstrates how to:

- Consume external APIs using the **Python `requests` library** (JSONPlaceholder)
- Store and manage data using **SQLite3**
- Handle **user queries** and persist them in the database
- Display blog posts and related data using Django views and templates

This project is ideal for learning Django fundamentals, API integration, and basic database operations.

---

## 🚀 Features

- Django-powered blog application
- Integration with **JSONPlaceholder API** for sample blog data
- Uses **requests** library to fetch external JSON data
- **SQLite3** database for local data storage
- Stores user-submitted queries in the database
- Clean and simple project structure

---

## 🛠️ Tech Stack

- **Backend:** Django (Python)
- **Database:** SQLite3
- **External API:** JSONPlaceholder (`https://jsonplaceholder.typicode.com/posts`)
- **HTTP Client:** requests

---

## 📂 Project Structure

```
project_root/
│── blog/                # Blog app
│── project/             # Main Django project settings
│── db.sqlite3           # SQLite database
│── manage.py
│── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

1. **Clone the repository**

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

2. **Create and activate a virtual environment**

```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Apply database migrations**

```bash
python manage.py migrate
```

5. **Run the development server**

```bash
python manage.py runserver
```

6. Open your browser and visit:

```
http://127.0.0.1:8000/
```

---

## 🔌 JSONPlaceholder API Usage

This project uses the **JSONPlaceholder API** to fetch sample blog data such as posts and users.

Example endpoint used:

```
https://jsonplaceholder.typicode.com/posts
```

Data is fetched using the `requests` library, parsed as JSON, and then displayed or stored as needed.

---

## 🗄️ Database

- Default Django **SQLite3** database (`db.sqlite3`)
- Stores:
  - User queries
  - Any locally saved blog-related data

No additional database configuration is required for development.

---

## ✍️ User Queries

- Users can submit queries via forms or input fields
- Queries are processed by Django views
- Data is stored in the SQLite database using Django ORM

---

## 📦 Requirements

Example `requirements.txt`:

```
Django
requests
```

(Exact versions may vary)

---

## 🧪 Development Notes

- This project is intended for **learning and demonstration purposes**
- JSONPlaceholder provides fake data and does not persist changes

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch (`feature/your-feature`)
3. Commit your changes
4. Open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License**.

---

## 👤 Author

- Your Name
- GitHub: https://github.com/your-username

---

⭐ If you find this project helpful, please give it a star!

