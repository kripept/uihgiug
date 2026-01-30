import tkinter as tk
from tkinter import messagebox, ttk
import serial
import time
import sys

class MiamiStyleController:
    def __init__(self, port="COM3"):
        self.port = port
        self.serial_conn = None
        self.connect()
    
    def connect(self):
        try:
            self.serial_conn = serial.Serial(
                port=self.port,
                baudrate=9600,
                timeout=1
            )
            time.sleep(2)
            print(f"✓ Подключено к {self.port}")
            return True
        except:
            print("✗ Эмуляция: Arduino не найдена")
            return False
    
    def send_command(self, pin, value):
        if self.serial_conn and self.serial_conn.is_open:
            command = f"{pin}:{value}\n"
            self.serial_conn.write(command.encode())
            return True
        return False
    
    def close(self):
        if self.serial_conn and self.serial_conn.is_open:
            self.serial_conn.close()

# Подключение
try:
    arduino = MiamiStyleController("COM3")
except:
    arduino = None

# Неоновые цвета в стиле Hotline Miami
COLORS = {
    "bg": "#0a0a14",  # Темный фон
    "accent": "#ff0055",  # Неоново-розовый
    "blue": "#00ffff",  # Неоново-голубой
    "red": "#ff3366",  # Неоново-красный
    "green": "#39ff14",  # Неоново-зеленый
    "yellow": "#ffff00",  # Неоново-желтый
    "purple": "#9d00ff",  # Неоново-фиолетовый
    "text": "#ffffff",  # Белый текст
    "dark_bg": "#050510",  # Очень темный фон
    "panel": "#1a1a2e",  # Панели
    "border": "#ff0055"  # Розовая граница
}

# Глобальные переменные для виджетов
blueBtn = None
redBtn = None
LEDtime = None
LEDbright = None

# Функции управления LED
def blueLED():
    try:
        delay = float(LEDtime.get())
        brightness = int(float(LEDbright.get()) * 2.55)
        
        blueBtn.config(state=tk.DISABLED)
        
        # Анимация нажатия
        blueBtn.config(bg="#0055ff", fg="white")
        win.after(100, lambda: blueBtn.config(bg=COLORS["blue"], fg=COLORS["bg"]))
        
        if arduino and arduino.serial_conn:
            arduino.send_command(3, brightness)
            win.after(int(delay * 1000), lambda: turn_off_blue())
        else:
            print(f"💎 СИНИЙ светодиод: {brightness} ({delay}с)")
            win.after(int(delay * 1000), lambda: turn_off_blue())
            
    except Exception as e:
        messagebox.showerror("ОШИБКА", f"Ошибка: {str(e)}")
        blueBtn.config(state=tk.ACTIVE)

def turn_off_blue():
    if arduino and arduino.serial_conn:
        arduino.send_command(3, 0)
    else:
        print("💎 СИНИЙ выключен")
    blueBtn.config(state=tk.ACTIVE)

def redLED():
    try:
        delay = float(LEDtime.get())
        brightness = int(float(LEDbright.get()) * 2.55)
        
        redBtn.config(state=tk.DISABLED)
        
        # Анимация нажатия
        redBtn.config(bg="#990033", fg="white")
        win.after(100, lambda: redBtn.config(bg=COLORS["red"], fg=COLORS["bg"]))
        
        if arduino and arduino.serial_conn:
            arduino.send_command(5, brightness)
            win.after(int(delay * 1000), lambda: turn_off_red())
        else:
            print(f"❤ КРАСНЫЙ светодиод: {brightness} ({delay}с)")
            win.after(int(delay * 1000), lambda: turn_off_red())
            
    except Exception as e:
        messagebox.showerror("ОШИБКА", f"Ошибка: {str(e)}")
        redBtn.config(state=tk.ACTIVE)

def turn_off_red():
    if arduino and arduino.serial_conn:
        arduino.send_command(5, 0)
    else:
        print("❤ КРАСНЫЙ выключен")
    redBtn.config(state=tk.ACTIVE)

def aboutMsg():
    messagebox.showinfo(
        "MIAMI КОНТРОЛЛЕР v1.0",
        "НЕОНОВАЯ СИСТЕМА УПРАВЛЕНИЯ СВЕТОДИОДАМИ\n\n"
        "╔══════════════════════════════╗\n"
        "║   СТИЛЬ HOTLINE MIAMI        ║\n"
        "║   КОНТРОЛЛЕР ARDUINO         ║\n"
        "╚══════════════════════════════╝\n\n"
        "ФУНКЦИИ:\n"
        "• Управление синим и красным светодиодами\n"
        "• Регулировка яркости и времени\n"
        "• Стиль Synthwave 80-х\n"
        "• Поддержка Arduino через COM-порт\n\n"
        "ИНСТРУКЦИЯ:\n"
        "1. Установите яркость\n"
        "2. Установите время\n"
        "3. Нажмите кнопку светодиода\n"
        "4. Светодиод включится на заданное время\n\n"
        "Для работы с Arduino загрузите скетч\n"
        "из файла arduino_sketch.ino"
    )

