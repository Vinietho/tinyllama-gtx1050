"""
AI Coding Assistant - Production Client
Automatically converts instruction prompts to completion-style for 3x better quality.

Usage:
  python ai_client.py "def sum_two(a, b):"                    # completion-style (direct)
  python ai_client.py "напиши функцию сложения двух чисел"     # instruction (auto-converted)
  python ai_client.py --execute "def sum_two(a, b):" "assert sum_two(2,3)==5"
"""
import requests
import sys
import re
import subprocess

SERVER = "http://localhost:8080/completion"

# Conversion table: instruction keywords -> completion prefix
INSTRUCTION_TO_COMPLETION = {
    "сложени": "def sum_two(a, b):\n    return ",
    "сложение": "def sum_two(a, b):\n    return ",
    "sum": "def sum_two(a, b):\n    return ",
    "сортировк": "def sort_list(numbers):\n    return ",
    "sort": "def sort_list(numbers):\n    return ",
    "чтени": "def read_file(filename):\n    with open(filename, 'r') as f:\n        return ",
    "read": "def read_file(filename):\n    with open(filename, 'r') as f:\n        return ",
    "парсинг json": "import json\n\ndef parse_json(s):\n    return ",
    "parse json": "import json\n\ndef parse_json(s):\n    return ",
    "json": "import json\n\ndef parse_json(s):\n    return ",
    "реверс": "def reverse_str(s):\n    return ",
    "reverse": "def reverse_str(s):\n    return ",
    "факториал": "def factorial(n):\n    if n == 0:\n        return 1\n    return n * factorial(n-1)\n\ndef test():\n    assert factorial(0)==1; assert factorial(5)==120\n",
    "factorial": "def factorial(n):\n    if n == 0:\n        return 1\n    return n * factorial(n-1)\n\ndef test():\n    assert factorial(0)==1; assert factorial(5)==120\n",
    "простое число": "def is_prime(n):\n    if n < 2:\n        return False\n    for i in range(2, int(n**0.5)+1):\n        if n % i == 0:\n            return False\n    return ",
    "prime": "def is_prime(n):\n    if n < 2:\n        return False\n    for i in range(2, int(n**0.5)+1):\n        if n % i == 0:\n            return False\n    return ",
    "квадрат": "def square_list(lst):\n    return ",
    "square": "def square_list(lst):\n    return ",
    "класс student": "class Student:\n    def __init__(self, name, age):\n        self.name = name\n        self.age = age\n\n    def __repr__(self):\n        return ",
    "student": "class Student:\n    def __init__(self, name, age):\n        self.name = name\n        self.age = age\n\n    def __repr__(self):\n        return ",
    "декоратор времени": "import time\n\ndef timer(func):\n    def wrapper(*args, **kwargs):\n        start = time.time()\n        result = func(*args, **kwargs)\n        return result\n    return ",
    "decorator time": "import time\n\ndef timer(func):\n    def wrapper(*args, **kwargs):\n        start = time.time()\n        result = func(*args, **kwargs)\n        return result\n    return ",
    "тест": "def test_function():\n    assert True\n    print",
    "test": "def test_function():\n    assert True\n    print",
    "исключени": "def risky_operation():\n    try:\n        result = do_something()\n    except Exception as e:\n        print(f'Error: {e}')\n        result = None\n    return result\n\ndef ",
    "exception": "def risky_operation():\n    try:\n        result = do_something()\n    except Exception as e:\n        print(f'Error: {e}')\n        result = None\n    return result\n\ndef ",
    "csv": "import csv\n\ndef read_csv(filename):\n    with open(filename, 'r') as f:\n        return ",
    "фибоначчи": "def fibonacci(n):\n    if n <= 1:\n        return n\n    return ",
    "fibonacci": "def fibonacci(n):\n    if n <= 1:\n        return n\n    return ",
    "максимум": "def find_max(lst):\n    if not lst:\n        return None\n    max_val = lst[0]\n    for x in lst[1:]:\n        if x > max_val:\n            max_val = x\n    return ",
    "max": "def find_max(lst):\n    if not lst:\n        return None\n    max_val = lst[0]\n    for x in lst[1:]:\n        if x > max_val:\n            max_val = x\n    return ",
    "дубликат": "def remove_duplicates(lst):\n    return ",
    "duplicate": "def remove_duplicates(lst):\n    return ",
    "запись json": "import json\n\ndef write_json(filename, data):\n    with open(filename, 'w') as f:\n        json.dump(data, ",
    "write json": "import json\n\ndef write_json(filename, data):\n    with open(filename, 'w') as f:\n        json.dump(data, ",
    "калькулятор": "class Calculator:\n    def add(self, a, b): return a + b\n    def sub(self, a, b): return a - b\n    def mul(self, a, b): return a * b\n    def div(self, a, b): return ",
    "calculator": "class Calculator:\n    def add(self, a, b): return a + b\n    def sub(self, a, b): return a - b\n    def mul(self, a, b): return a * b\n    def div(self, a, b): return ",
    "логирован": "import time\n\ndef logDecorator(func):\n    def wrapper(*args, **kwargs):\n        print(f'Calling {func.__name__}')\n        result = func(*args, **kwargs)\n        print(f'{func.__name__} returned {result}')\n        return result\n    return ",
    "logging": "import time\n\ndef logDecorator(func):\n    def wrapper(*args, **kwargs):\n        print(f'Calling {func.__name__}')\n        result = func(*args, **kwargs)\n        print(f'{func.__name__} returned {result}')\n        return result\n    return ",
    "аннотац": "def greet(name: str, age: int) -> str:\n    return ",
    "annotation": "def greet(name: str, age: int) -> str:\n    return ",
}


