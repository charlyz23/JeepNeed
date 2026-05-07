import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

GUIDES_FILE = "guides.json" 

def load_guides():
    if os.path.exists(GUIDES_FILE):
        with open(GUIDES_FILE, "r") as f:
            return json.load(f)
    return {"premade": [], "custom": []}


def save_guides(guides):
    with open(GUIDES_FILE, "w") as f:
        json.dump(guides, f, indent=4)


def open_guides():
    guides = load_guides()

    guides_window = tk.Toplevel()
    guides_window.title("Extra Guides")
    guides_window.geometry("600x400")
    guides_window.configure(bg="#F5EBDD")

    notebook = ttk.Notebook(guides_window)
    notebook.pack(fill="both", expand=True)

    # ---------- SCROLLABLE AREA ----------
    def create_scrollable(parent):
        canvas = tk.Canvas(parent)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scroll_frame = ttk.Frame(canvas)

        scroll_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        return scroll_frame

    # ---------- DISPLAY CARDS ----------
    def display_cards(parent, guide_list):
        for widget in parent.winfo_children():
            widget.destroy()

        for guide in guide_list:
            card = ttk.Frame(parent, padding=10, relief="ridge")
            card.pack(fill="x", padx=10, pady=5)

            title = ttk.Label(
                card,
                text=f"{guide['origin']} → {guide['destination']}",
                font=("Arial", 11, "bold")
            )
            title.pack(anchor="w")

            desc = ttk.Label(
                card,
                text=guide["description"],
                wraplength=500
            )
            desc.pack(anchor="w")

    # ---------- PREMADE TAB ----------
    premade_frame = ttk.Frame(notebook)
    notebook.add(premade_frame, text="Premade Guides")

    premade_container = create_scrollable(premade_frame)

    # ---------- CUSTOM TAB ----------
    custom_frame = ttk.Frame(notebook)
    notebook.add(custom_frame, text="Custom Guides")

    custom_container = create_scrollable(custom_frame)

    # =========================================================
    # 🔥 FIX: Prevent form compression / overflow
    # =========================================================

    form_outer = ttk.Frame(custom_frame)
    form_outer.pack(fill="x", padx=10, pady=10)

    form_outer.columnconfigure(0, weight=1)
    form_outer.columnconfigure(1, weight=2)

    add_frame = ttk.Frame(form_outer)
    add_frame.grid(row=0, column=0, sticky="ew")

    # ---------- ADD FORM ----------
    tk.Label(add_frame, text="Origin:").grid(row=0, column=0, sticky="w")
    origin_entry = ttk.Entry(add_frame)
    origin_entry.grid(row=0, column=1, sticky="ew")

    tk.Label(add_frame, text="Destination:").grid(row=1, column=0, sticky="w")
    dest_entry = ttk.Entry(add_frame)
    dest_entry.grid(row=1, column=1, sticky="ew")

    tk.Label(add_frame, text="Description:").grid(row=2, column=0, sticky="w")
    desc_entry = ttk.Entry(add_frame)
    desc_entry.grid(row=2, column=1, sticky="ew")

    add_frame.columnconfigure(1, weight=1)

    # ---------- UPDATE DISPLAY ----------
    def update_display():
        display_cards(custom_container, guides["custom"])
        delete_combo['values'] = [
            f"{i+1}: {g['origin']} -> {g['destination']}"
            for i, g in enumerate(guides["custom"])
        ]

    # ---------- ADD ----------
    def add_custom():
        origin = origin_entry.get().strip()
        dest = dest_entry.get().strip()
        desc = desc_entry.get().strip()

        if origin and dest and desc:
            guides["custom"].append({
                "origin": origin,
                "destination": dest,
                "description": desc
            })
            save_guides(guides)
            update_display()

            origin_entry.delete(0, tk.END)
            dest_entry.delete(0, tk.END)
            desc_entry.delete(0, tk.END)
        else:
            messagebox.showerror("Error", "Please fill all fields")

    ttk.Button(add_frame, text="Add Guide", command=add_custom).grid(
        row=3, column=0, columnspan=2, pady=5
    )

    # ---------- DELETE ----------
    delete_frame = ttk.Frame(form_outer)
    delete_frame.grid(row=1, column=0, sticky="ew", pady=5)

    delete_combo = ttk.Combobox(delete_frame, state="readonly", width=40)
    delete_combo.pack(side=tk.LEFT, padx=5)

    def delete_custom():
        selected = delete_combo.get()

        if selected:
            index = int(selected.split(":")[0]) - 1
            del guides["custom"][index]
            save_guides(guides)
            update_display()
            delete_combo.set("")
        else:
            messagebox.showerror("Error", "Please select a guide")

    ttk.Button(delete_frame, text="Delete Selected", command=delete_custom).pack(side=tk.LEFT)

    # ---------- INITIAL DATA ----------
    if not guides["premade"]:
        guides["premade"] = [
            {
                "origin": "Batangas City Grand Terminal",
                "destination": "SM Hypermarket Balagtas",
                "description": "Take the Alangilan Route jeep for a direct ride."
            },
            {
                "origin": "SM Hypermarket Balagtas",
                "destination": "SM City Batangas",
                "description": "Hop on the Balagtas jeep and enjoy the scenic view."
            }
        ]
        save_guides(guides)

    # ---------- DISPLAY ----------
    display_cards(premade_container, guides["premade"])
    update_display()