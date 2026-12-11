import os
import tkinter as tk
from urllib.request import urlopen

URL_DESIGNER = "https://drive.usercontent.google.com/download?id=1raCN5-vbKY8b0Q4YhDm4jggpXixM2XGh&export=download&confirm=t"
URL_RPO = "https://drive.usercontent.google.com/download?id=1ga7AvClOduwaxHcIPy0UyQ15ttelMT-k&export=download&confirm=t"

programms = ["Paint.NET", "Canva", "Figma", "Krita (x64)", "draw.io", "GitHubDesktop", "PyCharm", "Python", "Microsoft VS Code"]
found_programs = []

def search_programs():
    paths_to_check = [
        r"C:\Program Files",
        r"C:\Program Files (x86)",
        os.environ["LOCALAPPDATA"],
        os.path.join(os.environ["LOCALAPPDATA"], "Programs")
    ]
      
    for path in paths_to_check:
        if os.path.exists(path):
            folders = os.listdir(path)
            for prog in programms:
                if prog in folders:
                    found_programs.append(prog)

    if found_programs:  
        print("Найденные установленные программы:")
        for prog in found_programs:
            print(prog)
    else:
        print("Программы из списка не найдены.")

def download_zip(url, filename=""):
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

btn_check = tk.Button(
    root,
    text="Посмотреть уже установленные",
    command = search_programs,
    bg="#FF8C00",
    fg="white",
    activebackground="#E07B00",
    activeforeground="white",
    font=("Arial", 11),
    width=25,
    height=2,
)
btn_check.pack(pady=15)

btn_designer = tk.Button(
    root,
    text="ПО для дизайнеров",
    command=open_designer_window,
    bg="#FF8C00",
    fg="white",
    activebackground="#E07B00",
    activeforeground="white",
    font=("Arial", 11),
    width=22,
    height=2,
)
btn_designer.pack(pady=8)

btn_rpo = tk.Button(
    root,
    text="ПО для РПО",
    command=open_rpo_window,
    bg="#FF8C00",
    fg="white",
    activebackground="#E07B00",
    activeforeground="white",
    font=("Arial", 11),
    width=22,
    height=2,
)
btn_rpo.pack(pady=8)

root.mainloop()