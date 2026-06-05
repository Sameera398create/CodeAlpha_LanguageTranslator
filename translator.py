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
    copy_btn.config(text="Copied ✓")
    root.after(2000, lambda: copy_btn.config(text="Copy ⧉"))

# ── Main Window ──────────────────────────────────────────
root = tk.Tk()
root.title("LinguaFlow")
root.geometry("820x560")
root.resizable(False, False)
root.config(bg="#0f0e17")

# ── Colours ──────────────────────────────────────────────
BG       = "#0f0e17"
CARD     = "#1a1a2e"
ACCENT   = "#e94560"
ACCENT2  = "#0f3460"
TEXT     = "#fffffe"
MUTED    = "#a7a9be"
GREEN    = "#2ec4b6"
FONT     = ("Segoe UI", 11)
FONT_B   = ("Segoe UI", 11, "bold")
TITLE_F  = ("Segoe UI", 22, "bold")

# ── Title ─────────────────────────────────────────────────
title_frame = tk.Frame(root, bg=BG)
title_frame.pack(pady=(28, 6))

tk.Label(title_frame, text="🌐 LinguaFlow",
         font=TITLE_F, bg=BG, fg=TEXT).pack()
tk.Label(title_frame, text="Translate across 11 languages instantly",
         font=("Segoe UI", 10), bg=BG, fg=MUTED).pack()

# ── Divider ───────────────────────────────────────────────
tk.Frame(root, bg=ACCENT, height=2, width=700).pack(pady=(6, 16))

# ── Dropdowns Row ─────────────────────────────────────────
drop_frame = tk.Frame(root, bg=BG)
drop_frame.pack()

style = ttk.Style()
style.theme_use("clam")
style.configure("TCombobox",
    fieldbackground=CARD,
    background=CARD,
    foreground=TEXT,
    arrowcolor=ACCENT,
    bordercolor=ACCENT2,
    lightcolor=CARD,
    darkcolor=CARD,
    font=FONT)
style.map("TCombobox",
    fieldbackground=[("readonly", CARD)],
    foreground=[("readonly", TEXT)])

def make_label(parent, text):
    tk.Label(parent, text=text, font=("Segoe UI", 9),
             bg=BG, fg=MUTED).pack(anchor="w", padx=4)

# Source
src_col = tk.Frame(drop_frame, bg=BG)
src_col.pack(side="left", padx=20)
make_label(src_col, "SOURCE LANGUAGE")
source_var = tk.StringVar(value="Auto Detect")
source_dropdown = ttk.Combobox(src_col, textvariable=source_var,
    values=list(languages.keys()), width=22, state="readonly")
source_dropdown.pack()

# Arrow label
tk.Label(drop_frame, text="  →  ", font=("Segoe UI", 18, "bold"),
         bg=BG, fg=ACCENT).pack(side="left", pady=14)

# Target
tgt_col = tk.Frame(drop_frame, bg=BG)
tgt_col.pack(side="left", padx=20)
make_label(tgt_col, "TARGET LANGUAGE")
target_var = tk.StringVar(value="German")
target_dropdown = ttk.Combobox(tgt_col, textvariable=target_var,
    values=[l for l in languages.keys() if l != "Auto Detect"],
    width=22, state="readonly")
target_dropdown.pack()

# ── Text Boxes ────────────────────────────────────────────
box_frame = tk.Frame(root, bg=BG)
box_frame.pack(pady=18)

def make_textbox(parent, placeholder, editable=True):
    frame = tk.Frame(parent, bg=ACCENT2, padx=1, pady=1)
    frame.pack(side="left", padx=14)
    box = tk.Text(frame, height=10, width=34,
                  font=("Segoe UI", 11),
                  bg=CARD, fg=TEXT,
                  insertbackground=ACCENT,
                  relief="flat",
                  padx=12, pady=10,
                  wrap="word",
                  state="normal" if editable else "disabled")
    box.pack()
    return box

# Input label
left_col = tk.Frame(box_frame, bg=BG)
left_col.pack(side="left")
tk.Label(left_col, text="ENTER TEXT", font=("Segoe UI", 9),
         bg=BG, fg=MUTED).pack(anchor="w", padx=14)
input_box = make_textbox(left_col, "Type here...")

# Output label
right_col = tk.Frame(box_frame, bg=BG)
right_col.pack(side="left")
tk.Label(right_col, text="TRANSLATION", font=("Segoe UI", 9),
         bg=BG, fg=MUTED).pack(anchor="w", padx=14)
output_box = make_textbox(right_col, "Translation...", editable=False)

# ── Buttons ───────────────────────────────────────────────
btn_frame = tk.Frame(root, bg=BG)
btn_frame.pack(pady=6)

def make_btn(parent, text, cmd, color, hover):
    btn = tk.Button(parent, text=text, command=cmd,
                    bg=color, fg=TEXT,
                    font=FONT_B,
                    relief="flat",
                    padx=22, pady=8,
                    cursor="hand2",
                    activebackground=hover,
                    activeforeground=TEXT,
                    bd=0)
    btn.pack(side="left", padx=10)
    return btn

make_btn(btn_frame, "Translate ▶", translate, ACCENT,  "#c73652")
make_btn(btn_frame, "Clear ✕",     clear,     ACCENT2, "#0a2744")
copy_btn = make_btn(btn_frame, "Copy ⧉", copy, GREEN, "#25a99e")

# ── Footer ────────────────────────────────────────────────
tk.Label(root, text="CodeAlpha AI Internship · Task 1 · Powered by Google Translate",
         font=("Segoe UI", 8), bg=BG, fg=MUTED).pack(side="bottom", pady=10)

root.mainloop()