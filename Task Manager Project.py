class Task:
    def __init__(self, title, done = False):
        self.title = title
        self.done = done

    def mark_done(self):
        self.done = True

    def __str__(self):
        completion_status = "X" if self.done else " "
        return "- [" + str(completion_status) + "] " + self.title

    def __bool__(self):
        return self.done

class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, title):
        task = Task(title)
        self.tasks.append(task)
        print("Task added!")

    def list_tasks(self):
        if len(self.tasks) == 0:
            return "No tasks."
        else:
            for index, task in enumerate(self.tasks, 1):
                print(index, task)

    def filter_tasks(self, f):
        self.tasks = [task for task in self.tasks if not f(task)]

    def mark_task_done(self, index):
        actual_index = index - 1
        if 0 <= actual_index < len(self.tasks):
            self.tasks[actual_index].mark_done()
        else:
            print("Invalid task number!")

# tm = TaskManager()
# print(tm.list_tasks())
# tm.add_task("Washing")
# tm.add_task("Cleaning")
# tm.mark_task_done(2)
# tm.list_tasks()
# tm.filter_tasks(lambda t: t.done)
# tm.list_tasks()

    def build_schedule(self, tasks):
        schedule = []
        current_time = 0

        def finish_time(task):
            if task.latest_finish_time is None:
                return 481
            else:
                return task.latest_finish_time
        
        task_sorted = sorted(tasks, key = finish_time)
        for task in task_sorted:
            start = max(current_time, task.earliest_start_time or 0)
            end = start + task.duration
            if end > 480:
                continue
            if task.latest_finish_time is not None and end > task.latest_finish_time:
                continue
            schedule.append((start, end, task))
            current_time = end
        return schedule
    
    def score_schedule(self, schedule):
        total_time = sum(end - start for start, end, task in schedule)
        spare_time = 480 - total_time
        num_tasks = len(schedule)
        order_of_durations = [task.duration for start, end, task in schedule]
        return(spare_time, num_tasks, order_of_durations)
    
    # num_tasks being maximised, spare time and task duration being minimised
    #  not sure how to implement choosing best one



def main():
    manager = TaskManager()
    while True:
        print("1. Add task")
        print("2. List tasks")
        print("3. Mark task as done")
        print("4. Clear completed tasks")
        print("5. Quit")

        choice = input("Enter option: ")

        if choice == "1":
            title = input("Enter Task name: ")
            manager.add_task(title)
        elif choice == "2":
            if manager.tasks:
                print("Tasks (total = " + str(len(manager.tasks)) + ")")
                manager.list_tasks()
            else:
                print("No tasks.")
        elif choice == "3":
            task_choice = input("Which task would you like to mark as complete: ")
            if task_choice.isdigit():
                index = int(task_choice)
                manager.mark_task_done(index)
                task_name = manager.tasks[index - 1].title
                print("Task " + str(index) + ": '" + task_name + "' marked as completed!")
            else:
                print("You must enter a whole number!")
        elif choice == "4":
            manager.filter_tasks(lambda task: task.done)
            print("Completed tasks cleared.")
        elif choice == "5":
            print("Bye!")
            break
        else: 
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()



# TESTING EVIDENCE:

## Test 1: Adding a task

# > 1. Add task
# > 2. List tasks
# > 3. Mark task as done
# > 4. Clear completed tasks
# > 5. Quit
# > Enter option:
# 1
# > Enter Task name:
# Cleaning
# > Task added!

## Test 2: Adding a different task

# > 1. Add task
# > 2. List tasks
# > 3. Mark task as done
# > 4. Clear completed tasks
# > 5. Quit
# > Enter option:
# 1
# > Enter Task name:
# Laundry
# > Task added!

## Test 3: Return a list of Tasks

# > 1. Add task
# > 2. List tasks
# > 3. Mark task as done
# > 4. Clear completed tasks
# > 5. Quit
# > Enter option:
# 2
# > Tasks (total = 2)
# > 1 - [ ] Cleaning
# > 2 - [ ] Laundry

## Test 4: Marking a task as complete

# > 1. Add task
# > 2. List tasks
# > 3. Mark task as done
# > 4. Clear completed tasks
# > 5. Quit
# > Enter option:
# 3
# > Which task would you like to mark as complete: 
# 1
# > Task 1: 'Cleaning' marked as completed!

