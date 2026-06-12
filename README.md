# DevPulse CLI

> Lightweight CLI for managing projects, tasks and users using local JSON storage.

## Overview

DevPulse CLI is a small command-line tool to create and manage projects, tasks, and users. It stores data in the `data/` directory as JSON files and defines domain models in the `models/` package.

## Requirements

- Python 3.10+ (virtualenv recommended)
- Install dependencies:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Project layout

- `main.py` — CLI entrypoint
- `data/` — JSON storage (`projects.json`, `users.json`)
- `models/` — data models (`project.py`, `task.py`, `user.py`)
- `utils/` — helpers (storage, etc.)

## Quick start

- Add a task:

```bash
python main.py add-task --title "Take the assistants for a treat" --project 1 --assign 2
```

- List projects / tasks: run `python main.py --help` to see available commands.

## Notes

- This project uses simple file-based JSON storage located in `data/`.
- Edit or inspect `data/projects.json` and `data/users.json` to view persisted data.

## Contributing

Feel free to open issues or submit pull requests. For small scripts, keep changes focused and minimal.

## License

MIT-style (add a LICENSE file if you want an explicit license).
