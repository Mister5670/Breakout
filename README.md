# Призма-отбой

Версия с платформой и мячом. Требуются Windows, Python 3.12 (64 бит) и Pygame 2.6.1.
В PowerShell из папки с `main.py`:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

Передвиньте платформу стрелками или A / D и нажмите пробел. Удар краем платформы сильнее отклоняет мяч. После промаха можно подать снова. Esc или крестик закрывает окно.
Тесты: `.\.venv\Scripts\python.exe -m unittest discover -v`.
