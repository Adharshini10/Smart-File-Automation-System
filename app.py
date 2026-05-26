from flask import Flask, render_template, request
import os
import shutil
from datetime import datetime

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
SORTED_FOLDER = "sorted_files"
LOG_FILE = "operations.log"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(SORTED_FOLDER, exist_ok=True)


# ---------------- LOGGING ----------------
def log_action(message):
    try:
        with open(LOG_FILE, "a") as f:
            f.write(f"{datetime.now()} - {message}\n")
    except Exception as e:
        print("Logging Error:", e)


# ---------------- FILE SORTING ----------------
def sort_files():
    try:
        img_path = os.path.join(SORTED_FOLDER, "Images")
        pdf_path = os.path.join(SORTED_FOLDER, "PDFs")
        txt_path = os.path.join(SORTED_FOLDER, "TextFiles")

        os.makedirs(img_path, exist_ok=True)
        os.makedirs(pdf_path, exist_ok=True)
        os.makedirs(txt_path, exist_ok=True)

        for file in os.listdir(UPLOAD_FOLDER):
            file_path = os.path.join(UPLOAD_FOLDER, file)

            if os.path.isdir(file_path):
                continue

            # IMAGES (jpg, png, jpeg)
            if file.lower().endswith((".jpg", ".jpeg", ".png")):
                shutil.move(file_path, os.path.join(img_path, file))
                log_action(f"Sorted Image: {file}")

            # PDFs
            elif file.lower().endswith(".pdf"):
                shutil.move(file_path, os.path.join(pdf_path, file))
                log_action(f"Sorted PDF: {file}")

            # TEXT FILES (rename + move)
            elif file.lower().endswith(".txt"):
                new_name = "Text_" + file
                new_path = os.path.join(UPLOAD_FOLDER, new_name)

                os.rename(file_path, new_path)
                shutil.move(new_path, os.path.join(txt_path, new_name))

                log_action(f"Renamed & Sorted TXT: {file}")

    except Exception as e:
        log_action(f"Sorting Error: {e}")


# ---------------- RENAMING ----------------
def rename_file(old_name, new_name):
    try:
        old_path = os.path.join(UPLOAD_FOLDER, old_name)

        if not os.path.exists(old_path):
            return False

        ext = old_name.split(".")[-1]
        new_file = f"{new_name}.{ext}"
        new_path = os.path.join(UPLOAD_FOLDER, new_file)

        os.rename(old_path, new_path)

        log_action(f"Renamed: {old_name} → {new_file}")
        return True

    except Exception as e:
        log_action(f"Rename Error: {e}")
        return False


# ---------------- FLASK ROUTE (USER INPUT HANDLING) ----------------
@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":

        # UPLOAD FILES
        if "upload" in request.form:
            try:
                files = request.files.getlist("files")

                for f in files:
                    if f.filename:
                        path = os.path.join(UPLOAD_FOLDER, f.filename)
                        f.save(path)
                        log_action(f"Uploaded: {f.filename}")

                message = "Files uploaded successfully!"

            except Exception as e:
                message = str(e)

        # SORT FILES
        elif "sort" in request.form:
            sort_files()
            message = "Files sorted successfully!"

        # RENAME FILES
        elif "rename" in request.form:
            old = request.form["old_name"]
            new = request.form["new_name"]

            if rename_file(old, new):
                message = "File renamed successfully!"
            else:
                message = "File not found or error!"

        # VIEW LOGS
        elif "logs" in request.form:
            try:
                with open(LOG_FILE, "r") as f:
                    message = f.read()
            except:
                message = "No logs available."

    return render_template("index.html", message=message)


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)