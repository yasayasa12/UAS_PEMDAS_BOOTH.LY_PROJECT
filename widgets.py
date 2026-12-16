import customtkinter as ctk
from config import *


def cimg(im, h):
    return ctk.CTkImage(im, size=(round(im.width * h / im.height), h))


def btn(p, t, c, ghost=False, **k):
    k.setdefault("height", 40)  # tinggi default; bisa diganti lewat btn(..., height=...)
    return ctk.CTkButton(p, text=t, command=c, corner_radius=20, font=(SANS, 14),
                         fg_color="transparent" if ghost else DEEP, hover_color=PINK,
                         text_color=TXT if ghost else "white", border_width=2 if ghost else 0,
                         border_color=DEEP, **k)


class Page(ctk.CTkFrame):
    def __init__(s, app):
        super().__init__(app, fg_color=BG)
        s.app = app
        s.build()

    def header(s, title):
        btn(s, "← Back", lambda: s.app.show(s.back), ghost=True, width=90).place(x=24, y=20)
        ctk.CTkLabel(s, text=title, font=(SERIF, 30, "bold"), text_color=TXT).pack(pady=(20, 10))

    def on_show(s): pass
    def on_hide(s): pass