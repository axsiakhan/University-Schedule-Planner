#Main Menu (aasia)
print("========== UNI SCHEDULE MAKER ==========")
print()
print("Let's get it done!!!")
print()
print("1. Input / Update Weekly Timetable")
print("2. View Timetable")
print("3. Delete Course")
print("4. Add Tasks")
print("5. View Tasks")
print("6. Delete Task")
print("7. Generate Auto Schedule")
print("8. Exit")

timetable=[]
tasks={}
startTime=None
endTime=None

#for finding free slots
def convert_time_to_minutes(timeStr): #aasia
    sepTime=timeStr.split(":")
    hours=int(sepTime[0])
    minutes=int(sepTime[1])
    return (hours * 60) + minutes

def get_valid_time(time): #ameenah
        t = input(time).strip()
        if t is None:
            return None
        if ":" in t:
            h, m = t.split(":", 1)
            if h.isdigit() and m.isdigit():
                hour = int(h)
                minute = int(m)
                if 0 <= hour < 24 and 0 <= minute < 60:
                    return( str(hour).zfill(2) + ":" + str(minute).zfill(2))
        print("Invalid time format! Please use H:M.")
        return get_valid_time(time)

#for printing in the timetable
def convert_minutes_to_time(minutes): #aasia
    hours=minutes//60
    mins=minutes%60
    return f"{str(hours).zfill(2)}:{str(mins).zfill(2)}"

def find_free_slots(single_day_schedule):  # aasia
    global startTime, endTime  
    if not startTime or not endTime:
        print("University start/end times are not set. Please input timetable first (option 1).")
        return []
    uniStart = convert_time_to_minutes(startTime) #diff cause overwriting
    uniEnd = convert_time_to_minutes(endTime)
    occupiedSlots = []
    freeSlots = []
    for event in single_day_schedule:
        occupiedSlots.append([
            convert_time_to_minutes(event[1]),
            convert_time_to_minutes(event[2])
        ])
    occupiedSlots.sort()
    current = uniStart
    for start, end in occupiedSlots:
        if current < start:
            freeSlots.append([current, start])
        current = max(current, end)
    if current < uniEnd:
        freeSlots.append([current, uniEnd])
    return freeSlots

 
def input_weekly_timetable(): #alishba
    global timetable, startTime, endTime
    timetable = []
    while True:
        startTime = get_valid_time("Enter the start time of your University (HH:MM): ")
        endTime = get_valid_time("Enter the end time of your University (HH:MM): ")

        # Convert to minutes and validate ordering
        startMin = convert_time_to_minutes(startTime)
        endMin = convert_time_to_minutes(endTime)
        if endMin <= startMin:
            print("End time must be after start time. Please re-enter times.")
            continue
        break
    days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    print("Tell me your weekly schedule!")
    for day in days:
        if day in ["Monday","Tuesday","Wednesday","Thursday","Friday"]:
            print("Now enter your classes for today: "+ day + " If you have none, press Enter.")
            class_timings=[]
            while True:
                course=input("Course name (press Enter if done for today): ").strip()
                if course=="":
                    break
                start=get_valid_time("Start time (HH:MM): ")
                end=get_valid_time("End time (HH:MM): ")
                class_timings.append([course,start,end])
            timetable.append(class_timings)
        else:
            study_today=input("Do you want to schedule anything for " + day + "? (yes/no): ").strip().lower()
            class_timings=[]
            if study_today == "yes":
                task_name = input("What do you want to schedule? ")
                start = get_valid_time("Start time (HH:MM): ")
                end = get_valid_time("End time (HH:MM): ")
                class_timings.append([task_name, start, end])

            timetable.append(class_timings)
    print("Great! Your weekly timetable is saved!")
    return timetable #check if correctly returns; use [::] to fix

def generate_auto_schedule(): #aasia
    global timetable, tasks
    if not timetable:
        print("Please input your timetable first.")
        return
    if not tasks:
        print("Please add some tasks first.")
        return

    print("Generating your personalized schedule :D ")
    schedule = [ [event[:] for event in day] for day in timetable ]
    taskKeys = list(tasks.keys())
    taskIndex = 0
    for dayIndex in range(len(schedule)):
        if taskIndex >= len(taskKeys):
            break
        print(f"Checking free slots for {dayIndex + 1}...")
        freeSlots = find_free_slots(schedule[dayIndex])
        for free in freeSlots:
            if taskIndex >= len(taskKeys):
                break
            task_number = taskKeys[taskIndex]
            taskName = tasks[task_number]["name"]
            start = convert_minutes_to_time(free[0])
            end = convert_minutes_to_time(free[1])
            schedule[dayIndex].append([f"[Task] {taskName}", start, end])
            taskIndex += 1

    print("Your Personalized Auto Schedule:")
    print_table(schedule)

