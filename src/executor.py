"""
executor.py
------------
Executes actions returned by parser.py.
Handles OS-level tasks like file operations, app launching,
battery status, screenshots, and system utilities.
"""

import os
import psutil
import shutil
import subprocess
import webbrowser
import pyautogui
from datetime import datetime

def execute_action(action_dict):
    action = action_dict.get("action")
    args = action_dict.get("args", [])

    try:
        # --- FILE MANAGEMENT ---
        if action == "create_file":
            filename = args[0] if args else "newfile.txt"
            filename = filename.strip('"').strip("'")
            with open(filename, "w") as f:
                f.write("File created by Mini OS.")
            return f"File '{filename}' created successfully."

        elif action == "delete_file":
            filename = args[0] if args else None
            if filename and os.path.exists(filename):
                os.remove(filename)
                return f"File '{filename}' deleted."
            else:
                return f"File '{filename}' not found."

        elif action == "open_file":
            filename = args[0] if args else None
            if filename and os.path.exists(filename):
                try:
                    os.startfile(filename)
                    return f"Opened file '{filename}'."
                except Exception as e:
                    return f"Unable to open file: {e}"
            else:
                return f"File '{filename}' not found."

        elif action == "copy_file":
            src, dst = args
            shutil.copy(src, dst)
            return f"File copied from '{src}' to '{dst}'."

        elif action == "move_file":
            src, dst = args
            shutil.move(src, dst)
            return f"File moved from '{src}' to '{dst}'."

        elif action == "list_dir":
            files = os.listdir()
            return "Files in current directory:\n" + "\n".join(files)

        # --- DIRECTORY MANAGEMENT ---
        elif action == "cd":
            new_dir = args[0] if args else None
            if new_dir and os.path.exists(new_dir):
                os.chdir(new_dir)
                return f"Changed directory to {new_dir}"
            else:
                return "Directory not found."

        # --- PROCESS MANAGEMENT ---
        elif action == "list_processes":
            processes = [p.info['name'] for p in psutil.process_iter(['name'])]
            return "Active processes:\n" + "\n".join(processes[:10]) + "\n..."

        elif action == "kill_process":
            target = args[0] if args else None
            if not target:
                return "No process specified."
            for proc in psutil.process_iter(['name']):
                if target.lower() in proc.info['name'].lower():
                    proc.kill()
                    return f"Process '{proc.info['name']}' terminated."
            return f"Process '{target}' not found."

        elif action == "start_notepad":
            subprocess.Popen("notepad.exe")
            return "Notepad opened."

        elif action == "start_calculator":
            subprocess.Popen("calc.exe")
            return "Calculator opened."

        elif action == "close_notepad":
            os.system("taskkill /f /im notepad.exe >nul 2>&1")
            return "Notepad closed."

        elif action == "close_calculator":
            os.system("taskkill /f /im CalculatorApp.exe >nul 2>&1")
            return "Calculator closed."

        elif action == "start_process":
            prog = args[0] if args else None
            if prog:
                allowed_programs = ["calc.exe", "notepad.exe", "mspaint.exe"]
                if prog.lower() in allowed_programs:
                    os.system(prog)
                    return f"Started program: {prog}"
                else:
                    return "Unrecognized or unsafe program name."
            return "No program specified."

        # --- SYSTEM UTILITIES ---
        elif action == "take_screenshot":
            filename = f"screenshot_{datetime.now().strftime('%H%M%S')}.png"
            pyautogui.screenshot(filename)
            from src.tts import speak  # add at top of file
        # inside the action block
            speak("Screenshot taken successfully")
 
            return f"Screenshot saved as {filename}."

        elif action == "check_battery":
            battery = psutil.sensors_battery()
            if battery:
                percent = battery.percent
                plugged = "charging" if battery.power_plugged else "not charging"
                return f"Battery is at {percent}% and {plugged}."
            return "Battery information not available."

        elif action == "open_documents":
            documents_path = os.path.join(os.path.expanduser("~"), "Documents")
            if os.path.exists(documents_path):
                os.startfile(documents_path)
                return "Opening Documents folder."
            else:
                return "Documents folder not found."

        elif action == "open_google":
            webbrowser.open("https://www.google.com")
            return "Opening Google in your browser."

        elif action == "open_youtube":
            webbrowser.open("https://www.youtube.com")
            return "Opening YouTube."

        elif action == "stop_listening":
            return "Voice recognition stopped temporarily."

        # --- GENERAL / DATE / TIME ---
        elif action == "greet":
            return "Hello! How can I help you today?"

        elif action == "get_time":
            now = datetime.now().strftime("%I:%M %p")
            return f"Current time is {now}."

        elif action == "get_date":
            today = datetime.now().strftime("%A, %d %B %Y")
            return f"Today is {today}."

        elif action == "show_log":
            if os.path.exists("logs/activity_log.csv"):
                return "Displaying recent log entries."
            else:
                return "No log file found."

        elif action == "shutdown":
            return "Shutting down Mini OS. Goodbye!"

        # --- UNKNOWN / FALLBACK ---
        else:
            return "Command not recognized. Please try again."

    except Exception as e:
        return f"Error while executing command: {str(e)}"
