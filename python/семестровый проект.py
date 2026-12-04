import tkinter as tk
from urllib.request import urlopen

URL_DESIGNER = "https://drive.usercontent.google.com/download?id=1raCN5-vbKY8b0Q4YhDm4jggpXixM2XGh&export=download&confirm=t"
URL_RPO = "https://drive.usercontent.google.com/download?id=1ga7AvClOduwaxHcIPy0UyQ15ttelMT-k&export=download&confirm=t"


def download_zip(url, filename="downloaded_file.zip"):
    response = urlopen(url)
    data = response.read()
    with open(filename, "wb") as f:
        f.write(data)
    print(f"Скачивание завершено: {filename}")


def open_designer_window():
    download_zip(URL_DESIGNER, "programmy_dlya_dedigner.zip")


def open_rpo_window():
    download_zip(URL_RPO, "programmy_dlya_rpo.zip")


root = tk.Tk()
root.title("Сборник программ для профессий")
root.geometry("350x300")
root.configure(bg="#f0f0f0")

label = tk.Label(
    root,
    text="Выберите раздел программ для:",
    bg="#f0f0f0",
    font=("Arial", 12)
)
label.pack(pady=10)

btn_designer = tk.Button(
    root,
    text="для дизайнеров",
    command=open_designer_window,
    bg="#FF8C00",
    fg="white",
    activebackground="#E07B00",
    activeforeground="white",
    font=("Arial", 11, "bold"),
    width=22,
    height=2,
    relief="flat",
    cursor="hand2"
)
btn_designer.pack(pady=8)

btn_rpo = tk.Button(
    root,
    text="для РПО",
    command=open_rpo_window,
    bg="#FF8C00",
    fg="white",
    activebackground="#E07B00",
    activeforeground="white",
    font=("Arial", 11, "bold"),
    width=22,
    height=2,
    relief="flat",
    cursor="hand2"
)
btn_rpo.pack(pady=8)

root.mainloop()