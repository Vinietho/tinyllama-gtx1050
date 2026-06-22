import sqlite3
import hashlib

def init_memory():
    conn = sqlite3.connect('C:\\Users\\vinie\\llama-cpp\\memory.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS memory (
            task_hash TEXT PRIMARY KEY,
            task TEXT,
            code TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    examples = [
        ('сумма двух чисел', 'def sum_numbers(a, b):\n    return a + b'),
        ('сортировка списка', 'def sort_list(lst):\n    return sorted(lst)'),
        ('чтение файла', 'def read_file(path):\n    with open(path, "r") as f:\n        return f.read()'),
        ('запись в файл', 'def write_file(path, content):\n    with open(path, "w") as f:\n        f.write(content)'),
        ('парсинг JSON', 'def parse_json(data):\n    import json\n    return json.loads(data)'),
        ('реверс строки', 'def reverse_string(s):\n    return s[::-1]'),
        ('факториал', 'def factorial(n):\n    if n == 0:\n        return 1\n    return n * factorial(n-1)'),
        ('фибоначчи', 'def fibonacci(n):\n    if n <= 1:\n        return n\n    return fibonacci(n-1) + fibonacci(n-2)'),
        ('проверка на простое число', 'def is_prime(n):\n    if n < 2:\n        return False\n    for i in range(2, int(n**0.5)+1):\n        if n % i == 0:\n            return False\n    return True'),
        ('квадраты чисел', 'def square_list(lst):\n    return [x**2 for x in lst]'),
    ]

    for task, code in examples:
        task_hash = hashlib.md5(task.encode()).hexdigest()[:16]
        cursor.execute('''
            INSERT OR IGNORE INTO memory (task_hash, task, code)
            VALUES (?, ?, ?)
        ''', (task_hash, task, code))

    conn.commit()
    conn.close()
    print("Memory database created. 10 examples added.")

def search_memory(query):
    conn = sqlite3.connect('C:\\Users\\vinie\\llama-cpp\\memory.db')
    cursor = conn.cursor()
    cursor.execute('SELECT task, code FROM memory WHERE task LIKE ?', (f'%{query}%',))
    results = cursor.fetchall()
    conn.close()
    return results

def get_memory():
    conn = sqlite3.connect('C:\\Users\\vinie\\llama-cpp\\memory.db')
    cursor = conn.cursor()
    cursor.execute('SELECT task, code FROM memory')
    results = cursor.fetchall()
    conn.close()
    return results

if __name__ == '__main__':
    init_memory()
    print("\nAll entries:")
    for task, code in get_memory():
        print(f"  {task}: {code[:50]}...")
