import json
from math import ceil


def parse_line(line):
    parts = line.rstrip("\n").split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")

    name = parts[0].strip()
    books_str = parts[1].strip()

    if not books_str.isdigit():
        raise ValueError("books must be a whole number")

    books = int(books_str)
    if books < 1 or books > 50:
        raise ValueError("books must be from 1 to 50")

    return (name, books)


def shelves_needed(books):
    return ceil(books / 25)


def load_totals(filename):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


totals = load_totals("totals.json")

lines = []
found = True
try:
    with open("today.csv", "r") as f:
        f.readline()  
        for line in f:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found = False

if found:

    accepted = 0
    rejected = 0
    today_books = 0
    errors = []

    for line_num, line in enumerate(lines, start=2):
        if line.strip() == "":
            continue

        try:
            donor, books = parse_line(line)
            totals[donor] = totals.get(donor, 0) + books
            today_books += books
            accepted += 1
        except ValueError as error:
            rejected += 1
            errors.append(f"line {line_num}: {error}")

    with open("errors.txt", "w") as f:
        for err in errors:
            f.write(err + "\n")

    
    with open("totals.json", "w") as f:
        json.dump(totals, f, indent=2)

    
    with open("history.txt", "a") as f:
        f.write(f"{accepted} accepted, {rejected} rejected, {today_books} books\n")

    print(f"Accepted donations: {accepted}")
    print(f"Rejected donations: {rejected}")
    print(f"Books today: {today_books}")
    print(f"Shelves needed: {shelves_needed(today_books)}")

    if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        for name, total in totals.items():
            print(f"  {name}: {total}")

        top_donor = ""
        top_books = -1
        for name, total in totals.items():
            if total > top_books:
                top_books = total
                top_donor = name

        print(f"Top donor: {top_donor} ({top_books} books)")
