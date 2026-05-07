import tkinter as tk
from tkinter import ttk, messagebox
import tkintermapview
import json
from database import get_all_routes
from routing import find_route, find_all_routes
from guides import open_guides
from stops_data import stops

def landing_page():
    BG = "#F5EBDD"
    GREEN = "#486C24"
    BLACK = "#2B2B2B"
    WHITE = "#FFFFFF"

    FONT_TITLE = ("Helvetica", 42, "bold")
    FONT_SUB = ("Helvetica", 14)
    FONT_BTN = ("Helvetica", 20, "bold")

    landing = tk.Tk()
    landing.title("JeepNeed")
    landing.attributes("-fullscreen", True)
    landing.configure(bg=BG) 


    # ================= MAIN CONTAINER =================
    main = tk.Frame(landing, bg=BG)
    main.pack(fill="both", expand=True)

    # ================= LEFT IMAGE =================
    left_frame = tk.Frame(main, bg=BG)
    left_frame.pack(side="left", fill="both", expand=True)

    img = tk.PhotoImage(file="assets/landing_img.png")

    img_label = tk.Label(left_frame, image=img, bg=BG)
    img_label.image = img

    img_label.place(relx=0.0, rely=0.5, anchor="w")

    # ================= RIGHT SIDE =================
    right_frame = tk.Frame(main, bg=BG)
    right_frame.pack(side="right", fill="both", expand=True)

    # ================= CARD =================
    card = tk.Frame(
        right_frame,
        bg=WHITE,
        highlightthickness=8,
        highlightbackground=BLACK
    )
    card.place(relx=0.5, rely=0.5, anchor="center",
               width=600, height=700)

    # ================= CONTENT =================
    content = tk.Frame(card, bg=WHITE)
    content.place(relx=0.5, rely=0.5, anchor="center")
    tk.Label(
        content,
        text="જ⁀➴",
        font=FONT_TITLE,
        fg=GREEN,
        bg=WHITE
    ).pack(pady=(0, 5))

    tk.Label(
        content,
        text="JEEPNEED",
        font=FONT_TITLE,
        fg= GREEN,
        bg=WHITE
    ).pack(pady=(0, 10))

    tk.Label(
        content,
        text="For Every Juan’s Batangas PUJ Commuting Needs",
        font="Helvetica 14 bold italic",
        fg=BLACK,
        bg=WHITE,
        justify="center",
        wraplength=450
    ).pack(pady=(0, 30))

    btn_frame = tk.Frame(content, bg=WHITE)
    btn_frame.pack()

    def create_button(parent, text, command):
        btn = tk.Label(
            parent,
            text=text,
            bg=GREEN,
            fg="white",
            font=FONT_BTN,
            padx=40,
            pady=15,
            cursor="hand2"
        )
        btn.bind("<Button-1>", lambda e: command())
        btn.bind("<Enter>", lambda e: btn.config(bg="#486C24"))
        btn.bind("<Leave>", lambda e: btn.config(bg=GREEN))
        return btn

    create_button(
        btn_frame,
        "MAP",
        lambda: run_app(landing)
    ).grid(row=0, column=0, padx=20)

    create_button(
        btn_frame,
        "GUIDES",
        open_guides
    ).grid(row=0, column=1, padx=20)

    landing.mainloop()

# ================= DATA HELPERS =================
def get_all_stop_names():
    rows = get_all_routes()
    stops_set = set()

    for _, stops_json, _, _ in rows:
        stops = json.loads(stops_json)
        for stop in stops:
            stops_set.add(stop["name"])

    # Add stops from stops_data.py
    for stop in stops:
        stops_set.add(stop["name"])

    return sorted(stops_set)


def get_all_jeep_names():
    rows = get_all_routes()
    return [jeep for jeep, _, _, _ in rows]

