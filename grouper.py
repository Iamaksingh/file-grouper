"""
File Grouper: sorts the files in a folder into subfolders by type.

Usage (once finished):
    python grouper.py test_folder --dry-run     # show the plan, move nothing
    python grouper.py test_folder               # move the files
    python grouper.py test_folder --undo        # put everything back

How to work through this file:
    - Do the steps IN ORDER (Step 1 → Step 6).
    - Each function has a TODO, hints, and a ✅ CHECK telling you how to test it.
    - Replace each `pass` / `...` with your code. Don't delete the docstrings.
    - Predict the output before running. Say "check" to me after each step.
"""

import argparse
import json
import shutil
import sys
from pathlib import Path

LOG_NAME = ".grouper_log.json"


# ─────────────────────────────────────────────────────────────
# STEP 1: Category map  (concepts: dicts, loops, string methods)
# ─────────────────────────────────────────────────────────────

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf",".docx",".PDF"],
    "Archives": [".rar",".zip"],
    "Code": [".py",".js",".ts",".cpp",".html"],
    "videos": [".mkv",".mp4"]
}


def get_category(extension):
    extension = extension.lower()
    for category,ext in CATEGORIES.items():
        if extension in ext:    
            return category


# ─────────────────────────────────────────────────────────────
# STEP 2: Scan the folder and make a plan  (concepts: pathlib, tuples, lists)
# ─────────────────────────────────────────────────────────────
#
# pathlib crash course (similar to Node's `path` module, but methods live on the object):
#     p = Path("test_folder/resume.pdf")
#     p.name      -> "resume.pdf"
#     p.stem      -> "resume"
#     p.suffix    -> ".pdf"
#     p.is_file() -> True / False
#     p.is_dir()  -> True / False
#     folder / "Images"   -> joins paths (yes, the / operator!)
#     folder.iterdir()    -> everything inside the folder (files AND subfolders)


def plan_moves(folder):
    pass

# ✅ CHECK Step 2: run make_test_files.py first, then at the bottom:
#     for src, dst in plan_moves(Path("test_folder")):
#         print(src.name, "->", dst.name)
#   Expected: 12 lines, no "old_stuff", no "Images" folder itself in the list.
#   Question to answer before running: what will README's destination be, and why?


# ─────────────────────────────────────────────────────────────
# STEP 3: Dry run + summary  (concepts: dict counting, f-string formatting)
# ─────────────────────────────────────────────────────────────


def print_plan(plan):
    """
    Print each planned move and a summary. MOVES NOTHING.

    Expected output format:
        [DRY RUN] resume.pdf       → Documents/
        [DRY RUN] photo.jpg        → Images/
        ...
        Summary: 12 files would move (Documents: 3, Images: 2, ...)

    HINTS:
      - Count per category with a dict: counts[name] = counts.get(name, 0) + 1
        (.get(key, default) returns the default when the key is missing,
         instead of crashing like counts[name] would)
      - Align columns with f-string padding: f"{src.name:<16}" pads to 16 characters.
      - Build the summary part with ", ".join(...) over a list of "Name: n" strings.
    """
    # TODO
    pass


# ─────────────────────────────────────────────────────────────
# STEP 4: Move safely  (concepts: while loops, shutil, try/except)
# ─────────────────────────────────────────────────────────────


def safe_destination(dest_folder, filename):
    """
    Return a path inside dest_folder that does NOT already exist.

    If dest_folder/photo.jpg is free     -> dest_folder/photo.jpg
    If it's taken                        -> dest_folder/photo (1).jpg
    If that's taken too                  -> dest_folder/photo (2).jpg   ...and so on

    HINTS:
      - Build the first candidate: dest_folder / filename
      - Path(filename).stem and Path(filename).suffix split the name for you.
      - A `while candidate.exists():` loop with a counter.
    """
    # TODO
    pass


def move_files(folder, plan):
    """
    Actually move the files. Return the undo log: a list of dicts
        [{"from": "test_folder/photo.jpg", "to": "test_folder/Images/photo (1).jpg"}, ...]

    For each (src, dest_folder) in the plan:
      1. make sure dest_folder exists:  dest_folder.mkdir(exist_ok=True)
      2. get a safe target path with safe_destination()
      3. shutil.move(src, target)
      4. record the move in the log (use str(path); JSON can't store Path objects)
      5. print a line like:  moved resume.pdf → Documents/

    ERROR HANDLING:
      - Wrap steps 2–4 in try/except PermissionError (file open in another program).
        Print "⚠️ skipped <name>: in use" and CONTINUE with the next file.
        Question: why should a skipped file NOT be added to the undo log?
    """
    # TODO
    pass


# ─────────────────────────────────────────────────────────────
# STEP 5: Undo log  (concepts: JSON file I/O, with-statement)
# ─────────────────────────────────────────────────────────────
#
# Reading/writing JSON:
#     with open(path, "w") as f:      # "with" closes the file automatically,
#         json.dump(data, f, indent=2)  # even if an error happens
#
#     with open(path) as f:
#         data = json.load(f)


def save_log(folder, log):
    """Write the log list to folder/LOG_NAME as JSON."""
    # TODO
    pass


def undo(folder):
    """
    Read folder/LOG_NAME and move every file back ("to" -> "from").
    Then delete the log file:  log_path.unlink()

    Edge cases to handle:
      - No log file? Print "Nothing to undo." and return.
      - Should you undo in the same order, or reversed? (Think about the
        photo.jpg / "photo (1).jpg" case. Does the order matter here? Decide, then explain to me.)

    Bonus: remove category folders that are now empty.
      (Careful: Images/ existed BEFORE the run with a file in it, so it must stay.)
    """
    # TODO
    pass


# ─────────────────────────────────────────────────────────────
# STEP 6: Command-line interface  (concepts: argparse, sys.exit)
# ─────────────────────────────────────────────────────────────


def main():
    parser = argparse.ArgumentParser(description="Group files in a folder by type.")
    parser.add_argument("folder", help="folder to organize")
    # TODO: add the --dry-run flag   hint: action="store_true"
    # TODO: add the --undo flag

    args = parser.parse_args()
    folder = Path(args.folder)

    # TODO: if the folder doesn't exist or isn't a directory:
    #       print a friendly ❌ message and sys.exit(1)   (no traceback!)

    # TODO: the flow:
    #   if --undo        -> undo(folder)
    #   elif --dry-run   -> print_plan(plan_moves(folder))
    #   else             -> plan, move, save log, print "Moved N files. Undo log saved to ..."
    #   Note: argparse turns --dry-run into args.dry_run (dash -> underscore)
    #
    #   Edge case: what should happen if the plan is empty (folder already organized)?


# This block runs only when the file is executed directly (python grouper.py ...),
# NOT when it's imported by another file. JS equivalent: `if (require.main === module)`.
if __name__ == "__main__":
    main()