## Test 5: Clearing completed tasks

# > 1. Add task
# > 2. List tasks
# > 3. Mark task as done
# > 4. Clear completed tasks
# > 5. Quit
# > Enter option:
# 2
# Tasks (total = 2)
# 1 - [X] Cleaning
# 2 - [ ] Laundry

# > 1. Add task
# > 2. List tasks
# > 3. Mark task as done
# > 4. Clear completed tasks
# > 5. Quit
# > Enter option:
# 4
# > Completed tasks cleared.

# > 1. Add task
# > 2. List tasks
# > 3. Mark task as done
# > 4. Clear completed tasks
# > 5. Quit
# > Enter option:
# 2
# Tasks (total = 1)
# 1 - [ ] Laundry

## Test 6: Quitting the task manager

# > 1. Add task
# > 2. List tasks
# > 3. Mark task as done
# > 4. Clear completed tasks
# > 5. Quit
# > Enter option:
# 5
# > Bye!

# TESTING EDGE CASES:

## Test 7: Invalid menu choices

# > 1. Add task
# > 2. List tasks
# > 3. Mark task as done
# > 4. Clear completed tasks
# > 5. Quit
# > Enter option:
# hello
# > Invalid choice. Try again.

# > 1. Add task
# > 2. List tasks
# > 3. Mark task as done
# > 4. Clear completed tasks
# > 5. Quit
# > Enter option:
# 7
# > Invalid choice. Try again.

## Test 8: Marking a task complete that doesn't exist

# > 1. Add task
# > 2. List tasks
# > 3. Mark task as done
# > 4. Clear completed tasks
# > 5. Quit
# > Enter option:
# 3
# > Which task would you like to mark as complete:
# 3
# > Invalid task number!

# > 1. Add task
# > 2. List tasks
# > 3. Mark task as done
# > 4. Clear completed tasks
# > 5. Quit
# > Enter option:
# 3
# > Which task would you like to mark as complete:
# hello
# > You must enter a whole number!

## Test 9: Listing tasks when none exist 

# > 1. Add task
# > 2. List tasks
# > 3. Mark task as done
# > 4. Clear completed tasks
# > 5. Quit
# > Enter option:
# 2
# > No tasks.

class ScheduledTask(Task):
    def __init__(self, title, duration, earliest_start_time = None, latest_finish_time = None):
        super().__init__(title)
        self.duration = duration
        self.earliest_start_time = earliest_start_time
        self.latest_finish_time = latest_finish_time

    def __str__(self):
        timer = str(self.duration) + " minutes"
        if self.earliest_start_time is not None:
            timer += ", earliest start time: " + str(self.earliest_start_time)
        if self.latest_finish_time is not None:
            timer += ", latest finish time: " + str(self.latest_finish_time)
        completion_status = "X" if self.done else " "
        return "- [" + str(completion_status) + "] " + self.title + " (" + timer + ")"

# My testing:
    
# breakfast = ScheduledTask("Breakfast", duration = 30, latest_finish_time = 120)
# lunch = ScheduledTask("Lunch", duration = 30, earliest_start_time = 180)
# dinner = ScheduledTask("Dinner", duration = 30, earliest_start_time = 300)
# assessment = ScheduledTask("Python Assessment", duration = 120, latest_finish_time = 180)
# shower = ScheduledTask("Shower", duration = 20, earliest_start_time = 240)
# toolate = ScheduledTask("Too Late", duration = 120, earliest_start_time = 400) # not enough time to complete before cutoff of 480
# durationtoolong = ScheduledTask("Duration Too Long", duration = 200, latest_finish_time = 100) # not enough time before latest finish time 
# durationtoolong2 = ScheduledTask("Duration Longer Than 480", duration = 481) # 481 > 480 
# # test = ScheduledTask("Test") # should return an error if included in list as no duration argument
# tootight = ScheduledTask("Time constraints too tight", duration = 30, earliest_start_time = 120, latest_finish_time = 140) # shouldn't fit in time 
# edgetask = ScheduledTask("Task ending at 480", duration = 80, earliest_start_time = 400) # should finish at 480 
# nodeadlines = ScheduledTask("Task with no deadline", duration = 20) 