# ================= MAP APP (Toplevel version) =================
def run_app(landing):

    map_window = tk.Toplevel(landing)
    map_window.title("Batangas Jeep Routes")
    map_window.geometry("900x600")

    frame = tk.Frame(map_window)
    frame.pack(pady=10)

    map_widget = tkintermapview.TkinterMapView(map_window, width=900, height=500)
    map_widget.pack(fill="both", expand=True)
    map_widget.set_position(13.7561, 121.0577)
    map_widget.set_zoom(13)

    selected_route_lines = []
    route_display_lines = {}

    stop_list = get_all_stop_names()
    route_names = get_all_jeep_names()

    # ================= BACK BUTTON =================
    def go_back():
        map_window.destroy()

    tk.Button(map_window, text="← Back", command=go_back).pack(anchor="nw", padx=10, pady=10)

    # ================= ROUTE FUNCTIONS =================
    def get_route_data(jeep):
        rows = get_all_routes()
        for name, stops_json, polyline_json, color in rows:
            if name == jeep:
                return json.loads(stops_json), json.loads(polyline_json), color
        return None, None, None

    def show_route(jeep):
        if jeep in route_display_lines:
            return
        _, polyline, color = get_route_data(jeep)
        if polyline:
            route_display_lines[jeep] = map_widget.set_path(polyline, color=color)

    def hide_all_routes():
        for line in list(route_display_lines.values()):
            map_widget.delete(line)
        route_display_lines.clear()

    def show_all_routes():
        for j in route_names:
            show_route(j)

    tk.Label(frame, text="Route Reference:").grid(row=0, column=0, sticky="w")

    route_action_cb = ttk.Combobox(
        frame,
        values=["Show All Routes", "Hide All Routes"] + route_names,
        width=30,
        state="readonly"
    )
    route_action_cb.grid(row=0, column=1)

    route_action_cb.bind(
        "<<ComboboxSelected>>",
        lambda e: (
            show_all_routes() if route_action_cb.get() == "Show All Routes"
            else hide_all_routes() if route_action_cb.get() == "Hide All Routes"
            else show_route(route_action_cb.get())
        )
    )

    # ================= INPUTS =================
    tk.Label(frame, text="Origin:").grid(row=1, column=0, sticky="w")
    origin_cb = ttk.Combobox(frame, values=stop_list, width=30)
    origin_cb.grid(row=1, column=1)

    tk.Label(frame, text="Destination:").grid(row=2, column=0, sticky="w")
    dest_cb = ttk.Combobox(frame, values=stop_list, width=30)
    dest_cb.grid(row=2, column=1)

    # ================= SUGGESTION PANEL (Toplevel) =================
    def show_jeep_suggestions(results):

        dialog = tk.Toplevel(map_window)   # 👈 ATTACHED TO LANDING
        dialog.title("🚐 Jeep Suggestions")
        dialog.geometry("500x400")
        dialog.configure(bg="#F5EBDD")

        tk.Label(
            dialog,
            text="Available Jeep Routes",
            font=("Helvetica", 16, "bold"),
            bg="#F5EBDD"
        ).pack(pady=10)

        container = tk.Frame(dialog, bg="#F5EBDD")
        container.pack(fill="both", expand=True, padx=10, pady=10)

        for jeep, stops, polyline, color in results:

            panel = tk.Frame(container, bg="#FFFFFF", relief="raised", bd=2)
            panel.pack(fill="x", pady=5, padx=5)

            tk.Label(
                panel,
                text=f"🚐 {jeep}",
                font=("Helvetica", 12, "bold"),
                bg="#FFFFFF"
            ).pack(anchor="w", padx=10, pady=5)

            route_text = " → ".join([s["name"] for s in stops])

            tk.Label(
                panel,
                text=f"🛤️ Route: {route_text}",
                bg="#FFFFFF",
                wraplength=450,
                justify="left"
            ).pack(anchor="w", padx=10)

            tk.Label(
                panel,
                text=f"🎨 Color: {color}",
                bg="#FFFFFF"
            ).pack(anchor="w", padx=10, pady=5)

        tk.Button(dialog, text="OK", command=dialog.destroy).pack(pady=10)

    # ================= FIND ROUTE =================
    def on_find():
        origin = origin_cb.get().strip()
        destination = dest_cb.get().strip()

        if not origin or not destination:
            messagebox.showerror("Error", "Please select both origin and destination")
            return

        if origin == destination:
            messagebox.showerror("Error", "Same origin and destination")
            return

        for line in selected_route_lines:
            map_widget.delete(line)
        selected_route_lines.clear()
        map_widget.delete_all_marker()

        results = find_all_routes(origin, destination)

        if not results:
            messagebox.showerror("Error", "No route found")
            return

        map_widget.set_path(results [0][2], color=results[0][3])

        for stop in results[0][1]:
            if stop["name"] == origin or stop["name"] == destination:
                map_widget.set_marker(stop["lat"], stop["lon"], text=stop["name"])

        # Show suggestions dialog
        show_jeep_suggestions(results)

    tk.Button(frame, text="Find Route", command=on_find).grid(row=3, column=0, columnspan=2)

    # ================= STOPS =================
    from stops_data import stops
    stop_markers = []
    stops_visible = False

    def toggle_all_stops():
        nonlocal stops_visible

        if stops_visible:
            for marker in stop_markers:
                map_widget.delete(marker)
            stop_markers.clear()
            stops_button.config(text="Show All Stops")
            stops_visible = False
            return

        for stop in stops:
            stop_markers.append(
                map_widget.set_marker(stop["lat"], stop["lon"], text=stop["name"])
            )

        stops_button.config(text="Hide All Stops")
        stops_visible = True

    stops_button = tk.Button(frame, text="Show All Stops", command=toggle_all_stops)
    stops_button.grid(row=4, column=0, columnspan=2)

