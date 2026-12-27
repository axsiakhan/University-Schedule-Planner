import tkinter as tk
from tkinter import *
from tkinter import messagebox, simpledialog

# ===================== COLOR PALETTE ===================== #
THEME = {
    "bg": "#000000",
    "fg": "#ffffff",
    "button_bg": "#111111",
    "button_fg": "#ffffff",
    "button_active_bg": "#222222",
    "button_active_fg": "#ffffff",
    "panel_bg": "#000000",
    "title_color": "#ffffff",
}

# ===================== GLOBALS ===================== #
timetable = []
tasks = {}
task_counter = 1
startTime = None
endTime = None

# ===================== UTILITY FUNCTIONS ===================== #
def convert_time_to_minutes(timeStr): #aasia
    sepTime=timeStr.split(":")
    hours=int(sepTime[0])
    minutes=int(sepTime[1])
    return (hours * 60) + minutes

def convert_minutes_to_time(minutes): #aasia
    hours=minutes//60
    mins=minutes%60
    return f"{str(hours).zfill(2)}:{str(mins).zfill(2)}"

def get_valid_time(title):
        t = simpledialog.askstring("Time Input", title)
        if t is None:
            return None
        if ":" in t:
            h, m = t.split(":", 1)
            if h.isdigit() and m.isdigit():
                hour = int(h) 
                minute = int(m)
                if 0 <= hour < 24 and 0 <= minute < 60:
                    return ( str(hour).zfill(2) + ":" + str(minute).zfill(2))
        messagebox.showerror("Invalid", "Enter time in HH:MM format!")
        return get_valid_time(title)

# ===================== FREE SLOTS ===================== #
def find_free_slots(day_schedule):
    global startTime, endTime
    if not startTime or not endTime:
        messagebox.showerror("Error", "University start/end times are not set. Please input timetable first.")
        return []
    uniStart = convert_time_to_minutes(startTime)
    uniEnd = convert_time_to_minutes(endTime)
    occupied = []
    for ev in day_schedule:
        occupied.append([
            convert_time_to_minutes(ev[1]),
            convert_time_to_minutes(ev[2])
        ])
    occupied.sort()
    free = []
    current = uniStart
    for st, en in occupied:
        if current < st:
            free.append([current, st])
        current = max(current, en)
    if current < uniEnd:
        free.append([current, uniEnd])
    return free

# ===================== GUI FUNCTIONS ===================== #
def gui_input_timetable():
    global timetable, startTime, endTime
    timetable.clear()
    while True:
        startTime = get_valid_time("Enter University Start Time (HH:MM)")
        if not startTime: 
            return
        endTime = get_valid_time("Enter University End Time (HH:MM)")
        if not endTime: 
            return
        if convert_time_to_minutes(endTime) <= convert_time_to_minutes(startTime):
            messagebox.showerror("Invalid", "End time must be after start time.")
            continue
        break
    days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    for day in days:
        entries = []
        if day in days[:5]:
            messagebox.showinfo("Day", f"Enter classes for {day}")
            while True:
                course = simpledialog.askstring("Course", f"{day} course name (blank to stop):")
                if not course:
                    break
                st = get_valid_time("Start time (HH:MM)")
                en = get_valid_time("End time (HH:MM)")
                entries.append([course, st, en])
        else:
            ans = messagebox.askyesno("Weekend", f"Schedule anything on {day}?")
            if ans:
                task = simpledialog.askstring("Task", f"What to schedule on {day}?")
                st = get_valid_time("Start time (HH:MM)")
                en = get_valid_time("End time (HH:MM)")
                entries.append([task, st, en])

        timetable.append(entries)
    messagebox.showinfo("Saved", "Weekly timetable saved!")

def gui_view_timetable():
    if not timetable:
        messagebox.showerror("Error", "No timetable yet.")
        return
    win = Toplevel(bg=THEME["bg"])
    win.title("Weekly Timetable")
    win.geometry("500x600")

    text = tk.Text(win, bg=THEME["bg"], fg=THEME["fg"], font=("Consolas", 12))
    text.pack(fill="both", expand=True)

    days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    for i, day in enumerate(days):
        text.insert(END, f"\n{day}:\n")
        if timetable[i]:
            for x in timetable[i]:
                text.insert(END, f"  {x[0]} from {x[1]} to {x[2]}\n")
        else:
            text.insert(END, "  Free Day!\n")

def gui_add_task():
    global tasks, task_counter
    while True:
        name = simpledialog.askstring("Task", "Task name (blank to stop):")
        if not name: 
            break

        hours = simpledialog.askstring("Hours", "Estimated hours:")
        if not hours or not hours.replace(".", "", 1).isdigit():
            messagebox.showerror("Invalid", "Hours must be a number!")
            continue

        due = simpledialog.askstring("Due", "Days to finish:")
        if not due or not due.isdigit():
            messagebox.showerror("Invalid", "Days must be an integer!")
            continue

        tasks[task_counter] = {
            "name": name,
            "hours": float(hours),
            "due_days": int(due)
        }
        task_counter += 1

    messagebox.showinfo("Saved", "Tasks added successfully!")

