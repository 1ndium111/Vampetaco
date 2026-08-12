import tkinter as tk
from PIL import Image, ImageTk

janela = tk.Tk()
janela.title("Vampetaço")

imagem_pil = Image.open("vampeta.jpg")
imagem_tk = ImageTk.PhotoImage(imagem_pil)

largura, altura = imagem_pil.size

canvas = tk.Canvas(janela, width=largura, height=altura)
canvas.pack(padx=10, pady=10)

canvas.create_image(0, 0, image=imagem_tk, anchor="nw")

janela.mainloop()