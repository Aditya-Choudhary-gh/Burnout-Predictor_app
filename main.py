import sys
import io

if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
if sys.stderr.encoding and sys.stderr.encoding.lower() != 'utf-8':
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

import tkinter as tk
from tkinter import ttk

from gui.student_form import StudentFormTab
from gui.results_tab import ResultsTab
from gui.trend_tab import TrendTab
from gui.teacher_dashboard import TeacherDashboard
from gui.login import LoginWindow

C = {
    "bg":      "#0D0A0A",
    "surface": "#1A1010",
    "border":  "#3D2020",
    "accent":  "#C0392B",
    "text":    "#F0E6E6",
    "text_dim":"#8A7070",
}
FONT = "Segoe UI"
# ─────────────────────────────────────────────

root = tk.Tk()
root.title("Student Burnout Early Warning System")
root.geometry("1280x820")
root.minsize(960, 660)
root.configure(bg=C["bg"])

style = ttk.Style()
style.theme_use("clam")

style.configure("Burnout.TNotebook",
                background=C["surface"],
                tabmargins=[0, 0, 0, 0],
                borderwidth=0)

style.configure("Burnout.TNotebook.Tab",
                font=(FONT, 10, "bold"),
                padding=[20, 12],
                background=C["surface"],
                foreground=C["text_dim"],
                borderwidth=0,
                focuscolor=C["surface"])

style.map("Burnout.TNotebook.Tab",
          background=[("selected", C["bg"])],
          foreground=[("selected", C["accent"])],
          expand=[("selected", [0, 0, 0, 2])])

nb = ttk.Notebook(root, style="Burnout.TNotebook")
nb.pack(fill="both", expand=True)

results_tab       = ResultsTab(nb)
trend_tab         = TrendTab(nb)
teacher_dashboard = TeacherDashboard(nb, on_switch_user=None)

def on_result(result, form_data, mood_result=None):
    results_tab.update(result, form_data, mood_result)
    nb.select(1)   # auto-switch to Results

def switch_user():
    """Unhide all tabs then reopen login window."""
    # Re-show all tabs first
    for tab in nb.tabs():
        try:
            nb.tab(tab, state="normal")
        except Exception:
            pass
    root.title("Student Burnout Early Warning System")
    LoginWindow(root, on_student_login, on_faculty_login)

form_tab = StudentFormTab(nb, on_result=on_result, on_switch_user=switch_user)
teacher_dashboard.on_switch_user = switch_user

nb.add(form_tab.frame,          text="  Student Form  ")
nb.add(results_tab.frame,       text="  Results       ")
nb.add(trend_tab.frame,         text="  Trend Tracker ")
nb.add(teacher_dashboard.frame, text="  Teacher Dashboard  ")

def on_student_login(student_id: str):
    """Student sees Form, Results, Trend — not Teacher Dashboard."""
    form_tab._id_var.set(student_id)
    try:
        nb.tab(3, state="hidden")   # hide Teacher Dashboard
    except Exception:
        pass
    nb.tab(0, state="normal")
    nb.tab(1, state="normal")
    nb.tab(2, state="normal")
    nb.select(0)
    root.title(f"Student Burnout — {student_id}")

def on_faculty_login(username: str):
    """Faculty sees only Teacher Dashboard."""
    try:
        nb.tab(0, state="hidden")
        nb.tab(1, state="hidden")
        nb.tab(2, state="hidden")
        nb.tab(3, state="normal")
    except Exception:
        pass
    nb.select(3)
    root.title(f"Teacher Dashboard — {username}")

LoginWindow(root, on_student_login, on_faculty_login)

root.mainloop()