def gui_view_tasks():
    if not tasks:
        messagebox.showerror("Error", "No tasks added.")
        return

    win = Toplevel(bg=THEME["bg"])
    win.title("Tasks")
    win.geometry("400x400")

    text = tk.Text(win, bg=THEME["bg"], fg=THEME["fg"], font=("Consolas", 12))
    text.pack(fill="both", expand=True)

    for num, info in tasks.items():
        text.insert(END, f"{num}) {info['name']} - {info['hours']} hrs, due in {info['due_days']} days\n")

def gui_delete_task():
    global tasks, task_counter
    if not tasks:
        messagebox.showerror("Error", "No tasks to delete.")
        return

    num = simpledialog.askinteger("Delete Task", "Enter task number:")
    if not num or num not in tasks:
        messagebox.showerror("Error", "Invalid task number.")
        return

    removed = tasks.pop(num)
    # Renumber remaining tasks exactly like console version
    if tasks:
        new_tasks = {}
        new_id = 1
        for old_id in sorted(tasks.keys()):
            new_tasks[new_id] = tasks[old_id]
            new_id += 1
        tasks = new_tasks
        task_counter = new_id
    else:
        task_counter = 1

    messagebox.showinfo("Deleted", f"Task '{removed['name']}' deleted!")

def gui_delete_course():
    if not timetable:
        messagebox.showerror("Error", "No timetable yet.")
        return

    days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    day_num = simpledialog.askinteger("Delete Course", "Day number (1–7):")
    if not day_num or not (1 <= day_num <= 7):
        messagebox.showerror("Error", "Invalid day number.")
        return
    day = day_num - 1
    if day >= len(timetable) or not timetable[day]:
        messagebox.showinfo("Empty", "Nothing to delete on this day.")
        return

    list_str = ""
    for i, e in enumerate(timetable[day]):
        list_str += f"{i+1}) {e[0]} from {e[1]} to {e[2]}\n"

    index = simpledialog.askinteger("Which Entry?", list_str)
    if not index or not (1 <= index <= len(timetable[day])):
        messagebox.showerror("Error", "Invalid entry.")
        return

    removed = timetable[day].pop(index-1)
    messagebox.showinfo("Deleted", f"'{removed[0]}' deleted!")

def gui_generate_auto_schedule():
    if not timetable:
        messagebox.showerror("Error", "Enter timetable first!")
        return
    if not tasks:
        messagebox.showerror("Error", "Add tasks first!")
        return

    schedule = [ [e[:] for e in day] for day in timetable ]
    keys = list(tasks.keys())
    t_i = 0

    for d in range(7):
        if t_i >= len(keys): break
        free = find_free_slots(schedule[d])
        for f in free:
            if t_i >= len(keys): break
            task_name = tasks[keys[t_i]]["name"]
            schedule[d].append([
                "[Task] " + task_name,
                convert_minutes_to_time(f[0]),
                convert_minutes_to_time(f[1])
            ])
            t_i += 1

    win = Toplevel(bg=THEME["bg"])
    win.title("Auto Schedule")
    win.geometry("500x600")

    txt = tk.Text(win, bg=THEME["bg"], fg=THEME["fg"], font=("Consolas", 12))
    txt.pack(expand=True, fill="both")

    days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    for i in range(7):
        txt.insert(END, f"\n{days[i]}:\n")
        if schedule[i]:
            for e in schedule[i]:
                txt.insert(END, f"  {e[0]} from {e[1]} to {e[2]}\n")
        else:
            txt.insert(END, "  Free Day!\n")

# ===================== MAIN WINDOW ===================== #
root = tk.Tk()
root.title("UNI SCHEDULE MAKER")
root.geometry("800x500")
root.config(bg=THEME["bg"])

title = tk.Label(root, text="UNI SCHEDULE MAKER", fg=THEME["title_color"], bg=THEME["bg"],
                 font=("Arial", 28, "bold"))
title.pack(pady=25)

button_frame = tk.Frame(root, bg=THEME["bg"])
button_frame.pack(pady=20)

def make_btn(text, cmd):
    return tk.Button(button_frame, text=text, command=cmd,
                     width=30, height=2,
                     bg=THEME["button_bg"], fg=THEME["button_fg"],
                     activebackground=THEME["button_active_bg"],
                     activeforeground=THEME["button_active_fg"],
                     font=("Arial", 12))

make_btn("1. Input / Update Weekly Timetable", gui_input_timetable).pack(pady=5)
make_btn("2. View Timetable", gui_view_timetable).pack(pady=5)
make_btn("3. Delete Course", gui_delete_course).pack(pady=5)
make_btn("4. Add Tasks", gui_add_task).pack(pady=5)
make_btn("5. View Tasks", gui_view_tasks).pack(pady=5)
make_btn("6. Delete Task", gui_delete_task).pack(pady=5)
make_btn("7. Generate Auto Schedule", gui_generate_auto_schedule).pack(pady=5)
make_btn("8. Exit", root.destroy).pack(pady=5)

root.mainloop()
