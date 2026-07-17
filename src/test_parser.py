from parser import parse_command

tests = [
    "create file demo.txt",
    "create file demo dot txt",          # voice input test
    "delete file report.txt",
    "delete file report dot txt",        # voice input test
    "confirm delete report.txt",
    "open file notes.txt",
    "open file notes dot txt",           # voice input test
    "copy file a.txt to b.txt",
    "copy file a dot txt to b dot txt",  # voice input test
    "move file sample.txt to backup.txt",
    "move file sample dot txt to backup dot txt", # voice input test
    "list files",
    "list processes",
    "kill process chrome",
    "start notepad",
    "shutdown mini os",
    "hello",                             # new general command
    "what time is it",                    # new general command
    "take screenshot",                    # new general command
]

for t in tests:
    result = parse_command(t)
    print(f"{t} → {result}")

