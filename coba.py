import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3


conn = sqlite3.connect("nilai_siswa.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS nilai_siswa(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama_siswa TEXT,
        biologi INTEGER,
        fisika INTEGER,
        inggris INTEGER,
        prediksi_fakultas TEXT
    )
""")

conn.commit()


def submit_data():
    nama = entry_nama.get()
    bio = int(entry_bio.get())
    fis = int(entry_fis.get())
    ing = int(entry_ing.get())
 
    if bio > fis and bio > ing:
        prediksi = "Kedokteran"
    elif fis > bio and fis > ing:
        prediksi = "Teknik"
    elif ing > bio and ing > fis:
        prediksi = "Bahasa"
    else:
        prediksi = "Nilai Sama / Tidak Bisa Diprediksi"

    cursor.execute("""
        INSERT INTO nilai_siswa (nama_siswa, biologi, fisika, inggris, prediksi_fakultas)
        VALUES (?, ?, ?, ?, ?)
    """, (nama, bio, fis, ing, prediksi))

    conn.commit()

    messagebox.showinfo("Sukses", f"Data berhasil disimpan!\nPrediksi: {prediksi}")

    entry_nama.delete(0, tk.END)
    entry_bio.delete(0, tk.END)
    entry_fis.delete(0, tk.END)
    entry_ing.delete(0, tk.END)


window = tk.Tk()
window.title("Prediksi Fakultas Siswa")
window.geometry("350x300")

                
frame = ttk.Frame(window, padding=10)
frame.pack(fill="x")


ttk.Label(frame, text="Nama Siswa:").pack(anchor="w")
entry_nama = ttk.Entry(frame)
entry_nama.pack(fill="x")


ttk.Label(frame, text="Nilai Biologi:").pack(anchor="w")
entry_bio = ttk.Entry(frame)
entry_bio.pack(fill="x")


ttk.Label(frame, text="Nilai Fisika:").pack(anchor="w")
entry_fis = ttk.Entry(frame)
entry_fis.pack(fill="x")


ttk.Label(frame, text="Nilai Inggris:").pack(anchor="w")
entry_ing = ttk.Entry(frame)
entry_ing.pack(fill="x")


ttk.Button(frame, text="SUBMIT!!!", command=submit_data).pack(pady=15)

window.mainloop()