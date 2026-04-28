import tkinter as tk
from tkinter import ttk, filedialog
from tkinterdnd2 import TkinterDnD, DND_FILES
import threading

from scanner import scan_mods
from database import load_database, compare_mods
from builder import build_resourcepack

# ======================
# 全域狀態
# ======================
mods = []
db = {}
result = {}

# ======================
# UI
# ======================
root = TkinterDnD.Tk()
root.title("漢化大師 v1 - 結構版")
root.geometry("600x520")
root.attributes("-topmost", True)

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True)

# ---------- Mods Tab ----------
tab_mods = tk.Frame(notebook)
notebook.add(tab_mods, text="Mods")

status = tk.Label(tab_mods, text="拖入 mods 資料夾")
status.pack(pady=10)

def on_drop(event):
    global mods, result

    path = event.data
    mods = scan_mods(path)

    status.config(text=f"Mods: {len(mods)} 個")

    db_data = load_database()
    result = compare_mods(mods, db_data)

    info.config(
        text=f"已翻譯: {result['translated']} / 未翻譯: {result['missing']}"
    )

status.drop_target_register(DND_FILES)
status.dnd_bind("<<Drop>>", on_drop)

info = tk.Label(tab_mods, text="等待掃描...")
info.pack(pady=10)

def export():
    build_resourcepack(result)
    status.config(text="✔ 已輸出 resource pack")

btn = tk.Button(tab_mods, text="生成資源包", command=export)
btn.pack(pady=20)

# ---------- DB Tab ----------
tab_db = tk.Frame(notebook)
notebook.add(tab_db, text="資料庫")

db_list = tk.Listbox(tab_db)
db_list.pack(fill="both", expand=True)

def reload_db():
    db_list.delete(0, tk.END)
    db_data = load_database()

    for modid in db_data:
        db_list.insert(tk.END, modid)

tk.Button(tab_db, text="刷新資料庫", command=reload_db).pack()

reload_db()

# ---------- Output Tab ----------
tab_out = tk.Frame(notebook)
notebook.add(tab_out, text="輸出")

out_label = tk.Label(tab_out, text="尚未輸出")
out_label.pack(pady=20)

root.mainloop()
