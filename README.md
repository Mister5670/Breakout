# Призма-отбой

Учебный Breakout на Python 3.12 и Pygame. Первая версия рисует рамку и платформу.
Из корневой папки в PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

Держите ← / → или A / D. Платформа останавливается у внутренних краёв рамки.
Esc или крестик закрывает окно. Проверка: `.\.venv\Scripts\python.exe -m unittest discover -v`.
