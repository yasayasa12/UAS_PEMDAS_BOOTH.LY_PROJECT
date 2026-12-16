import customtkinter as ctk
from config import BG
from imaging import build_frames
from pages.home import Home
from pages.choose_frame import Choose
from pages.studio_camera import Studio
from pages.result import Result
from pages.gallery import Gallery


class App(ctk.CTk):
    def __init__(s):
        super().__init__()
        s.title("booth.ly")
        s.geometry("1100x740")
        s.minsize(1000, 700)
        s.configure(fg_color=BG)
        s.frames, s.photos, s.cur = build_frames(), [None] * 4, None
        s.frame = s.frames[0]
        s.pages = {c.__name__: c(s) for c in (Home, Choose, Studio, Result, Gallery)}
        s.show("Home")

    def show(s, name):
        if s.cur:
            s.cur.pack_forget()
            s.cur.on_hide()
        s.cur = s.pages[name]
        s.cur.pack(fill="both", expand=True)
        s.cur.on_show()


if __name__ == "__main__":
    ctk.set_appearance_mode("light")
    App().mainloop()