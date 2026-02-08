from flask import Flask, render_template, request, jsonify, redirect, url_for
import os
import shutil
from pathlib import Path

app = Flask(__name__)

# Base directory for documents
BASE_DIR = Path("Document_Manager")
BASE_DIR.mkdir(exist_ok=True)


@app.route('/')
def index():
    return render_template('index.html')


# 1. Create Folder
@app.route('/create_folder', methods=['POST'])
def create_folder():
    folder_name = request.form.get('folder-name', '').strip()
    if not folder_name:
        return jsonify({"message": "Folder name is required!", "status": "error"})

    folder_path = BASE_DIR / folder_name
    try:
        folder_path.mkdir(exist_ok=True)
        return jsonify({"message": f"Folder '{folder_name}' created successfully.", "status": "success"})
    except Exception as e:
        return jsonify({"message": f"Error: {str(e)}", "status": "error"})


# 2. Delete Folder
@app.route('/delete_folder', methods=['POST'])
def delete_folder():
    folder_name = request.form.get('delete-folder-name', '').strip()
    if not folder_name:
        return jsonify({"message": "Folder name is required!", "status": "error"})

    folder_path = BASE_DIR / folder_name
    if folder_path.exists():
        try:
            shutil.rmtree(folder_path)
            return jsonify({"message": f"Folder '{folder_name}' deleted successfully.", "status": "success"})
        except Exception as e:
            return jsonify({"message": f"Error: {str(e)}", "status": "error"})
    else:
        return jsonify({"message": f"Folder '{folder_name}' not found.", "status": "error"})


# 3. Create File
@app.route('/create_file', methods=['POST'])
def create_file():
    folder = request.form.get('file-folder', '').strip()
    file_name = request.form.get('file-name', '').strip()
    content = request.form.get('file-content', '')

    if not folder or not file_name:
        return jsonify({"message": "Folder and file name are required!", "status": "error"})

    folder_path = BASE_DIR / folder
    if not folder_path.exists():
        return jsonify({"message": f"Folder '{folder}' does not exist.", "status": "error"})

    file_path = folder_path / f"{file_name}.txt"
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        return jsonify({"message": f"File '{file_name}.txt' created successfully in '{folder}'.", "status": "success"})
    except Exception as e:
        return jsonify({"message": f"Error: {str(e)}", "status": "error"})


# 4. View File
@app.route('/view_file', methods=['POST'])
def view_file():
    folder = request.form.get('view-folder', '').strip()
    file_name = request.form.get('view-file-name', '').strip()

    if not folder or not file_name:
        return jsonify({"message": "Folder and file name are required!", "status": "error"})

    file_path = BASE_DIR / folder / f"{file_name}.txt"
    if file_path.exists():
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
            return jsonify({"message": content, "status": "success", "type": "view"})
        except Exception as e:
            return jsonify({"message": f"Error reading file: {str(e)}", "status": "error"})
    else:
        return jsonify({"message": "File not found.", "status": "error"})


# 5. Delete File
@app.route('/delete_file', methods=['POST'])
def delete_file():
    folder = request.form.get('del-folder', '').strip()
    file_name = request.form.get('del-file-name', '').strip()

    if not folder or not file_name:
        return jsonify({"message": "Folder and file name are required!", "status": "error"})

    file_path = BASE_DIR / folder / f"{file_name}.txt"
    if file_path.exists():
        try:
            file_path.unlink()
            return jsonify({"message": f"File '{file_name}.txt' deleted successfully.", "status": "success"})
        except Exception as e:
            return jsonify({"message": f"Error: {str(e)}", "status": "error"})
    else:
        return jsonify({"message": "File not found.", "status": "error"})


# 6. List Folders
@app.route('/list_folders', methods=['GET'])
def list_folders():
    try:
        folders = [item.name for item in BASE_DIR.iterdir() if item.is_dir()]
        if folders:
            message = "Folders:\n" + "\n".join(f"- {f}" for f in sorted(folders))
        else:
            message = "No folders found."
        return jsonify({"message": message, "status": "success"})
    except Exception as e:
        return jsonify({"message": f"Error: {str(e)}", "status": "error"})


# 7. List Files in Folder
@app.route('/list_files', methods=['POST'])
def list_files():
    folder = request.form.get('list-folder', '').strip()
    if not folder:
        return jsonify({"message": "Folder name is required!", "status": "error"})

    folder_path = BASE_DIR / folder
    if folder_path.exists() and folder_path.is_dir():
        try:
            files = [f.name for f in folder_path.iterdir() if f.is_file()]
            if files:
                message = f"Files in '{folder}':\n" + "\n".join(f"- {f}" for f in sorted(files))
            else:
                message = f"No files found in '{folder}'."
            return jsonify({"message": message, "status": "success"})
        except Exception as e:
            return jsonify({"message": f"Error: {str(e)}", "status": "error"})
    else:
        return jsonify({"message": f"Folder '{folder}' not found.", "status": "error"})


if __name__ == '__main__':
    app.run(debug=True)