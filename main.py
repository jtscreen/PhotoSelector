from tkinter import *
from tkinterdnd2 import *
from tkinter import filedialog
import tkinter as tk
from PIL import Image, ImageTk
import os

window = Tk()
window.title("Photo Sorter")
window.geometry("600x600")

icon = PhotoImage(file='logo.png')
window.iconphoto(True, icon)

# List to store file paths
image_paths = []
like = []
dislike = []
history = []
current_list = []
round_counter = 0
current_index = 0    

def upload_images():
    global image_paths, current_index
    image_paths = []

    selections = filedialog.askopenfilenames(
        title="Select images or folders",
        filetypes=[("Images or Folders", "*")]   
    )

    if not selections:
        return
    
    for path in selections:
        if os.path.isdir(path):
            for name in os.listdir(path):
                if name.lower().endswith((".png", ".jpg", ".jpeg", ".gif", ".bmp", ".heic")):
                    image_paths.append(os.path.join(path, name))
        else:
            if path.lower().endswith((".png", ".jpg", ".jpeg", ".gif", ".bmp", ".heic")):
                image_paths.append(path)
    
    if image_paths:
        current_index = 0
        show_image()

    print("Loaded:", image_paths)

def show_image():
    global current_index

    if not image_paths:
        return
    
    file_path = image_paths[current_index]
    folder = image_paths[current_index]

    try:
        img = Image.open(file_path)
        img.thumbnail((400, 400))  
        photo = ImageTk.PhotoImage(img)
        image_label.config(image=photo)
        image_label.image = photo  # keep reference
        filename_label.config(text=f"{current_index+1} / {len(image_paths)} — {file_path.split('/')[-1]}")
    except Exception as e:
        window.showerror("Error", f"Could not open image: {e}")

def like_image():
    global current_index
    global like

    if current_index < len(image_paths) - 1:
        like.append(image_paths[current_index])
        history.append(('like', current_index))
        current_index += 1
        show_image()
    else:
        like.append(image_paths[current_index])
        history.append(('like', current_index))
        current_index += 1
        next_button.pack()

def dislike_image():
    global current_index
    global dislike

    if current_index >= 0 and current_index < len(image_paths) - 1:
        dislike.append(image_paths[current_index])
        history.append(('dislike', current_index))
        current_index += 1
        show_image()
    else:
        dislike.append(image_paths[current_index])
        history.append(('dislike', current_index))
        current_index += 1
        next_button.pack()

def undo():
    global current_index, next_button

    if not history:
        print("Nothing to undo.")
        return

    action, array = history.pop()

    if action == "like":
        like.remove(image_paths[array])
    else:
        dislike.remove(image_paths[array])

    current_index = max(0, array)
    show_image()
    
    next_button.pack_forget()

def end_of_round():
    global image_paths, current_index, round_counter

    if current_index >= len(image_paths)-1:
        print(f"\nRound {round_counter} completed.")
        print("Liked images:", like)
        print("Disliked images:", dislike)
        print("----")

def clear_all():
    global image_paths, like, dislike, history, current_index, round_counter, next_button

    image_paths = like
    print("Starting new round with images:", image_paths)
    like = []
    dislike = []
    history = []
    current_index = 0
    round_counter += 1
    next_button.pack_forget()
    show_image()
    print("Cleared all selections.")
    print("Round: ", round_counter)
    print("Images to sort:", image_paths)
    print("Image count:", len(image_paths))

def reset_app():
    global image_paths, like, dislike, history, current_index, round_counter

    image_paths = []
    like = []
    dislike = []
    history = []
    current_index = 0
    round_counter = 0
    image_label.config(image='')
    filename_label.config(text='')
    next_button.pack_forget()
    print("Application reset.")
    

upload_button = tk.Button(window, text="Upload Images", command=upload_images)
upload_button.pack(pady=10)

# Navigation buttons
nav_frame = tk.Frame(window)
nav_frame.pack(pady=5)

dislike_button = tk.Button(nav_frame, text="<< Leave", command=dislike_image)
dislike_button.grid(row=0, column=0, padx=5)

like_button = tk.Button(nav_frame, text="Keep >>", command=like_image)
like_button.grid(row=0, column=1, padx=5)

undo_button = tk.Button(window, text="Undo", command=undo)
undo_button.pack(pady=5)

next_button = tk.Button(window, text=(f"Start Round {round_counter + 2}"), command=clear_all)

filename_label = tk.Label(window, text="", wraplength=500)
filename_label.pack(pady=5)

image_label = tk.Label(window)
image_label.pack(pady=10)

reset_button = tk.Button(window, text="Reset Application", command=reset_app)
reset_button.pack(pady=10) 

window.mainloop()
