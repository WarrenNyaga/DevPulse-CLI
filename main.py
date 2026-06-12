import argparse
from tabulate import tabulate
from utils.storage import load_data
from models.user import User
from models.project import Project
from models.task import Task

def main():
    parser = argparse.ArgumentParser(description="DevPulse: Command-Line Project Management Tool")
    subparsers = parser.add_subparsers(dest="command", help="Available subcommands")

    # 1. add-user
    parser_user = subparsers.add_parser("add-user", help="Register a new team member")
    parser_user.add_argument("--name", required=True, help="User name")
    parser_user.add_argument("--email", required=True, help="User email address")

    # 2. list-users
    subparsers.add_parser("list-users", help="Display all registered users")

    # 3. add-project
    parser_proj = subparsers.add_parser("add-project", help="Create a new project workspace")
    parser_proj.add_argument("--title", required=True, help="Project title")
    parser_proj.add_argument("--desc", required=True, help="Project description summary")
    parser_proj.add_argument("--owner", required=True, type=int, help="Owner User ID")

    # 4. add-task
    parser_task = subparsers.add_parser("add-task", help="Create and assign a project task")
    parser_task.add_argument("--title", required=True, help="Task description")
    parser_task.add_argument("--project", required=True, type=int, help="Project ID")
    parser_task.add_argument("--assign", required=True, type=int, help="Assigned User ID")

    args = parser.parse_args()

    try:
        if args.command == "add-user":
            user = User.create(args.name, args.email)
            print(f"✨ Success! Created {user}")

        elif args.command == "list-users":
            users = load_data("users.json")
            if not users:
                print("No users found.")
            else:
                print("\n👥 DEVPULSE TEAM MEMBERS")
                print(tabulate(users, headers="keys", tablefmt="fancy_grid"))

        elif args.command == "add-project":
            project = Project.create(args.title, args.desc, args.owner)
            print(f"📁 Success! Created {project}")

        elif args.command == "add-task":
            task = Task.create(args.title, args.project, args.assign)
            print(f"✅ Success! Created {task}")
            
        else:
            parser.print_help()

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()