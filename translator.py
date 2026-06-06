# -*- coding: utf-8 -*-
from deep_translator import GoogleTranslator
import tkinter as tk
from tkinter import ttk

languages = {
    "Auto Detect": "auto",
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "Telugu": "te",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Arabic": "ar",
    "Chinese": "zh-CN"
}

def translate():
    text = input_box.get("1.0", tk.END).strip()
    src = languages[source_var.get()]
    tgt = languages[target_var.get()]
    if not text:
        return
    result = GoogleTranslator(source=src, target=tgt).translate(text)
    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, result)
    output_box.config(state="disabled")

def clear():
    input_box.delete("1.0", tk.END)
    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.config(state="disabled")

def copy():
    root.clipboard_clear()
    root.clipboard_append(output_box.get("1.0", tk.END))
    copy_btn.config(text="Copied!")
    root.after(2000, lambda: copy_btn.config(text="Copy"))

# Main Window
root = tk.Tk()
root.title("LinguaFlow")
root.state("zoomed")
root.config(bg="#ffe6f0")

# Colors
BG      = "#ffe6f0"
DARKBOX = "#2d1b2e"
PINK    = "#ff6b9d"
PINK2   = "#c44dff"
BLUE    = "#4dc8ff"
WHITE   = "#ffffff"
MUTED   = "#999999"
BORDER  = "#ffb3d1"
FONT    = ("Segoe UI", 11)
FONT_B  = ("Segoe UI", 12, "bold")

# Title
title_frame = tk.Frame(root, bg=BG)
title_frame.pack(pady=(30, 4), fill="x")
tk.Label(title_frame, text="LinguaFlow",
         font=("Segoe UI", 26, "bold"), bg=BG, fg=PINK).pack()
tk.Label(title_frame, text="Translate across 11 languages instantly",
         font=("Segoe UI", 10), bg=BG, fg=MUTED).pack(pady=(4, 0))

# Divider
tk.Frame(root, bg=PINK, height=2).pack(fill="x", padx=80, pady=(12, 18))

# Dropdowns style
style = ttk.Style()
style.theme_use("clam")
style.configure("TCombobox",
    fieldbackground=DARKBOX, background=DARKBOX,
    foreground=WHITE, arrowcolor=PINK,
    bordercolor=BORDER, font=FONT)
style.map("TCombobox",
    fieldbackground=[("readonly", DARKBOX)],
    foreground=[("readonly", WHITE)])

drop_frame = tk.Frame(root, bg=BG)
drop_frame.pack()

# Source dropdown
src_col = tk.Frame(drop_frame, bg=BG)
src_col.pack(side="left", padx=40)
tk.Label(src_col, text="SOURCE LANGUAGE",
         font=("Segoe UI", 9), bg=BG, fg=MUTED).pack(anchor="w")
source_var = tk.StringVar(value="Auto Detect")
source_dropdown = ttk.Combobox(src_col, textvariable=source_var,
    values=list(languages.keys()), width=25, state="readonly")
source_dropdown.pack()

# Arrow
tk.Label(drop_frame, text="->",
         font=("Segoe UI", 20, "bold"), bg=BG, fg=PINK).pack(
         side="left", pady=14, padx=10)

# Target dropdown
tgt_col = tk.Frame(drop_frame, bg=BG)
tgt_col.pack(side="left", padx=40)
tk.Label(tgt_col, text="TARGET LANGUAGE",
         font=("Segoe UI", 9), bg=BG, fg=MUTED).pack(anchor="w")
target_var = tk.StringVar(value="German")
target_dropdown = ttk.Combobox(tgt_col, textvariable=target_var,
    values=[l for l in languages.keys() if l != "Auto Detect"],
    width=25, state="readonly")
target_dropdown.pack()

# Text Boxes
box_frame = tk.Frame(root, bg=BG)
box_frame.pack(pady=16, fill="x", padx=80)

# Input box
left_col = tk.Frame(box_frame, bg=BG)
left_col.pack(side="left", fill="x", expand=True, padx=(0, 14))
tk.Label(left_col, text="ENTER TEXT",
         font=("Segoe UI", 9, "bold"), bg=BG, fg=PINK).pack(anchor="w", pady=(0, 4))
input_frame = tk.Frame(left_col, bg=BORDER, padx=1, pady=1)
input_frame.pack(fill="x")
input_box = tk.Text(input_frame, height=12, font=("Segoe UI", 12),
                    bg=DARKBOX, fg=WHITE,
                    insertbackground=PINK,
                    relief="flat", padx=14, pady=12, wrap="word")
input_box.pack(fill="x")

# Output box
right_col = tk.Frame(box_frame, bg=BG)
right_col.pack(side="left", fill="x", expand=True, padx=(14, 0))
tk.Label(right_col, text="TRANSLATION",
         font=("Segoe UI", 9, "bold"), bg=BG, fg=PINK).pack(anchor="w", pady=(0, 4))
output_frame = tk.Frame(right_col, bg=BORDER, padx=1, pady=1)
output_frame.pack(fill="x")
output_box = tk.Text(output_frame, height=12, font=("Segoe UI", 12),
                     bg=DARKBOX, fg=WHITE,
                     insertbackground=PINK,
                     relief="flat", padx=14, pady=12, wrap="word",
                     state="disabled")
output_box.pack(fill="x")

# Buttons
btn_frame = tk.Frame(root, bg=BG)
btn_frame.pack(pady=16)

tk.Button(btn_frame, text="Translate", command=translate,
          bg=PINK, fg=WHITE, font=FONT_B, relief="flat",
          padx=30, pady=10, cursor="hand2",
          activebackground="#e05588",
          activeforeground=WHITE).pack(side="left", padx=12)

tk.Button(btn_frame, text="Clear", command=clear,
          bg=BLUE, fg=WHITE, font=FONT_B, relief="flat",
          padx=30, pady=10, cursor="hand2",
          activebackground="#3ab5e8",
          activeforeground=WHITE).pack(side="left", padx=12)

copy_btn = tk.Button(btn_frame, text="Copy", command=copy,
          bg=PINK2, fg=WHITE, font=FONT_B, relief="flat",
          padx=30, pady=10, cursor="hand2",
          activebackground="#b044e8",
          activeforeground=WHITE)
copy_btn.pack(side="left", padx=12)

# Footer
tk.Label(root, text="Made by Sameera  .  CodeAlpha AI Internship  .  Task 1",
         font=("Segoe UI", 8), bg=BG, fg=MUTED).pack(side="bottom", pady=12)

root.mainloop()