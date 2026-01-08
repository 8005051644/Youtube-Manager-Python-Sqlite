# 📺 YouTube Manager App using Python & SQLite

A simple **command-line based YouTube Manager application** built with **Python** and **SQLite**.  
This project was created to practice **Python functions, database operations, and CRUD concepts**.

---

## 🚀 Features

- 📋 List all videos
- ➕ Add new videos
- ✏️ Update existing video details
- ❌ Delete videos
- 🗄️ Data stored locally using SQLite database
- 🔒 Uses parameterized SQL queries (safe & secure)

---

## 🛠️ Tech Stack

- **Python 3**
- **SQLite3** (built-in Python module)
- **VS Code**

---

## 📂 Project Structure

Youtube-Manager-Using-SQLite/
│
├── app.py # Main Python application
├── youtube.db # SQLite database file (auto-created)
└── README.md # Project documentation

yaml
Copy code

> ℹ️ `youtube.db` file is automatically created when you run the program for the first time.

---

## ▶️ How to Run the Project

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/Youtube-Manager-Using-SQLite.git
cd Youtube-Manager-Using-SQLite
2️⃣ Run the application
bash
Copy code
python app.py
📸 Sample Menu
markdown
Copy code
Youtube Manager app with DB
1. List videos
2. Add videos
3. Update videos
4. Delete videos
5. Exit
🧠 How the Application Works
User selects an option from the menu

Input is taken from the terminal

Functions handle the logic

SQL queries interact with the SQLite database

Changes are saved using conn.commit()

🗄️ Database Schema
sql
Copy code
CREATE TABLE videos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    time TEXT NOT NULL
);
🧪 Operations Used
Create → INSERT INTO videos

Read → SELECT * FROM videos

Update → UPDATE videos SET ...

Delete → DELETE FROM videos

🎯 Learning Outcomes
SQLite database connection in Python

Understanding cursors and connections

CRUD operations

Functions and parameter passing

Handling user input in CLI applications

📈 Future Improvements
Input validation

Search functionality

Better UI

Convert into a Django web application

Add user authentication

👤 Author
Rajnish
Student | Python Backend Learner

⭐ Support
If you find this project useful, please ⭐ star the repository on GitHub!