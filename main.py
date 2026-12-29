import ctypes
import customtkinter as ctk
import time
from pynput import keyboard
import threading
from pathlib import Path


clicking = False
user32 = ctypes.windll.user32
cps = 500

def click():
    user32.mouse_event(0x0002, 0, 0, 0, 0)  # Left down
    user32.mouse_event(0x0004, 0, 0, 0, 0)  # Left up

def click_loop():
    while clicking:
        click()
        time.sleep(1 / cps)


def app():
    def on_release(key):
        if key == keyboard.Key.f6:
            app.after(0, start_btn_click)

    def cps_slider_changed(value):
        global cps
        label.configure(text=f"Clicks per second: {int(value)}")
        cps = value

    def start_btn_click():
        global clicking
        if clicking:
            clicking = False
            button.configure(text="Start Clicking (F6)")
        else:
            clicking = True
            thread = threading.Thread(target=click_loop, daemon=True)
            thread.start()
            button.configure(text=f"Stop Clicking (F6)")


    ctk.set_appearance_mode("dark")

    black = "#000000"
    green = "#39FF14"
    dark_green = "#123A16"

    app = ctk.CTk()
    app.iconbitmap(str(Path(__file__).with_name("icon.ico")))
    app.title("Hack Clicker")
    app.geometry("400x300")
    app.configure(fg_color=black)

    terminal_font = ctk.CTkFont(family="Consolas", size=15)
    title_font = ctk.CTkFont(family="Consolas", size=26, weight="bold")

    title = ctk.CTkLabel(
        app, text="> HACK CLICKER", font=title_font, text_color=green
    )
    title.pack(pady=(30, 16))

    label = ctk.CTkLabel(
        app,
        text=f"Clicks per second: {int(cps)}",
        font=terminal_font,
        text_color=green,
    )
    label.pack(pady=8)

    interval = ctk.CTkSlider(
        app,
        from_=1,
        to=1000,
        number_of_steps=999,
        command=cps_slider_changed,
        width=260,
        fg_color=dark_green,
        progress_color=green,
        button_color=green,
        button_hover_color="#8AFF70",
    )
    interval.set(cps)
    interval.pack(pady=12)

    button = ctk.CTkButton(
        app,
        text="Start Clicking (F6)",
        command=start_btn_click,
        font=terminal_font,
        text_color=green,
        fg_color=black,
        hover_color=dark_green,
        border_color=green,
        border_width=1,
        corner_radius=0,
        width=220,
        height=40,
    )
    button.pack(pady=20)

    app.mainloop()


if __name__ == "__main__":
    app()