# tasks = [breakfast, lunch, dinner, assessment, shower, toolate, durationtoolong, durationtoolong2, tootight, edgetask, nodeadlines]
# # Breakfast, Python Assessment, Lunch, Dinner, Shower, Task ending at 480 should be correct order

# manager = TaskManager()
# schedule = manager.build_schedule(tasks)

# for start, end, task in schedule:
#     print("Start: " + str(start), "End: " + str(end),"Title: " + str(task.title))

# Examples for testing:

# Example 1: basic example filling 1 task after the next
example1 = [ScheduledTask("Task A", duration=60), 
            ScheduledTask("Task B", duration=30), 
            ScheduledTask("Task C", duration=90)]

manager = TaskManager()
schedule1 = manager.build_schedule(example1)
for start, end, task in schedule1:
    print("Start: " + str(start), "| End: " + str(end),"| Title: " + str(task.title))

# Example 2: demonstrate earliest start time
example2 = [ScheduledTask("Task D", duration = 60),
            ScheduledTask("Task E", duration = 30, earliest_start_time = 120)] # should go between 120 and 150

manager = TaskManager()
schedule2 = manager.build_schedule(example2)
for start, end, task in schedule2:
    print("Start: " + str(start), "| End: " + str(end),"| Title: " + str(task.title))

# Example 3: skipping tasks that can't be completed before deadline
example3 = [ScheduledTask("Task F", duration = 60, latest_finish_time = 120),
            ScheduledTask("Task G", duration = 80, latest_finish_time = 120)] # task G should not run

manager = TaskManager()
schedule3 = manager.build_schedule(example3)
for start, end, task in schedule3:
    print("Start: " + str(start), "| End: " + str(end),"| Title: " + str(task.title))

#Example 4: task with too short of a window
example4 = [ScheduledTask("Task H", duration = 30, earliest_start_time = 120, latest_finish_time = 140)] # task H should not run

manager = TaskManager()
schedule4 = manager.build_schedule(example4)
for start, end, task in schedule4:
    print("Start: " + str(start), "| End: " + str(end),"| Title: " + str(task.title))

#Example 5: task ending at 480 exactly
example5 = [ScheduledTask("Task I", duration = 80, earliest_start_time = 400)] # should end at 480 fine

manager = TaskManager()
schedule5 = manager.build_schedule(example5)
for start, end, task in schedule5:
    print("Start: " + str(start), "| End: " + str(end),"| Title: " + str(task.title))

#Example 6: tasks shouldn't exceed finish time of 480
example6 = [ScheduledTask("Task J", duration = 481),
            ScheduledTask("Task K", duration = 30)] # only task K should run as task J duration too long

manager = TaskManager()
schedule6 = manager.build_schedule(example6)
for start, end, task in schedule6:
    print("Start: " + str(start), "| End: " + str(end),"| Title: " + str(task.title))

#Example 7: tasks with no deadlines scheduled last
example7 = [ScheduledTask("Task L", duration = 60),
            ScheduledTask("Task M", duration = 60, latest_finish_time = 180)] # task L should come after M

manager = TaskManager()
schedule7 = manager.build_schedule(example7)
for start, end, task in schedule7:
    print("Start: " + str(start), "| End: " + str(end),"| Title: " + str(task.title))

#Example 8: run out of time for no deadline task
example8 = [ScheduledTask("Task N", duration = 440),
            ScheduledTask("Task O", duration = 60)] # task O shouldn't run as duration too long to come after 440

manager = TaskManager()
schedule8 = manager.build_schedule(example8)
for start, end, task in schedule8:
    print("Start: " + str(start), "| End: " + str(end),"| Title: " + str(task.title))

#Example 9: earliest time + duration is bigger than cutoff of 480
example9 = [ScheduledTask("Task P", duration = 120, earliest_start_time = 400)] # task p shouldn't run as should exceed 480

manager = TaskManager()
schedule9 = manager.build_schedule(example9)
for start, end, task in schedule9:
    print("Start: " + str(start), "| End: " + str(end),"| Title: " + str(task.title))

# Task order should be A, B, C, D, E, F, I, K, M, L, N.