def test_all():
    # Тестовая последовательность
    print("⚡ ЗАПУСК ТЕСТОВОЙ ПОСЛЕДОВАТЕЛЬНОСТИ ⚡")
    testBtn.config(state=tk.DISABLED)
    
    def sequence():
        blueLED()
        win.after(1500, redLED)
        win.after(3000, lambda: testBtn.config(state=tk.ACTIVE))
    
    sequence()

def on_closing():
    if arduino:
        arduino.close()
    win.destroy()

# Функция для обновления фоновой сетки
def update_canvas_grid(event=None):
    canvas.delete("grid")
    width = win.winfo_width()
    height = win.winfo_height()
    
    # Вертикальные линии
    for i in range(0, width, 40):
        canvas.create_line(i, 0, i, height, 
                          fill=COLORS["accent"], 
                          width=1, 
                          dash=(5, 10),
                          tags="grid")
    
    # Горизонтальные линии
    for i in range(0, height, 40):
        canvas.create_line(0, i, width, i, 
                          fill=COLORS["accent"], 
                          width=1, 
                          dash=(5, 10),
                          tags="grid")

# Создание окна
win = tk.Tk()
win.title("MIAMI КОНТРОЛЛЕР СВЕТОДИОДОВ • 1989")
win.geometry("600x500")
win.configure(bg=COLORS["bg"])

# Разрешаем изменение размера
win.resizable(True, True)

# Стиль для виджетов
style = ttk.Style()
style.theme_use('clam')

# Кастомный холст для эффектов
canvas = tk.Canvas(win, bg=COLORS["bg"], highlightthickness=0)
canvas.place(relx=0, rely=0, relwidth=1, relheight=1)

# Создаем начальную сетку
update_canvas_grid()

# Привязываем обновление сетки к изменению размера окна
win.bind("<Configure>", update_canvas_grid)

# Главный фрейм с прокруткой
main_frame = tk.Frame(win, bg=COLORS["bg"])
main_frame.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.9, relheight=0.9)

# Заголовок с эффектом
title_label = tk.Label(
    main_frame,
    text="╔══════════════════════════════════════════════╗\n"
         "║   M I A M I   К О Н Т Р О Л Л Е Р   С В Е Т О Д И О Д О В   ║\n"
         "╚══════════════════════════════════════════════╝",
    font=("Courier New", 14, "bold"),
    fg=COLORS["accent"],
    bg=COLORS["bg"],
    justify="center"
)
title_label.pack(pady=20)

# Панель управления
control_frame = tk.Frame(main_frame, bg=COLORS["panel"], bd=2, relief="ridge", 
                         highlightbackground=COLORS["border"], highlightthickness=2)
control_frame.pack(pady=10, padx=20, fill="both", expand=True)

# Панель настроек
settings_frame = tk.Frame(control_frame, bg=COLORS["panel"])
settings_frame.pack(pady=15, padx=20, fill="x")

# Ползунок времени
time_frame = tk.Frame(settings_frame, bg=COLORS["panel"])
time_frame.pack(pady=10, fill="x")

tk.Label(
    time_frame,
    text="⏱ ВРЕМЯ (секунды):",
    font=("Courier New", 11, "bold"),
    fg=COLORS["yellow"],
    bg=COLORS["panel"]
).pack(side=tk.LEFT, padx=(0, 10))

LEDtime = tk.Entry(
    time_frame,
    width=12,
    font=("Courier New", 11, "bold"),
    bg=COLORS["dark_bg"],
    fg=COLORS["green"],
    insertbackground=COLORS["green"],
    relief="flat",
    justify="center"
)
LEDtime.insert(0, "1.5")
LEDtime.pack(side=tk.LEFT, padx=(0, 20))

tk.Label(
    time_frame,
    text="☀ ЯРКОСТЬ (%):",
    font=("Courier New", 11, "bold"),
    fg=COLORS["yellow"],
    bg=COLORS["panel"]
).pack(side=tk.LEFT, padx=(0, 10))

