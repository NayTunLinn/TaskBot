# Telegram Task List Bot - Codex Implementation Plan

## Goal

Build a simple Telegram task list bot using Python and `tasks.json` for storage.

The bot should allow users to:

- Add a task
- View all tasks
- View remaining/open tasks
- Mark a task as done
- Delete a task
- Save creator name and date
- Save completion user and completion date

This project does **not** use a database or backend server. Tasks are stored locally in a JSON file.

---

## Tech Stack

- Python 3.10+
- `python-telegram-bot`
- Local JSON file storage: `tasks.json`
- Telegram Bot API through polling

---

## Project Structure

```text
telegram-task-bot/
├── bot.py
├── tasks.json
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Required Bot Commands

```text
/start      - Show welcome message
/help       - Show command help
/task       - Add a new task
/tasks      - Show all tasks
/remaining  - Show open tasks only
/done       - Mark a task as done
/delete     - Delete a task
```

---

## Command Behavior

### 1. `/start`

Shows a short welcome message and command list.

Example output:

```text
🤖 Task Bot

Commands:
/task Your task here
/tasks - Show all tasks
/remaining - Show open tasks
/done 1 - Mark task done
/delete 1 - Delete task
/help - Show help
```

Acceptance criteria:

- User receives a clear command list.
- Message works in private chat and group chat.

---

### 2. `/help`

Same behavior as `/start`.

Acceptance criteria:

- User receives usage examples.
- User understands how to add, list, complete, and delete tasks.

---

### 3. `/task Your task here`

Adds a new task to `tasks.json`.

Example input:

```text
/task Buy printer ink
```

Example output:

```text
📝 #TASK

ID: #1
Task: Buy printer ink
Created by: Aung
Date: 2026-06-08 14:30
Status: Open
```

Acceptance criteria:

- Bot saves the task text.
- Bot saves the creator's Telegram full name.
- Bot saves the created date and time.
- Bot assigns an auto-incrementing numeric ID.
- Bot saves status as `open`.
- Bot returns the new task details.
- If task text is missing, bot shows an example.

---

### 4. `/tasks`

Shows all tasks from `tasks.json`, including open and done tasks.

Example output:

```text
📋 All Tasks

🟡 #1 Buy printer ink
Created by: Aung
Date: 2026-06-08 14:30
Status: Open

✅ #2 Call supplier
Created by: Aung
Date: 2026-06-08 15:00
Status: Done
Done by: May
Done date: 2026-06-08 16:10
```

Acceptance criteria:

- Bot shows every task.
- Open tasks show with 🟡.
- Done tasks show with ✅.
- If no tasks exist, bot replies: `No tasks yet.`

---

### 5. `/remaining`

Shows only tasks where status is `open`.

Example output:

```text
🟡 Remaining Tasks

#1 Buy printer ink
Created by: Aung
Date: 2026-06-08 14:30

