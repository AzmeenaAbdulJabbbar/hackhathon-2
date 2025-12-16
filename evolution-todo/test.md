```powershell
# Task Add
cd "C:\Users\Computer World\Desktop\hackathon 2\evolution-todo"

# Add tasks
python -m todo_app.cli.main add "Grocery Shopping" "Milk, Bread, Eggs, Cheese, Butter"
python -m todo_app.cli.main add "Study Python" "Complete chapter 5 and do exercises"
python -m todo_app.cli.main add "Exercise" "Go for morning run at 6 AM"
python -m todo_app.cli.main add "Call Mom" "Wish her happy birthday"
python -m todo_app.cli.main add "Project Work" "Finish todo app and write documentation"


# List all tasks
python -m todo_app.cli.main list

# Task Complete
python -m todo_app.cli.main complete 1
python -m todo_app.cli.main complete 2

# Task Incomplete
python -m todo_app.cli.main incomplete 1


# Task Update
python -m todo_app.cli.main update 1 "Grocery Shopping Updated" "Milk, Bread, Eggs, Cheese, Butter, Jam"
python -m todo_app.cli.main update 2 "Study Python Advanced" "Complete chapter 5, 6 and do all exercises"


# Task Delete
python -m todo_app.cli.main delete 1

```

### Real World Examples

```powershell
# Example 1: Shopping List
python -m todo_app.cli.main add "Weekly Grocery" "Milk, Eggs, Bread, Rice, Chicken, Vegetables"
python -m todo_app.cli.main list
python -m todo_app.cli.main complete 1


# Example 2: Study Tasks
python -m todo_app.cli.main add "Python Learning" "Complete OOP concepts and practice coding"
python -m todo_app.cli.main add "Math Homework" "Solve algebra problems chapter 3"
python -m todo_app.cli.main list
python -m todo_app.cli.main update 1 "Python Learning" "Complete OOP, Decorators, and Generators"
python -m todo_app.cli.main complete 1


# Example 3: Work Tasks
python -m todo_app.cli.main add "Project Deadline" "Finish frontend design and backend API"
python -m todo_app.cli.main add "Team Meeting" "Prepare presentation for client meeting"
python -m todo_app.cli.main list
python -m todo_app.cli.main complete 2
python -m todo_app.cli.main update 1 "Project Deadline" "Finish frontend, backend API, and deployment"

```
