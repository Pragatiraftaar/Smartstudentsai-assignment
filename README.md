📁 Smart File Organizer – Command Line Utility
1. Problem Statement

On my system, folders like Downloads or project folders often become messy over time.
Images, PDFs, resumes, screenshots, and other files get mixed together, which makes it difficult to quickly find what I need.

Manually creating folders and sorting files every time is:

Time-consuming

Repetitive

Easy to forget

I wanted a simple tool that could automatically organize files for me instead of doing it manually.

2. What This Program Does

This is a command-line utility written in Python that automatically organizes files inside a given folder.

When I provide a folder path, the program:

Looks at every file in that folder

Checks the file extension (for example .jpg, .pdf, .mp3)

Creates folders like Images, Documents, Music, etc.

Moves each file into the appropriate folder

Places unknown file types into an Others folder

Avoids moving folders and the script file itself

After running the program, the folder becomes clean and well-structured.

3. How to Run the Program (Step-by-Step)
Prerequisites

Python 3 installed on the system

Terminal or VS Code installed

Step 1: Open Terminal

You can use:

Command Prompt / PowerShell
OR

VS Code integrated terminal

Step 2: Go to the Folder Where the Script Exists
cd D:\Downloads\a_smartstudents


(Change the path if your file is in a different location.)

Step 3: Run the Program
python file_organizer.py <folder_path>

Example:
python file_organizer.py D:\Downloads\a_smartstudents

Step 4: View the Result

The program prints messages in the terminal showing which files were moved and where.

4. Sample Output
✅ Moved Dog.jpg → Images
✅ Moved rs aggrwal.pdf → Documents
✅ Moved videofile.pdf → Videos



If the folder does not contain any files to organize:

ℹ️ No files to organize.

5. How the Program Works (In Simple Terms)

The program reads the folder path provided in the command line

It checks if the folder exists

It scans all items inside the folder

For each item:

If it is a file, it checks its extension

If it is a folder, it skips it

Based on the extension, the file is moved to the correct category folder

If the extension does not match any category, the file goes to the Others folder

The script itself is excluded so it does not move accidentally

6. Design Decisions and Reasoning

Used Python standard libraries only
This keeps the program lightweight and easy to run on any system

Dictionary-based file type mapping
Makes it easy to add new file categories in the future

Command-line interface
Allows the program to work on any folder without modifying the code

Safety checks included
Handles invalid paths and avoids moving the script file itself

Clear terminal messages
Helps understand exactly what the program is doing

7. Assumptions

File type is identified based on file extension

User provides a valid folder path

Only files are organized, not subfolders

8. Conclusion

This project solves a real problem I face regularly.
It reduces manual effort, keeps folders clean, and improves file management using a simple and efficient command-line approach.