#3 Check payment
Created by: May
Date: 2026-06-08 16:20
```

Acceptance criteria:

- Bot shows only open tasks.
- Done tasks are excluded.
- If there are no open tasks, bot replies: `No remaining tasks.`

---

### 6. `/done 1`

Marks task ID `1` as done.

Example input:

```text
/done 1
```

Example output:

```text
✅ Task #1 marked as done
Done by: Aung
Date: 2026-06-08 17:00
```

Acceptance criteria:

- Bot finds task by ID.
- Bot changes status from `open` to `done`.
- Bot saves `done_by` as Telegram full name.
- Bot saves `done_date`.
- If ID is missing, bot shows: `Example: /done 1`.
- If ID is not a number, bot shows a clear error.
- If task does not exist, bot replies: `Task not found.`

---

### 7. `/delete 1`

Deletes task ID `1` from `tasks.json`.

Example input:

```text
/delete 1
```

Example output:

```text
🗑 Task #1 deleted.
```

Acceptance criteria:

- Bot removes the matching task from `tasks.json`.
- If ID is missing, bot shows: `Example: /delete 1`.
- If ID is not a number, bot shows a clear error.
- If task does not exist, bot replies: `Task not found.`

---

## Data Model

`tasks.json` should start as:

```json
[]
```

Each task object should use this format:

```json
{
  "id": 1,
  "task": "Buy printer ink",
  "creator": "Aung",
  "created_date": "2026-06-08 14:30",
  "status": "open",
  "done_by": null,
  "done_date": null
}
```

For completed tasks:

```json
{
  "id": 1,
  "task": "Buy printer ink",
  "creator": "Aung",
  "created_date": "2026-06-08 14:30",
  "status": "done",
  "done_by": "May",
  "done_date": "2026-06-08 16:10"
}
```

---

## Implementation Steps for Codex

### Step 1: Create project files

Create:

```text
bot.py
tasks.json
requirements.txt
.env.example
.gitignore
README.md
```

---

### Step 2: Add dependencies

In `requirements.txt`:

```text
python-telegram-bot>=21.0
python-dotenv>=1.0.0
```

---

### Step 3: Add environment example

In `.env.example`:

```text
BOT_TOKEN=your_telegram_bot_token_here
```

---

### Step 4: Add `.gitignore`

```text
.env
__pycache__/
*.pyc
tasks.json.backup
```

Important:

- Do not commit the real bot token.
- Keep `.env` private.

---

### Step 5: Implement JSON helpers

In `bot.py`, implement helper functions:

- `load_tasks()`
- `save_tasks(tasks)`
- `today()`
- `get_next_task_id(tasks)`

Requirements:

- If `tasks.json` does not exist, create or return an empty list.
- If `tasks.json` is empty, return an empty list.
- Save JSON using UTF-8.
- Use `ensure_ascii=False`.
- Use `indent=2`.

---

### Step 6: Implement command handlers

Create async handlers:

- `start(update, context)`
- `help_command(update, context)`
- `add_task(update, context)`
- `show_tasks(update, context)`
- `remaining_tasks(update, context)`
- `done_task(update, context)`
- `delete_task(update, context)`

---

### Step 7: Register command handlers

At the bottom of `bot.py`, register:

```python
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler("task", add_task))
app.add_handler(CommandHandler("tasks", show_tasks))
app.add_handler(CommandHandler("remaining", remaining_tasks))
app.add_handler(CommandHandler("done", done_task))
app.add_handler(CommandHandler("delete", delete_task))
```

Run with:

```python
app.run_polling()
```

---

## Recommended `bot.py` Requirements

Codex should implement the bot with:

- Clear function names
- Basic error handling
- No database
- No web framework
- No backend server
- No complex architecture
- Simple local JSON persistence
- Safe token loading from `.env`

Use this token loading pattern:

```python
import os
from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN is missing. Add it to your .env file.")
```

---

## Testing Checklist

After implementation, test these commands in Telegram.

### Add task

```text
/task Buy printer ink
```

Expected:

- Task is saved.
- Bot replies with task ID, task text, creator, date, and open status.

---

### Add empty task

```text
/task
```

Expected:

```text
Example:
/task Buy printer ink
```

---

### Show all tasks

```text
/tasks
```

Expected:

- Shows all saved tasks.
- Includes open and done tasks.

---

### Show remaining tasks

```text
/remaining
```

Expected:

- Shows only open tasks.

---

### Mark done

```text
/done 1
```

Expected:

- Task #1 status changes to done.
- Done user and done date are saved.

---

### Mark invalid task done

```text
/done abc
```

Expected:

```text
Task ID must be a number. Example:
/done 1
```

---

### Delete task

```text
/delete 1
```

Expected:

- Task #1 is removed from `tasks.json`.

---

## README Content Requirements

Create `README.md` with:

1. Project description
2. Features
3. Setup steps
4. How to create Telegram bot with BotFather
5. How to configure `.env`
6. How to run bot
7. Command examples
8. Notes about `tasks.json` storage

---

## BotFather Command List

Use `/setcommands` in BotFather and paste:

```text
start - Start bot
help - Show help
task - Add a new task
tasks - Show all tasks
remaining - Show remaining tasks
done - Mark task done
delete - Delete task
```

---

## Final Acceptance Criteria

The project is complete when:

- Bot starts without errors.
- `/task` saves a task into `tasks.json`.
- `/tasks` shows all tasks.
- `/remaining` shows only open tasks.
- `/done ID` marks a task as done.
- `/delete ID` deletes a task.
- Creator name and created date are saved.
- Done user and done date are saved.
- Bot token is loaded from `.env`.
- The real bot token is not committed to Git.

---

## Suggested Codex Prompt

Use this prompt in Codex:

```text
Implement this Telegram task list bot according to the Markdown plan in telegram_task_bot_codex_plan.md.

Use Python, python-telegram-bot, python-dotenv, and local tasks.json storage.

Create bot.py, requirements.txt, .env.example, .gitignore, README.md, and tasks.json.

Do not use a database, Flask, FastAPI, or any backend server.

Make the bot support /start, /help, /task, /tasks, /remaining, /done, and /delete.

Load BOT_TOKEN from .env.

Make the implementation simple, readable, and beginner-friendly.
```
