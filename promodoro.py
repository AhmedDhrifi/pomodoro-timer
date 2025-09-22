# Pomodoro Timer with Short Breaks using CustomTkinter
import customtkinter as ctk

# --- Constants ---
WORK_TIME = 1 * 60   # 25 minutes in seconds
SHORT_BREAK = 5 * 60  # 5 minutes in seconds

remaining_time = WORK_TIME
is_running = False
on_break = False   # To track if we’re on break


# --- Functions ---
def start_timer():
    global is_running
    if not is_running:
        is_running = True
        countdown()


def pause_timer():
    global is_running
    is_running = False


def reset_timer():
    global remaining_time, is_running, on_break
    is_running = False
    on_break = False
    remaining_time = WORK_TIME
    timer_label.configure(text="25:00", text_color="white")


def countdown():
    global remaining_time, is_running, on_break
    if is_running and remaining_time > 0:
        mins, secs = divmod(remaining_time, 60)
        time_str = f"{mins:02}:{secs:02}"
        timer_label.configure(text=time_str)
        remaining_time -= 1
        app.after(1000, countdown)
    elif remaining_time == 0:
        is_running = False
        if not on_break:  # Work session finished
            timer_label.configure(text="Break Time!", text_color="green")
            on_break = True
            remaining_time = SHORT_BREAK
            app.after(1000, countdown)
        else:  # Break finished
            timer_label.configure(text="Work Time!", text_color="red")
            on_break = False
            remaining_time = WORK_TIME
            app.after(1000, countdown)


# --- UI Settings ---
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("500x500")
app.title("Pomodoro Timer")
app.resizable(True, True)

timer_label = ctk.CTkLabel(app, text="25:00", font=("Arial", 50))
timer_label.pack(pady=20)

frame = ctk.CTkFrame(app)
frame.grid_rowconfigure(0, weight=1)

start_btn = ctk.CTkButton(frame, text="Start", command=start_timer)
start_btn.grid(row=0, column=0, padx=10, pady=10)

pause_btn = ctk.CTkButton(frame, text="Pause", command=pause_timer)
pause_btn.grid(row=0, column=1, padx=10, pady=10)

reset_btn = ctk.CTkButton(frame, text="Reset", command=reset_timer)
reset_btn.grid(row=0, column=2, padx=10, pady=10)

frame.pack(pady=10)

app.mainloop()
