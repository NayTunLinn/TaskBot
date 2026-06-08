import json
import os
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN is missing. Add it to your .env file.")

BASE_DIR = Path(__file__).resolve().parent
TASKS_FILE = BASE_DIR / "tasks.json"


def load_tasks() -> list:
    if not TASKS_FILE.exists():
        return []

    try:
        with TASKS_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks: list) -> None:
    with TASKS_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)


def get_next_task_id(tasks: list) -> int:
    if not tasks:
        return 1
    return max(task.get("id", 0) for task in tasks) + 1


def format_task(task: dict) -> str:
    status_icon = "✅" if task.get("status") == "done" else "🟡"
    lines = [
        f"{status_icon} #{task.get('id')} {task.get('task')}",
        f"Created by: {task.get('creator')}",
        f"Date: {task.get('created_date')}",
        f"Status: {task.get('status').capitalize()}"
    ]

    if task.get("status") == "done":
        if task.get("done_by"):
            lines.append(f"Done by: {task.get('done_by')}")
        if task.get("done_date"):
            lines.append(f"Done date: {task.get('done_date')}")

    return "\n".join(lines)


def get_user_full_name(update: Update) -> str:
    user = update.effective_user
    if not user:
        return "Unknown"
    name = user.full_name or user.username or "Unknown"
    return name


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (
        "🤖 Task Bot\n\n"
        "Commands:\n"
        "/task Your task here\n"
        "/tasks - Show all tasks\n"
        "/remaining - Show open tasks\n"
        "/done 1 - Mark task done\n"
        "/delete 1 - Delete task\n"
        "/help - Show help\n"
    )
    await update.message.reply_text(text)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await start(update, context)


async def add_task(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = " ".join(context.args).strip()
    if not text:
        await update.message.reply_text("Example:\n/task Buy printer ink")
        return

    tasks = load_tasks()
    task_id = get_next_task_id(tasks)
    creator = get_user_full_name(update)
    created_date = datetime.now().strftime("%Y-%m-%d %H:%M")

    new_task = {
        "id": task_id,
        "task": text,
        "creator": creator,
        "created_date": created_date,
        "status": "open",
        "done_by": None,
        "done_date": None,
    }

    tasks.append(new_task)
    save_tasks(tasks)

    await update.message.reply_text(
        f"📝 #TASK\n\n"
        f"ID: #{new_task['id']}\n"
        f"Task: {new_task['task']}\n"
        f"Created by: {new_task['creator']}\n"
        f"Date: {new_task['created_date']}\n"
        f"Status: Open"
    )


async def show_tasks(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    tasks = load_tasks()
    if not tasks:
        await update.message.reply_text("No tasks yet.")
        return

    message_parts = ["📋 All Tasks", ""]
    for task in tasks:
        message_parts.append(format_task(task))
        message_parts.append("")

    await update.message.reply_text("\n".join(message_parts).strip())


async def remaining_tasks(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    tasks = load_tasks()
    open_tasks = [task for task in tasks if task.get("status") == "open"]

    if not open_tasks:
        await update.message.reply_text("No remaining tasks.")
        return

    message_parts = ["🟡 Remaining Tasks", ""]
    for task in open_tasks:
        message_parts.append(
            f"#{task['id']} {task['task']}\n"
            f"Created by: {task['creator']}\n"
            f"Date: {task['created_date']}"
        )
        message_parts.append("")

    await update.message.reply_text("\n".join(message_parts).strip())


async def done_task(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not context.args:
        await update.message.reply_text("Example:\n/done 1")
        return

    task_id_text = context.args[0]
    if not task_id_text.isdigit():
        await update.message.reply_text("Task ID must be a number. Example:\n/done 1")
        return

    task_id = int(task_id_text)
    tasks = load_tasks()
    task = next((t for t in tasks if t.get("id") == task_id), None)

    if not task:
        await update.message.reply_text("Task not found.")
        return

    task["status"] = "done"
    task["done_by"] = get_user_full_name(update)
    task["done_date"] = datetime.now().strftime("%Y-%m-%d %H:%M")
    save_tasks(tasks)

    await update.message.reply_text(
        f"✅ Task #{task_id} marked as done\n"
        f"Done by: {task['done_by']}\n"
        f"Date: {task['done_date']}"
    )


async def delete_task(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not context.args:
        await update.message.reply_text("Example:\n/delete 1")
        return

    task_id_text = context.args[0]
    if not task_id_text.isdigit():
        await update.message.reply_text("Task ID must be a number. Example:\n/delete 1")
        return

    task_id = int(task_id_text)
    tasks = load_tasks()
    filtered_tasks = [task for task in tasks if task.get("id") != task_id]

    if len(filtered_tasks) == len(tasks):
        await update.message.reply_text("Task not found.")
        return

    save_tasks(filtered_tasks)
    await update.message.reply_text(f"🗑 Task #{task_id} deleted.")


def main() -> None:
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("task", add_task))
    app.add_handler(CommandHandler("tasks", show_tasks))
    app.add_handler(CommandHandler("remaining", remaining_tasks))
    app.add_handler(CommandHandler("done", done_task))
    app.add_handler(CommandHandler("delete", delete_task))

    app.run_polling()


if __name__ == "__main__":
    main()
