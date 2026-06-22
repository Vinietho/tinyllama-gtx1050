def detect_task_type(task: str) -> str:
    task_lower = task.lower()
    if "class" in task_lower or "класс" in task_lower:
        return "class"
    elif "test" in task_lower or "тест" in task_lower or "unittest" in task_lower:
        return "test"
    elif "decorator" in task_lower or "декоратор" in task_lower:
        return "decorator"
    elif "json" in task_lower or "парс" in task_lower:
        return "parsing"
    elif "exception" in task_lower or "ошибк" in task_lower or "try" in task_lower or "except" in task_lower:
        return "exception"
    elif "csv" in task_lower:
        return "csv"
    elif "class" in task_lower:
        return "class"
    else:
        return "function"

def get_prompt_template(task_type: str) -> str:
    templates = {
        "function": "def function_name():\n    ",
        "class": "class ClassName:\n    def __init__(self, param):\n        self.param = param\n\n    def method(self):\n        ",
        "test": "import unittest\n\nclass TestClass(unittest.TestCase):\n    def test_function(self):\n        self.assertEqual(",
        "decorator": "import time\n\ndef decorator(func):\n    def wrapper(*args, **kwargs):\n        start = time.time()\n        result = func(*args, **kwargs)\n        return result\n    return wrapper\n\n@decorator\ndef function_name():\n    ",
        "parsing": "import json\n\ndef parse_data(data):\n    return json.loads(data)\n\n",
        "exception": "def risky_function():\n    try:\n        result = operation()\n    except Exception as e:\n        print(f'Error: {e}')\n        result = None\n    return result\n\n",
        "csv": "import csv\n\ndef read_csv(filename):\n    with open(filename, 'r') as f:\n        return list(csv.DictReader(f))\n\n"
    }
    return templates.get(task_type, "def function_name():\n    ")

if __name__ == '__main__':
    tests = [
        "создай класс для студентов",
        "напиши тест для функции",
        "создай декоратор для логирования",
        "напиши парсинг JSON",
        "обработай ошибки в коде",
        "напиши функцию сложения",
    ]
    for t in tests:
        result = detect_task_type(t)
        print(f"  '{t}' -> {result}")
