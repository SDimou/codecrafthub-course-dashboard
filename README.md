# 🚀 CodeCraftHub: Learning Course Tracker API

Welcome to **CodeCraftHub**! This is a simple, lightweight REST API built with Python and the Flask framework. It is designed specifically for developers who want to learn the basics of RESTful web services and CRUD operations without the complexity of a full database.

## 📖 Project Overview
CodeCraftHub allows you to track a list of courses you want to learn. It uses a simple **JSON text file** (`courses.json`) to store data, making it easy to see exactly how your information is saved on your computer.

This project is a great starting point for understanding how a backend server:
1. Receives requests from a user.
2. Validates data.
3. Reads from and writes to a file.
4. Sends back responses in JSON format.

---

## ✨ Features
- **Full CRUD Support**: Create, Read, Update, and Delete courses.
- **Automatic ID Generation**: No need to manually assign IDs; the system handles it.
- **Data Persistence**: Your courses are saved to a file so they don't disappear when the server stops.
- **Error Handling**: Friendly messages when things go wrong (e.g., missing fields or invalid status).
- **No Setup Required**: Automatically creates its own "database" file on the first run.

---

## 🛠️ Installation Instructions

### Prerequisites
Make sure you have **Python 3.7+** installed on your machine.

### Step-by-Step Setup
1. **Create a project folder**:
   ```bash
   mkdir CodeCraftHub
   cd CodeCraftHub
   ```
2. **Set up a Virtual Environment (Recommended)**:

   This keeps your project dependencies separate from your system Python.

   ```bash
   # Windows
     python -m venv venv
     .\venv\Scripts\activate

    # macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```
3. **Install Flask:**
   ```bash
   pip install flask
   ```
4. **Add the code**:

   Create a file named `app.py` in your folder and paste the Flask code provided in the previous steps.

---

## 🚀 How to Run the Application

1. Open your terminal/command prompt in the project folder.

2. Ensure your virtual environment is active.

3. Run the server:
 ```bash
   python app.py
   ```

4. You should see a message: `* Running on http://127.0.0.1:5000/ (Press CTRL+C to quit)`

---

## 📡 API Endpoints Documentation

All requests and responses use JSON format.

1. **Get All Courses**
- **Endpoint**: `GET /api/courses`
- **Description**: Returns a list of all courses currently in the system.
2. **Add a New Course**
- **Endpoint**: `POST /api/courses`
- **Required JSON Fields**:
 ```json
   {
        "name": "Course Name",
        "description": "Description here",
        "target_date": "YYYY-MM-DD",
        "status": "Not Started"
    }
   ```
- **Valid Statuses**: `Not Started`, `In Progress`, `Completed`.

3. **Get a Specific Course**
- **Endpoint**: `GET /api/courses/<id>`
- **Example**: `/api/courses/1`
4. **Update a Course**
- **Endpoint**: `PUT /api/courses/<id>`
- **Description**: Updates the entire course object. Requires the same JSON fields as the POST request.
5. **Delete a Course** 
- **Endpoint**: `DELETE /api/courses/<id>`
- **Description**: Permanently removes a course from the file.
6. **Get Course Statistics**
- **Endpoint**: `GET /api/courses/stats`
- **Description**: Provides a high-level summary of your learning progress.
- **Example Response**:
 ```json
        {
        "by_status": {
            "Completed": 0,
            "In Progress": 0,
            "Not Started": 0
        },
        "total_courses": 0
    }
   ```

---

## 🧪 Testing Instructions

You can test this API using the curl commands provided in our documentation, or by using a tool like **Postman**.

**Quick Test with Curl**: 
 ```bash
   curl -X GET [http://127.0.0.1:5000/api/courses](http://127.0.0.1:5000/api/courses)
   ```
---

## 📂 Project Structure

```bash
CodeCraftHub/
├── app.py              # The "Brain": Contains API logic and routes
├── courses.json        # The "Database": Created automatically to store your data
└── venv/               # The "Library": Contains Python/Flask files (do not edit)
```
---

## ❓ Troubleshooting Common Issues

| Issue  | Solution                                                                 |
| :----- | :---------------------------------------------------------------------- |
| "ModuleNotFoundError: No module named 'flask'" | You forgot to run `pip install flask` or your virtual environment isn't active. communications |
| "Address already in use" | Another app is running on port 5000. Close it or restart your computer.                         |
| "404 Not Found" | Check that your URL is correct (e.g., `/api/courses` vs `/courses`). |
| "400 Bad Request" | Check your JSON formatting. Ensure all required fields are included. |

---

## 💡 Learning Tip
Open the `courses.json` file in your text editor while you send `POST` or `DELETE` requests. You will see the file update in real-time!