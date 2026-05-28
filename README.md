# Smart File Automation System

## About The Project

Smart File Automation System is a Flask-based web application developed using Python, HTML, and CSS that automates file management operations such as uploading, sorting, renaming, and logging.
This project demonstrates:
- File automation
- File handling
- User input handling
- Logging systems
- Exception handling
- Flask web development

---

# Features

- Upload multiple files
- Automatically sort files into folders
- Rename files using user input
- Generate operation logs
- Responsive web interface
- Exception handling support
- Uses Python OS module for automation

---

# Technologies Used

## Backend
- Python
- Flask

## Frontend
- HTML
- CSS

## Python Modules
- os
- shutil
- datetime

---

# Project Structure

```plaintext
Adharshini_internspark_task1/
│
├── app.py
├── operations.log
├── requirements.txt
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── uploads/
│
└── sorted_files/
    ├── Images/
    ├── PDFs/
    └── TextFiles/
```

---

# Folder & File Explanation

## app.py
Main Flask backend application responsible for:
- Uploading files
- Sorting files
- Renaming files
- Logging operations

---

## operations.log
Stores logs of all operations performed by the application.

### Example:
```plaintext
Uploaded: photo.png
Sorted Image: photo.png
Renamed: photo.png → myphoto.png
```

---

## requirements.txt
Contains required Python packages for running the project.

### Example:
```plaintext
Flask
```

---

## templates/index.html
Frontend HTML page for:
- Uploading files
- Sorting files
- Renaming files
- Viewing logs

---

## static/style.css
Contains CSS styling for the web application user interface.

---

## uploads/
Temporary folder where uploaded files are stored before processing.

---

## sorted_files/
Stores automatically sorted files.

### Images/
Contains:
- JPG
- PNG
- JPEG files

### PDFs/
Contains:
- PDF files

### TextFiles/
Contains:
- TXT files

---

# How The Project Works

## 1. Upload Files
Users upload files using the web interface.

Uploaded files are stored inside:
```plaintext
uploads/
```

---

## 2. Sort Files
When the user clicks:
```plaintext
Sort Files
```

The application automatically checks file extensions and moves files into categorized folders.

### Example:
| File Type | Destination Folder |
|-----------|-------------------|
| JPG / PNG / JPEG | Images |
| PDF | PDFs |
| TXT | TextFiles |

---

## 3. Rename Files
Users enter:
- Existing filename
- New filename

The application renames the file while preserving its original extension.

### Example:
```plaintext
photo.png → myphoto.png
```

---

## 4. Logging System
All operations are recorded inside:
```plaintext
operations.log
```

### Example Logs:
```plaintext
Uploaded: photo.png
Sorted Image: photo.png
Renamed: photo.png → myphoto.png
```

---

# Requirements

Install the following before running the project:

- Python 3.x
- Flask
- Visual Studio Code (Recommended)

Install Flask using:

```bash
pip install flask
```

---

# How To Run The Project

## Step 1
Open the project folder in VS Code.

---

## Step 2
Open terminal inside the project folder.

---

## Step 3
Run the Flask application:

```bash
python app.py
```

---

## Step 4
After running successfully, terminal will display:

```plaintext
Running on http://127.0.0.1:5000
```

---

## Step 5
Open browser and visit:

```plaintext
http://127.0.0.1:5000
```

The Smart File Automation System application will open.

---

# How To Use The Project

## Upload Files
- Click:
```plaintext
Choose Files
```

- Select files such as:
  - PNG
  - JPG
  - PDF
  - TXT

- Click:
```plaintext
Upload
```

---

## Sort Files
Click:
```plaintext
Sort Files
```

The application automatically sorts files into categorized folders.

---

## Rename Files
Enter:
- Existing filename
- New filename

Then click:
```plaintext
Rename
```

### Example:
```plaintext
photo.png → myphoto.png
```

---

## View Logs
Click:
```plaintext
View Logs
```

The application displays all operation logs.

---

# Sample Input

Uploaded Files:
```plaintext
photo.png
resume.pdf
notes.txt
```

Rename Input:
```plaintext
Old filename: photo.png
New filename: myphoto
```

---

# Sample Output

Sorted folders:
```plaintext
sorted_files/
 ├── Images/
 ├── PDFs/
 └── TextFiles/
```

Renamed file:
```plaintext
myphoto.png
```

Logs:
```plaintext
Uploaded: photo.png
Sorted Image: photo.png
Renamed: photo.png → myphoto.png
```

---

# Key Concepts Used

- File Automation
- File Handling
- Flask Web Development
- OS Module
- Exception Handling
- Logging System
- User Input Handling

---

# Future Improvements

- Drag & Drop Upload
- Dark Mode
- Database Integration
- User Authentication
- File Preview System
- Duplicate File Detection

---

# Author

Developed as a Python automation project using Flask, HTML, and CSS.

# Project Documentation (PDF)

You can view the complete project report here:

📄 Google Drive PDF Link:
https://docs.google.com/document/d/168cUCtXYo8muomiunw-FjWNjydml0TKF3E94RJDpEtI/edit?usp=drive_link