# Ползунок яркости с метками
bright_scale_frame = tk.Frame(time_frame, bg=COLORS["panel"])
bright_scale_frame.pack(side=tk.LEFT, fill="x", expand=True)

LEDbright = tk.Scale(
    bright_scale_frame,
    from_=0,
    to=100,
    orient=tk.HORIZONTAL,
    length=200,
    bg=COLORS["panel"],
    fg=COLORS["text"],
    troughcolor=COLORS["purple"],
    highlightthickness=0,
    sliderrelief="flat",
    sliderlength=20,
    activebackground=COLORS["accent"]
)
LEDbright.set(75)
LEDbright.pack(fill="x", expand=True)

# Метки для ползунка
labels_frame = tk.Frame(bright_scale_frame, bg=COLORS["panel"])
labels_frame.pack(fill="x")

tk.Label(labels_frame, text="0", fg=COLORS["text"], bg=COLORS["panel"], 
         font=("Courier New", 8)).pack(side=tk.LEFT)
tk.Label(labels_frame, text="25", fg=COLORS["text"], bg=COLORS["panel"], 
         font=("Courier New", 8)).pack(side=tk.LEFT, padx=(40, 0))
tk.Label(labels_frame, text="50", fg=COLORS["text"], bg=COLORS["panel"], 
         font=("Courier New", 8)).pack(side=tk.LEFT, padx=(40, 0))
tk.Label(labels_frame, text="75", fg=COLORS["text"], bg=COLORS["panel"], 
         font=("Courier New", 8)).pack(side=tk.LEFT, padx=(40, 0))
tk.Label(labels_frame, text="100", fg=COLORS["text"], bg=COLORS["panel"], 
         font=("Courier New", 8)).pack(side=tk.RIGHT)

# Кнопки управления светодиодами
leds_frame = tk.Frame(control_frame, bg=COLORS["panel"])
leds_frame.pack(pady=20, fill="both", expand=True)

# Фрейм для синего светодиода
blue_frame = tk.Frame(leds_frame, bg=COLORS["panel"])
blue_frame.pack(side=tk.LEFT, padx=20, fill="both", expand=True)

tk.Label(
    blue_frame,
    text="💎 СИНИЙ СВЕТОДИОД",
    font=("Courier New", 12, "bold"),
    fg=COLORS["blue"],
    bg=COLORS["panel"]
).pack(pady=(0, 10))

blueBtn = tk.Button(
    blue_frame,
    text="ВКЛЮЧИТЬ",
    font=("Courier New", 11, "bold"),
    bg=COLORS["bg"],
    fg=COLORS["blue"],
    activebackground=COLORS["blue"],
    activeforeground=COLORS["bg"],
    relief="raised",
    bd=3,
    padx=30,
    pady=15,
    command=blueLED
)
blueBtn.pack(fill="x", pady=5)

# Индикатор для синего
blue_indicator = tk.Label(
    blue_frame,
    text="●",
    font=("Arial", 24),
    fg=COLORS["bg"],
    bg=COLORS["bg"]
)
blue_indicator.pack(pady=10)

# Фрейм для красного светодиода
red_frame = tk.Frame(leds_frame, bg=COLORS["panel"])
red_frame.pack(side=tk.RIGHT, padx=20, fill="both", expand=True)

tk.Label(
    red_frame,
    text="❤ КРАСНЫЙ СВЕТОДИОД",
    font=("Courier New", 12, "bold"),
    fg=COLORS["red"],
    bg=COLORS["panel"]
).pack(pady=(0, 10))

redBtn = tk.Button(
    red_frame,
    text="ВКЛЮЧИТЬ",
    font=("Courier New", 11, "bold"),
    bg=COLORS["bg"],
    fg=COLORS["red"],
    activebackground=COLORS["red"],
    activeforeground=COLORS["bg"],
    relief="raised",
    bd=3,
    padx=30,
    pady=15,
    command=redLED
)
redBtn.pack(fill="x", pady=5)

# Индикатор для красного
red_indicator = tk.Label(
    red_frame,
    text="●",
    font=("Arial", 24),
    fg=COLORS["bg"],
    bg=COLORS["bg"]
)
red_indicator.pack(pady=10)

# Фрейм для тестовой кнопки по центру
center_frame = tk.Frame(leds_frame, bg=COLORS["panel"])
center_frame.pack(side=tk.LEFT, fill="both", expand=True, padx=20)

testBtn = tk.Button(
    center_frame,
    text="⚡ ТЕСТ ВСЕХ СВЕТОДИОДОВ",
    font=("Courier New", 10, "bold"),
    bg=COLORS["bg"],
    fg=COLORS["green"],
    activebackground=COLORS["green"],
    activeforeground=COLORS["bg"],
    relief="raised",
    bd=2,
    padx=20,
    pady=10,
    command=test_all
)
testBtn.pack(pady=(40, 0))

