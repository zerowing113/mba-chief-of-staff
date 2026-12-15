"""Manage private Markdown tasks and generate seven-day plans. No network calls."""
import argparse
from datetime import date, timedelta
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
MODULES = ["academics", "recruiting", "networking", "campus", "personal"]


def private(root, name):
    path = root / name
    if path.resolve() != path or root not in path.parents:
        raise ValueError("Choose a plain file in this workspace")
    return path


def tasks(root):
    folder = private(root, "Memory/Tasks")
    for file in sorted(folder.glob("*.md")):
        text = private(root, "Memory/Tasks/" + file.name).read_text(encoding="utf-8")
        lines = text.splitlines()
        if not lines or not re.fullmatch(r"- \[[ xX]\] .+", lines[0]):
            raise ValueError("Check task format in " + file.name)
        fields = dict(row.rstrip().split(" = ", 1) for row in lines[1:6] if " = " in row)
        yield {"id": file.stem, "done": lines[0][3].lower() == "x", "title": lines[0][6:],
               "date": date.fromisoformat(fields["Due"]), "source": fields["Source"],
               "next": fields["Next"], "area": fields["Area"]}


def taskfile(root, key):
    if not re.fullmatch("[a-z][a-z0-9-]{0,63}", key):
        raise ValueError("Use a lowercase task ID beginning with a letter")
    return private(root, "Memory/Tasks/" + key + ".md")


def capture(root, key, due, area, title, action, source):
    path = taskfile(root, key)
    if area not in MODULES or any(not s.strip() or len(s.splitlines()) != 1 or "\n" in s or "\r" in s
                                  for s in (title, action, source)):
        raise ValueError("Use one line per field and a known area")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as handle:
        handle.write(f"- [ ] {title}\n\nDue = {due.isoformat()}  \nArea = {area}  \nNext = {action}  \nSource = {source}\n")


def complete(root, key):
    path = taskfile(root, key)
    data = path.read_text(encoding="utf-8")
    if data.startswith("- [ ] "):
        path.write_text("- [x] " + data[6:], encoding="utf-8")
    elif not data.startswith(("- [x] ", "- [X] ")):
        raise ValueError("Check task before marking complete")


def brief(root, today):
    end = today + timedelta(days=6)
    active = sorted((t for t in tasks(root) if not t["done"] and t["date"] <= end),
                    key=lambda t: (t["date"], t["id"]))
    result = [f"# Week of {today} through {end}", "", "Based on recorded tasks. Check live sources for changes.", ""]
    for heading, group in (("Start here", active[:3]), ("Also due", active[3:])):
        if not group:
            continue
        result.extend(["## " + heading, ""])
        for t in group:
            flag = "Overdue" if t["date"] < today else "Due"
            result.append(f'- **{flag} {t["date"]}** · {t["title"]} ({t["area"]})  ')
            result.append(f'  {t["next"]} · {t["source"]}  ')
            result.append(f'  [Task](../Memory/Tasks/{t["id"]}.md)')
        result.append("")
    if not active:
        result.append("No open tasks recorded for this window. Add a commitment or check a course source.")
    return "\n".join(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="cmd", required=True)
    add = commands.add_parser("add")
    add.add_argument("id")
    add.add_argument("due", type=date.fromisoformat)
    add.add_argument("area", choices=MODULES)
    for field in ("title", "action", "source"):
        add.add_argument(field)
    commands.add_parser("done").add_argument("id")
    view = commands.add_parser("brief")
    view.add_argument("today", type=date.fromisoformat, help="Kellogg calendar date YYYY-MM-DD")
    view.add_argument("--save", action="store_true")
    args = parser.parse_args()
    try:
        if args.cmd == "add":
            capture(ROOT, args.id, args.due, args.area, args.title, args.action, args.source)
        elif args.cmd == "done":
            complete(ROOT, args.id)
        else:
            report = brief(ROOT, args.today)
            if args.save:
                path = private(ROOT, f"06-Daily-Briefings/{args.today}.md")
                with path.open("x", encoding="utf-8") as handle:
                    handle.write(report + "\n")
            print(report)
    except (OSError, ValueError, KeyError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
