from executor import execute_action

tests = [
    {"action": "create_file", "args": ["demo.txt"]},
    {"action": "list_dir", "args": []},
    {"action": "open_file", "args": ["demo.txt"]},
    {"action": "copy_file", "args": ["demo.txt", "copy_demo.txt"]},
    {"action": "move_file", "args": ["copy_demo.txt", "moved_demo.txt"]},
    {"action": "delete_file", "args": ["demo.txt"]},
    {"action": "list_processes", "args": []},
    {"action": "start_process", "args": ["notepad"]},
    {"action": "kill_process", "args": ["notepad"]},
]

for t in tests:
    print(execute_action(t))
