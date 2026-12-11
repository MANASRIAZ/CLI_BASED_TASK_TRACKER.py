from models import Task
from storage import load_tasks, save_tasks


def get_next_id(tasks):
    if not tasks:
        return 1
    return max(t.task_id for t in tasks) + 1


def show_menu():
    print("\n=== Task & Notes Tracker ===")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Mark Task Done")
    print("4. View Pending & Unique Tags")
    print("5. Save & Exit")


def main():
    tasks = load_tasks()

    while True:
        show_menu()
        choice = input("Choose option (1-5): ").strip()

        if choice == "1":
            title = input("Task title: ").strip()
            tag = input("Tag (default 'general'): ").strip() or "general"
            if not title:
                print("Title khali nahi ho sakta.")
                continue
            new_task = Task(get_next_id(tasks), title, tag)
            tasks.append(new_task)
            print("Task add ho gaya.")

        elif choice == "2":
            if not tasks:
                print("\nAbhi koi task nahi hai.")
            else:
                print("\n--- Tasks ---")
                for t in tasks:
                    status = "x" if t.done else " "
                    print(f"[{status}] #{t.task_id}: {t.title} ({t.tag})")
            input("\nEnter dabao menu pe wapas jane ke liye...")

        elif choice == "3":
            try:
                target_id = int(input("Task ID likho jo complete karna hai: "))
            except ValueError:
                print("Please valid number likho.")
                continue

            if target_id <= 0:
                print("Task ID positive number (1 ya us se bara) hona chahiye.")
                continue

            found = False
            for t in tasks:
                if t.task_id == target_id:
                    found = True
                    if t.done:
                        print(f"Task #{target_id} pehle se complete hai.")
                    else:
                        t.mark_done()
                        print(f"Task #{target_id} complete mark ho gaya.")
                    break

            if not found:
                print("Is ID ka koi task nahi mila.")

        elif choice == "4":
            pending = [t for t in tasks if not t.done]
            unique_tags = {t.tag for t in tasks}

            print(f"Pending tasks: {len(pending)}")
            for t in pending:
                print(f"  - #{t.task_id}: {t.title} ({t.tag})")

            print(
                "Unique tags:",
                ", ".join(sorted(unique_tags)) if unique_tags else "None",
            )

        elif choice == "5":
            if save_tasks(tasks):
                print("Data tasks.json mein save ho gaya. Allah Hafiz!")
            else:
                print("Warning: Data file mein save nahi ho saka.")
            break

        else:
            print("Ghalat option—1 se 5 ke darmiyan number chuno.")


if __name__ == "__main__":
    main()