def delete_course(): #aasia
    global timetable
    if not timetable:
        print("Add your timetable first!")
        return
    days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    print("Select a day:")
    i = 0
    while i < len(days):
        print(str(i+1) + ". " + days[i])
        i += 1
    day_choice = input("Enter day number: ")
    if not day_choice.isdigit(): 
        print("Invalid input")
        return
    day_index = int(day_choice) - 1
    if day_index < 0 or day_index >= len(days):
        print("Invalid day number")
        return
    if day_index >= len(timetable) or not timetable[day_index]:
        print("No classes or tasks to delete on this day.")
        return
    print("Here are the entries:")
    i = 0
    while i < len(timetable[day_index]):
        entry = timetable[day_index][i]
        print(str(i+1) + ". " + entry[0] + " from " + entry[1] + " to " + entry[2])
        i += 1
    delete_choice = input("Enter number to delete: ")
    if not delete_choice.isdigit():
        print("Invalid input")
        return
    delete_index = int(delete_choice) - 1
    if delete_index < 0 or delete_index >= len(timetable[day_index]):
        print("Invalid selection")
        return
    removed = timetable[day_index].pop(delete_index)
    print(removed[0] + " deleted successfully!")

def print_table(week_timetable):  #alishba...week timetable from generate_auto_schedule()
    #Prints the entire weekly timetable in a readable format.
    #Shows each day, the tasks/courses, their start and end times, or "Fre Day!" if empty.
    print("Your Weekly Timetable")
    days =["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    for i in range(len(days)):
        class_timings=week_timetable[i]
        print(days[i]+":")
        if class_timings:
            for entry in class_timings:
                print("  "+ entry[0] + " from " + entry[1] + " to " + entry[2])
        else:
            print("Free Day!")
        print()

#This can be merged into print_table
def view_timetable(): #alishba 
    #Displays the timetable if it exists, otherwise shows a message to add one first.
    if not timetable: #check if needed as a parameter
        print("You don't have a timetable yet.")
        return 
    print_table(timetable)

task_counter=1

def add_tasks():  # Ameenah
    global tasks, task_counter
    while True:
        print("Add a new task (or press Enter to stop):")
        name = input("Task name: ").strip()
        if name == "":
            break
        hours = input("Estimated hours needed: ").strip()
        if not hours.replace(".", "", 1).isdigit():
            print("Please enter a number for hours.")
            continue
        hours = float(hours)
        due_days = input("Number of days to complete this task: ").strip()
        if not due_days.isdigit():
            print("Please enter a valid number.")
            continue
        due_days = int(due_days)
        tasks[task_counter] = {
            "name": name,
            "hours": hours,
            "due_days": due_days
        }
        task_counter += 1

    print("Tasks added successfully!")
    return tasks

def view_tasks():  # Ameenah
    if not tasks:
        print("No tasks added yet.")
        return

    print("Pending Tasks:")
    for task_number, task_info in tasks.items():
        print(
            f"{task_number}) {task_info['name']} - {task_info['hours']} hr(s), complete in {task_info['due_days']} day(s)"
        )

def delete_task():  # Aasia 
    global tasks, task_counter
    if not tasks:
        print("No tasks to delete.")
        return
    print("Your Tasks:")
    for taskNumber, taskInfo in tasks.items():
        print(f"{taskNumber}) {taskInfo['name']} - {taskInfo['hours']} hr(s), {taskInfo['due_days']} day(s)")
    user = input("Enter task number to delete: ").strip()
    if not user.isdigit():
        print("Invalid input.")
        return
    taskNumber = int(user)
    if taskNumber not in tasks:
        print("Invalid task number.")
        return
    removed = tasks.pop(taskNumber)
    print(f"Task '{removed['name']}' deleted!")
    if tasks:
        new_tasks = {}
        new_id = 1
        for old_id in sorted(tasks.keys()):
            new_tasks[new_id] = tasks[old_id]
            new_id += 1
        tasks = new_tasks
        task_counter = new_id  
    else:
        tasks = {}
        task_counter = 1

def user_choice(): #aasia

    while True:
        choice = input("Enter your choice (1–8): ")
        if choice=="1":
            input_weekly_timetable()
        elif choice=="2":
            view_timetable()
        elif choice=="3":
            delete_course()
        elif choice == "4":
            add_tasks()
        elif choice == "5":
            view_tasks()
        elif choice=="6":
            delete_task()
        elif choice == "7":
            generate_auto_schedule()
        elif choice == "8":
            print("Exiting UniSchedule Maker. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")
user_choice()