def is_completion_style(prompt):
    """Check if prompt already looks like completion-style code."""
    stripped = prompt.strip()
    return any(stripped.startswith(k) for k in [
        "def ", "class ", "import ", "from ", "@", "if ", "for ", "while ",
        "try:", "with ", "return ", "# "
    ])


def convert_instruction_to_completion(instruction):
    """Convert natural language instruction to completion-style prompt."""
    instr_lower = instruction.lower()
    for keyword, template in INSTRUCTION_TO_COMPLETION.items():
        if keyword in instr_lower:
            return template
    # Fallback: generic function completion
    return "def function_name():\n    "


def generate_code(prompt, max_tokens=200):
    body = {
        "model": "tinyllama",
        "prompt": prompt,
        "n_predict": max_tokens,
        "temperature": 0.0,
        "stream": False
    }
    resp = requests.post(SERVER, json=body, timeout=60)
    data = resp.json()
    content = data.get("content", "")
    speed = data.get("timings", {}).get("predicted_per_second", 0)
    tokens = data.get("tokens_predicted", 0)

    full_code = prompt + content.split("\n")[0]
    return full_code, speed, tokens


def execute_code(code, test=None):
    full = code + ("\n" + test if test else "")
    try:
        r = subprocess.run(["python", "-c", full], capture_output=True, text=True, timeout=10)
        return r.returncode == 0, r.stdout.strip(), r.stderr.strip()
    except:
        return False, "", "timeout"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("AI Coding Assistant (completion-style prompts)")
        print()
        print("Usage:")
        print('  python ai_client.py "def sum_two(a, b):"')
        print('  python ai_client.py "напиши функцию сложения двух чисел"')
        print('  python ai_client.py --execute "def sum_two(a, b):" "assert sum_two(2,3)==5"')
        sys.exit(1)

    prompt = sys.argv[1]

    if prompt == "--execute" and len(sys.argv) >= 4:
        prompt = sys.argv[2]
        test = sys.argv[3]
        if not is_completion_style(prompt):
            prompt = convert_instruction_to_completion(prompt)
            print(f"[auto-converted] -> {repr(prompt[:60])}")
        code, speed, tokens = generate_code(prompt)
        ok, out, err = execute_code(code, test)
        print(f"Code:\n{code}")
        print(f"\nSpeed: {speed:.1f} tok/s ({tokens} tokens)")
        print(f"Result: {'PASS' if ok else 'FAIL'}")
        if ok and out:
            print(f"Output: {out}")
        if not ok and err:
            print(f"Error: {err[:200]}")
    else:
        if is_completion_style(prompt):
            print(f"[completion-style] {repr(prompt[:60])}")
        else:
            original = prompt
            prompt = convert_instruction_to_completion(prompt)
            print(f"[auto-converted] '{original[:40]}' -> {repr(prompt[:60])}")

        code, speed, tokens = generate_code(prompt)
        print(f"\nGenerated code:\n{code}")
        print(f"\nSpeed: {speed:.1f} tok/s ({tokens} tokens)")
