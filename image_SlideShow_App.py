import tkinter as tk
from PIL import Image, ImageTk
import requests
from io import BytesIO

root = tk.Tk()

image_urls = [
    "https://picsum.photos/800/600?random=1",
    "https://picsum.photos/800/600?random=2",
    "https://picsum.photos/800/600?random=3"
]

images = []

for url in image_urls:
    response = requests.get(url)
    img = Image.open(BytesIO(response.content))
    img = img.resize((400, 300))
    images.append(ImageTk.PhotoImage(img))

label = tk.Label(root)
label.pack()

index = 0

def update():
    global index
    label.config(image=images[index])
    index = (index + 1) % len(images)
    root.after(2000, update)

tk.Button(root, text="Start", command=update).pack()

root.mainloop()