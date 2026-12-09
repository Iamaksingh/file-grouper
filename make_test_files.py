# Helper script: creates a practice folder full of empty dummy files.
# Run it again any time to reset your test. (This one is provided complete:
# it's test setup, not the project itself.)

import shutil
from pathlib import Path

TEST_DIR = Path("test_folder")

FILES = [
    "resume.pdf", "notes.docx", "report.PDF",       # Documents (note the uppercase .PDF)
    "photo.jpg", "screenshot.png",                   # Images
    "project.zip", "backup.rar",                     # Archives
    "script.py", "index.html",                       # Code
    "movie.mp4",                                     # Videos
    "random.xyz",                                    # Other
    "README",                                        # no extension at all -> Other
]

# Start clean every time
if TEST_DIR.exists():
    shutil.rmtree(TEST_DIR)
TEST_DIR.mkdir()

for name in FILES:
    (TEST_DIR / name).touch()     # touch() creates an empty file

# A subfolder that already exists: the grouper must SKIP it, not move it
(TEST_DIR / "old_stuff").mkdir()

# A clash test: Images/photo.jpg already exists, so the new photo.jpg
# must become "photo (1).jpg" instead of overwriting it
(TEST_DIR / "Images").mkdir()
(TEST_DIR / "Images" / "photo.jpg").touch()

print(f"Created {len(FILES)} files in {TEST_DIR.resolve()}")