# Нижняя панель с кнопками
bottom_frame = tk.Frame(control_frame, bg=COLORS["panel"])
bottom_frame.pack(pady=15, fill="x")

# Левая часть нижней панели
left_bottom = tk.Frame(bottom_frame, bg=COLORS["panel"])
left_bottom.pack(side=tk.LEFT, padx=20)

aboutBtn = tk.Button(
    left_bottom,
    text="📘 СПРАВКА",
    font=("Courier New", 10, "bold"),
    bg=COLORS["bg"],
    fg=COLORS["accent"],
    relief="flat",
    padx=15,
    pady=8,
    command=aboutMsg
)
aboutBtn.pack(side=tk.LEFT, padx=5)

# Правая часть нижней панели
right_bottom = tk.Frame(bottom_frame, bg=COLORS["panel"])
right_bottom.pack(side=tk.RIGHT, padx=20)

quitBtn = tk.Button(
    right_bottom,
    text="❌ ВЫХОД",
    font=("Courier New", 10, "bold"),
    bg=COLORS["bg"],
    fg=COLORS["red"],
    relief="flat",
    padx=15,
    pady=8,
    command=on_closing
)
quitBtn.pack(side=tk.RIGHT, padx=5)

# Статус бар в самом низу окна
status_frame = tk.Frame(win, bg=COLORS["dark_bg"], height=30)
status_frame.pack(side=tk.BOTTOM, fill="x")

# Текст статуса
status_text = "✓ ARDUINO ПОДКЛЮЧЕНА" if arduino and arduino.serial_conn else "⚠ РЕЖИМ ЭМУЛЯЦИИ"
status_color = COLORS["green"] if arduino and arduino.serial_conn else COLORS["yellow"]

status_label = tk.Label(
    status_frame,
    text=f"[ {status_text} ] • ПОРТ: COM3 • ГОТОВ",
    font=("Courier New", 9),
    fg=status_color,
    bg=COLORS["dark_bg"]
)
status_label.pack(pady=5)

# Индикатор изменения размера
size_label = tk.Label(
    status_frame,
    text="Размер окна можно изменять",
    font=("Courier New", 8),
    fg=COLORS["purple"],
    bg=COLORS["dark_bg"]
)
size_label.pack(side=tk.RIGHT, padx=10)

# Функции для анимации индикаторов
def animate_blue():
    blue_indicator.config(fg=COLORS["blue"])
    win.after(500, lambda: blue_indicator.config(fg=COLORS["bg"]))

def animate_red():
    red_indicator.config(fg=COLORS["red"])
    win.after(500, lambda: red_indicator.config(fg=COLORS["bg"]))

# Обновляем функции для анимации индикаторов
original_blueLED = blueLED
original_redLED = redLED

def blueLED_with_animation():
    animate_blue()
    original_blueLED()

def redLED_with_animation():
    animate_red()
    original_redLED()

blueBtn.config(command=blueLED_with_animation)
redBtn.config(command=redLED_with_animation)

# Декоративный элемент
decor_label = tk.Label(
    win,
    text="♫ СИНТВЕЙВ 80-х ♪",
    font=("Courier New", 8),
    fg=COLORS["purple"],
    bg=COLORS["bg"]
)
decor_label.place(relx=0.02, rely=0.98, anchor="sw")

# Версия
version_label = tk.Label(
    win,
    text="v1.0",
    font=("Courier New", 8),
    fg=COLORS["accent"],
    bg=COLORS["bg"]
)
version_label.place(relx=0.98, rely=0.98, anchor="se")

win.protocol("WM_DELETE_WINDOW", on_closing)

# Запуск
if __name__ == "__main__":
    print("=" * 60)
    print("MIAMI КОНТРОЛЛЕР СВЕТОДИОДОВ - ИНИЦИАЛИЗАЦИЯ")
    print("РЕЖИМ SYNTHWAVE: АКТИВИРОВАН")
    print("ОКНО ИЗМЕНЯЕМОГО РАЗМЕРА: ВКЛЮЧЕНО")
    print("=" * 60)
    
    # Центрирование окна при запуске
    win.update_idletasks()
    width = 600
    height = 500
    x = (win.winfo_screenwidth() // 2) - (width // 2)
    y = (win.winfo_screenheight() // 2) - (height // 2)
    win.geometry(f'{width}x{height}+{x}+{y}')
    
    win.mainloop()