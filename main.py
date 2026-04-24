import tkinter as tk
import webbrowser
import sqlite3

conn = sqlite3.connect('history.db')
conn.execute("CREATE TABLE IF NOT EXISTS history (url TEXT, time TIMESTAMP DEFAULT CURRENT_TIMESTAMP)")
conn.commit()

def search():
    query = entry.get().strip()
    if not query:
        return
    url = query if query.startswith('http') else 'https://www.google.com/search?q=' + query.replace(' ', '+')
    webbrowser.open(url)
    conn.execute("INSERT INTO history VALUES (?, CURRENT_TIMESTAMP)", (url,))
    conn.commit()
    print(f"[OPENED] {url}", flush=True)
    entry.delete(0, tk.END)

def show_history():
    print("--- HISTORY ---", flush=True)
    for row in conn.execute("SELECT time, url FROM history ORDER BY rowid DESC"):
        print(f"{row[0]} | {row[1]}", flush=True)
    print("---------------", flush=True)

root = tk.Tk()
root.title("FINDR 1.5.1 Nitrogen")
root.geometry("400x150")
root.lift()
root.attributes('-topmost', True)
root.after(100, lambda: root.attributes('-topmost', False))

entry = tk.Entry(root, width=50)
entry.pack(pady=10)
entry.bind("<Return>", lambda e: search())
entry.focus_force()

tk.Button(root, text="Search", command=search).pack()
tk.Button(root, text="Show History", command=show_history).pack(pady=5)

root.mainloop()