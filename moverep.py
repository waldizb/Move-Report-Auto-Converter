import time
import re
import os
from datetime import datetime
import pandas as pd
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


# ---------- ROOM EXTRACTION ----------
def extract_room(summary: str) -> str:
    if not isinstance(summary, str):
        return ""
    match = re.search(r"to\s+([A-Za-z0-9]+)", summary)
    if match:
        return match.group(1)
    return ""


# ---------- CONVERSION LOGIC ----------
def convert_grid_to_report(csv_path: str):
    print(f"\n📄 Detected new file: {csv_path}")
    print("⏳ Processing...")

    df = pd.read_csv(csv_path, encoding="utf-8-sig")

    new_df = pd.DataFrame({
        "Display Id": df["Display Id"],
        "Customer full name": df["Customer full name"].astype(str).str.upper(),
        "Summary": df["Summary"],
        "Room": df["Summary"].apply(extract_room),
        "Target date": df["Target date"]
    })

    # Extract date from filename
    date_match = re.search(r"(\d{4}-\d{2}-\d{2})", csv_path)
    date_str = date_match.group(1) if date_match else datetime.now().strftime("%Y-%m-%d")

    out_path = os.path.join(
        os.path.dirname(csv_path),
        f"{date_str}_Report.xlsx"
    )

    new_df.to_excel(out_path, index=False)

    print(f"✔ Report created: {out_path}\n")


# ---------- WATCHDOG HANDLER ----------
class CSVHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory and event.src_path.lower().endswith(".csv"):
            convert_grid_to_report(event.src_path)


# ---------- MAIN WATCH FUNCTION ----------
def start_watching(folder_path: str):
    print(f"👀 Watching folder: {folder_path}")
    print("Drop new Grid Data CSV files here to auto‑convert.\n")

    event_handler = CSVHandler()
    observer = Observer()
    observer.schedule(event_handler, folder_path, recursive=False)
    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("🛑 Folder watching stopped.")
    observer.join()


# ---------- ENTRY POINT ----------
if __name__ == "__main__":
    watch_folder = "C:\\MoveReports\\input_folder"  # change this to your preferred watching folder
    os.makedirs(watch_folder, exist_ok=True)
    start_watching(watch_folder)