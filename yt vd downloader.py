import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import yt_dlp
import threading

# ---------------- DOWNLOAD FUNCTION ---------------- #
def download_video():
    url = url_entry.get()
    save_path = path_label["text"]

    if not url:
        messagebox.showerror("Error", "Please enter a YouTube URL")
        return

    if save_path == "":
        messagebox.showerror("Error", "Please select a folder")
        return

    # Run download in separate thread (prevents UI freezing)
    threading.Thread(target=start_download, args=(url, save_path)).start()

def start_download(url, save_path):
    try:
        status_label.config(text="Downloading...", fg="yellow")

        ydl_opts = {
            'outtmpl': f'{save_path}/%(title)s.%(ext)s',
            'progress_hooks': [progress_hook]
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        status_label.config(text="Download Complete ✅", fg="green")

    except Exception as e:
        messagebox.showerror("Error", str(e))

# ---------------- PROGRESS BAR ---------------- #
def progress_hook(d):
    if d['status'] == 'downloading':
        try:
            percent = float(d['_percent_str'].replace('%', '').strip())
            progress_bar['value'] = percent
            root.update_idletasks()
        except:
            pass

# ---------------- BROWSE FOLDER ---------------- #
def browse_folder():
    folder = filedialog.askdirectory()
    path_label.config(text=folder)

# ---------------- UI ---------------- #
root = tk.Tk()
root.title("YouTube Video Downloader")
root.geometry("500x380")
root.config(bg="#0f172a")

# Title
tk.Label(root, text="🎬 YouTube Downloader",
         font=("Segoe UI", 16, "bold"),
         bg="#0f172a", fg="white").pack(pady=10)

# URL Entry
url_entry = tk.Entry(root, width=50, font=("Segoe UI", 11))
url_entry.pack(pady=10)

# Folder Button
tk.Button(root, text="Select Folder",
          command=browse_folder,
          bg="#6366f1", fg="white").pack()

# Path Label
path_label = tk.Label(root, text="", bg="#0f172a", fg="lightgray")
path_label.pack(pady=5)

# Progress Bar
progress_bar = ttk.Progressbar(root, orient="horizontal",
                               length=400, mode="determinate")
progress_bar.pack(pady=20)

# Download Button
tk.Button(root, text="Download Video",
          font=("Segoe UI", 12, "bold"),
          bg="#22c55e", fg="white",
          command=download_video).pack(pady=10)

# Status Label
status_label = tk.Label(root, text="", bg="#0f172a", fg="white")
status_label.pack()

root.mainloop()