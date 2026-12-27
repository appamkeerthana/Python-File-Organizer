# File Organizer Using Python

## Project Overview
File Organizer is a Python-based application that automatically organizes files into separate folders based on their file extensions. It helps keep directories clean and makes file management easier.

## Features
- Automatically identifies file extensions.
- Creates folders based on file categories.
- Moves files into their respective folders.
- Supports PDF, TXT, JPG, PNG, PY and DOCX files.
- Moves unsupported file types into an Others folder.
- Ignores existing folders.
- Handles uppercase file extensions.
- Prevents errors when destination folders already exist.

## Technologies Used
- Python
- os module
- shutil module

## Project Structure

```text
File_Organizer/
│
├── file_organizer.py
├── requirements.txt
├── README.md
├── .gitignore
└── Test_Files/
    ├── PDFs/
    ├── Text Files/
    ├── Images/
    ├── Python Files/
    ├── Documents/
    └── Others/
```

## How to Run

1. Install Python 3.
2. Clone this repository.
3. Open the project folder in VS Code.
4. Run the following command:

```bash
python file_organizer.py
```

## How It Works

1. Reads files from the selected directory.
2. Identifies each file's extension.
3. Creates category folders automatically.
4. Selects the appropriate destination folder.
5. Moves files using the shutil module.
6. Moves unsupported files into the Others folder.

## Python Concepts Used
- Dictionaries
- Loops
- Conditional statements
- File handling
- Built-in modules
- Path manipulation

## Developer
Keerthana Appam
