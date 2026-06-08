# Telegram Task List Bot

A simple Telegram bot that stores tasks locally in `tasks.json`. Users can add tasks, list all tasks, view remaining tasks, mark tasks as done, and delete tasks.

## Features

- Add a new task with `/task`
- Show all tasks with `/tasks`
- Show open tasks with `/remaining`
- Mark a task as done with `/done`
- Delete a task with `/delete`
- Save creator name and creation date
- Save completion user and completion date

## Setup

1. Install Python 3.10+.
2. Create a virtual environment (recommended):

```bash
python -m venv venv
```

3. Activate the environment:

- Windows:
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
- macOS / Linux:
  ```bash
  source venv/bin/activate
  ```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create a `.env` file from `.env.example` and add your bot token:

```text
BOT_TOKEN=your_telegram_bot_token_here
```

## Create a Telegram Bot

1. Open Telegram and message BotFather.
2. Use `/newbot` and follow the prompts.
3. Copy the bot token.
4. Add the token to your `.env` file.
5. Optionally set bot commands in BotFather with `/setcommands`:

```text
start - Start bot
help - Show help
task - Add a new task
tasks - Show all tasks
remaining - Show remaining tasks
done - Mark task done
delete - Delete task
```

## Run the bot

```bash
python bot.py
```

## Commands

- `/start` - Show welcome message and command list
- `/help` - Show help message
- `/task Your task here` - Add a new task
- `/tasks` - Show all tasks
- `/remaining` - Show open tasks only
- `/done 1` - Mark task #1 as done
- `/delete 1` - Delete task #1

## Notes

- Tasks are stored in `tasks.json`.
- No database is used.
- Keep your real bot token in `.env` only, and do not commit it.
