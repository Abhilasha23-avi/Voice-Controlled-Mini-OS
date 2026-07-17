"""
parser.py
---------
Interprets recognized speech text into executable command structures.
Handles filenames like 'demo dot txt' → 'demo.txt' for voice input.
"""

import re

CONFIRM_DELETE_PHRASE = "confirm delete"


def normalize_filename(text):
    """
    Converts common voice-spoken punctuation into actual characters.
    Example: 'demo dot txt' -> 'demo.txt'
    """
    text = text.lower().strip()
    text = text.replace(" dot ", ".")
    text = text.replace(" space ", " ")
    text = text.replace(" underscore ", "_")
    text = text.replace(" dash ", "-")
    text = re.sub(r"\s+", " ", text)  # remove multiple spaces
    return text


def parse_command(text):
    """
    Takes recognized speech text and returns a dictionary:
    {'action': 'create_file', 'args': ['test.txt']}
    Returns {'action': 'unknown', 'args': []} if no match is found.
    """

    if not text:
        return {"action": "unknown", "args": []}

    t = text.lower().strip()
    t = normalize_filename(t)

    # Remove filler words for better parsing
    for filler in ["please", "can you", "could you", "will you", "hey", "ok", "now"]:
        t = t.replace(filler, "").strip()

    # --- FILE COMMANDS ---
    if "create file" in t:
        filename = t.replace("create file", "").strip()
        filename = normalize_filename(filename)
        return {"action": "create_file", "args": [filename]}

    if "delete file" in t:
        filename = t.replace("delete file", "").strip()
        filename = normalize_filename(filename)
        return {"action": "delete_file", "args": [filename]}

    if CONFIRM_DELETE_PHRASE in t:
        after = t.split(CONFIRM_DELETE_PHRASE, 1)[1].strip()
        after = normalize_filename(after)
        return {"action": "confirm_delete", "args": [after]}

    if "open file" in t:
        filename = t.replace("open file", "").strip()
        filename = normalize_filename(filename)
        return {"action": "open_file", "args": [filename]}

    if m := re.match(r"copy (file )?(?P<src>.+) to (?P<dst>.+)", t):
        src = normalize_filename(m.group("src").strip())
        dst = normalize_filename(m.group("dst").strip())
        return {"action": "copy_file", "args": [src, dst]}

    if m := re.match(r"move (file )?(?P<src>.+) to (?P<dst>.+)", t):
        src = normalize_filename(m.group("src").strip())
        dst = normalize_filename(m.group("dst").strip())
        return {"action": "move_file", "args": [src, dst]}

    # --- DIRECTORY COMMANDS ---
    if any(phrase in t for phrase in ["list files", "show files", "list directory", "list dir"]):
        return {"action": "list_dir", "args": []}

    if "change directory" in t or "go to" in t:
        parts = t.split()
        if len(parts) > 2:
            return {"action": "cd", "args": [parts[-1]]}

    # --- PROCESS COMMANDS ---
    if any(phrase in t for phrase in ["list processes", "show processes"]):
        return {"action": "list_processes", "args": []}

    if m := re.match(r"kill process (?P<target>.+)", t):
        return {"action": "kill_process", "args": [m.group("target").strip()]}

    if "start notepad" in t or "open notepad" in t:
        return {"action": "start_notepad", "args": []}

    if "start calculator" in t or "open calculator" in t:
        return {"action": "start_calculator", "args": []}

    if "close calculator" in t or "stop calculator" in t:
        return {"action": "close_calculator", "args": []}

    if "close notepad" in t or "stop notepad" in t:
        return {"action": "close_notepad", "args": []}

    # --- SYSTEM & INTERNET COMMANDS ---
    if "open google" in t or "open chrome" in t:
        return {"action": "open_google", "args": []}

    if "open youtube" in t:
        return {"action": "open_youtube", "args": []}

    if "check battery" in t or "battery status" in t:
        return {"action": "check_battery", "args": []}

    if "open documents" in t or "open documents folder" in t:
        return {"action": "open_documents", "args": []}

    # --- SCREENSHOT COMMAND ---
    if "take screenshot" in t or "capture screen" in t or "screenshot" in t:
        return {"action": "take_screenshot", "args": []}

    # --- VOICE CONTROL COMMANDS ---
    if "stop" in t or "cancel" in t:
        return {"action": "stop_listening", "args": []}

    # --- SHUTDOWN COMMAND ---
    if any(phrase in t for phrase in ["shutdown mini os", "exit", "goodbye", "close program"]):
        return {"action": "shutdown", "args": []}

    # --- GENERAL PURPOSE COMMANDS ---
    if "hello" in t or "hi" in t:
        return {"action": "greet", "args": []}

    if "what time" in t or "time now" in t:
        return {"action": "get_time", "args": []}

    if "what date" in t or "date today" in t:
        return {"action": "get_date", "args": []}

    if "show my log" in t or "activity log" in t:
        return {"action": "show_log", "args": []}

    # --- FUZZY FALLBACK ---
    verbs = {
        "create_file": ["create", "make", "new"],
        "delete_file": ["delete", "remove", "erase"],
        "open_file": ["open", "view", "read"],
        "list_dir": ["list", "show", "display"],
        "list_processes": ["process", "tasks"],
    }

    words = t.split()
    for action, keywords in verbs.items():
        for kw in keywords:
            if kw in words:
                return {"action": action, "args": []}

    return {"action": "unknown", "args": []}
