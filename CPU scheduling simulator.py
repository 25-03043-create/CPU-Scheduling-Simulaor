from copy import deepcopy
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox


# ==========================================================
# THEME PALETTES (IMPROVED DARK & LIGHT MODE)
# ==========================================================

THEMES = {
    "Dark": {
        "BG": "#090E1A",
        "SIDEBAR": "#0E1628",
        "CARD": "#131F36",
        "CARD2": "#1A2942",
        "BORDER": "#283B5E",
        "WHITE": "#F8FAFC",
        "GRAY": "#9FB0C8",
        "BLUE": "#3B82F6",
        "BLUE_HOVER": "#2563EB",
        "GREEN": "#22C55E",
        "GREEN_HOVER": "#16A34A",
        "RED": "#EF4444",
        "PURPLE": "#A78BFA",
        "YELLOW": "#F59E0B",
        "IDLE": "#2B3A55",
    },
    "Light": {
        "BG": "#F1F5F9",
        "SIDEBAR": "#E2E8F0",
        "CARD": "#FFFFFF",
        "CARD2": "#CBD5E1",
        "BORDER": "#CBD5E1",
        "WHITE": "#0F172A",
        "GRAY": "#64748B",
        "BLUE": "#2563EB",
        "BLUE_HOVER": "#1D4ED8",
        "GREEN": "#16A34A",
        "GREEN_HOVER": "#15803D",
        "RED": "#DC2626",
        "PURPLE": "#7C3AED",
        "YELLOW": "#D97706",
        "IDLE": "#94A3B8",
    },
}

ALGORITHMS = [
    "FCFS",
    "SJF",
    "SRTF",
    "Priority",
]


# ==========================================================
# CUSTOM GRADIENT BUTTON COMPONENT WITH SMOOTH ANIMATION
# ==========================================================

class GradientButton(tk.Canvas):
    def __init__(
        self,
        parent,
        text,
        command,
        color_start,
        color_end,
        hover_start,
        hover_end,
        text_color="#F8FAFC",
        border_color=None,
        height=36,
        width=None,
        font=("Segoe UI", 9, "bold"),
    ):
        super().__init__(
            parent,
            height=height,
            width=width,
            highlightthickness=1 if border_color else 0,
            highlightbackground=border_color if border_color else color_start,
            bd=0,
            cursor="hand2",
        )
        self.command = command
        self.text = text
        self.c_start = color_start
        self.c_end = color_end
        self.h_start = hover_start
        self.h_end = hover_end
        self.text_color = text_color
        self.border_color = border_color
        self.font = font
        self.is_hovered = False

        self.bind("<Configure>", self.draw)
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)
        self.bind("<Button-1>", self.on_click)

    def set_palette(
        self,
        color_start,
        color_end,
        hover_start,
        hover_end,
        text_color=None,
        border_color=None,
    ):
        self.c_start = color_start
        self.c_end = color_end
        self.h_start = hover_start
        self.h_end = hover_end
        if text_color is not None:
            self.text_color = text_color
        if border_color is not None:
            self.border_color = border_color
            self.config(highlightthickness=1, highlightbackground=border_color)
        else:
            self.config(highlightthickness=0)
        self.draw()

    def hex_to_rgb(self, hex_str):
        hex_str = hex_str.lstrip("#")
        return tuple(int(hex_str[i : i + 2], 16) for i in (0, 2, 4))

    def rgb_to_hex(self, rgb):
        return "#%02x%02x%02x" % tuple(int(max(0, min(255, c))) for c in rgb)

    def draw(self, event=None):
        self.delete("all")
        w = self.winfo_width()
        h = self.winfo_height()
        if w < 2:
            w = int(self["width"]) if int(self["width"]) > 2 else 150

        start_col = self.h_start if self.is_hovered else self.c_start
        end_col = self.h_end if self.is_hovered else self.c_end

        r1, g1, b1 = self.hex_to_rgb(start_col)
        r2, g2, b2 = self.hex_to_rgb(end_col)

        steps = max(10, w // 4)
        for i in range(steps):
            fraction = i / steps
            nr = r1 + (r2 - r1) * fraction
            ng = g1 + (g2 - g1) * fraction
            nb = b1 + (b2 - b1) * fraction
            color = self.rgb_to_hex((nr, ng, nb))

            x1 = int(i * (w / steps))
            x2 = int((i + 1) * (w / steps)) + 1
            self.create_rectangle(x1, 0, x2, h, fill=color, outline=color)

        if self.border_color:
            self.create_line(0, 1, w, 1, fill=self.border_color, width=1)

        self.create_text(
            w / 2, h / 2, text=self.text, fill=self.text_color, font=self.font
        )

    def on_enter(self, event):
        self.is_hovered = True
        self.draw()

    def on_leave(self, event):
        self.is_hovered = False
        self.draw()

    def on_click(self, event):
        if self.command:
            self.command()


# ==========================================================
# ENTRANCE / SPLASH SCREEN WINDOW
# ==========================================================

class EntranceSplashScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("Loading Simulator... | PT 101")
        self.root.geometry("650x420")
        self.root.resizable(False, False)
        self.root.configure(bg=THEMES["Dark"]["BG"])

        self.center_window()
        self.create_splash_ui()
        self.progress_value = 0
        self.simulate_loading()

    def center_window(self):
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")

    def create_splash_ui(self):
        c = THEMES["Dark"]
        card = tk.Frame(
            self.root,
            bg=c["CARD"],
            highlightbackground=c["BORDER"],
            highlightthickness=1,
            padx=35,
            pady=30,
        )
        card.place(relx=0.5, rely=0.5, anchor="center", width=580, height=360)

        tk.Label(
            card,
            text="BATANGAS STATE UNIVERSITY",
            font=("Segoe UI", 9, "bold"),
            fg=c["BLUE"],
            bg=c["CARD"],
        ).pack(anchor="w", pady=(0, 2))

        tk.Label(
            card,
            text="College of Informatics and Computing Sciences",
            font=("Segoe UI", 9),
            fg=c["GRAY"],
            bg=c["CARD"],
        ).pack(anchor="w", pady=(0, 15))

        tk.Label(
            card,
            text="CPU Scheduling Simulator",
            font=("Segoe UI", 22, "bold"),
            fg=c["WHITE"],
            bg=c["CARD"],
        ).pack(anchor="w", pady=(0, 5))

        tk.Label(
            card,
            text="PT 101 - Platform Technologies | Topic 1 Final Project",
            font=("Segoe UI", 10),
            fg=c["PURPLE"],
            bg=c["CARD"],
        ).pack(anchor="w", pady=(0, 25))

        self.status_label = tk.Label(
            card,
            text="Initializing system modules...",
            font=("Segoe UI", 9),
            fg=c["GRAY"],
            bg=c["CARD"],
        )
        self.status_label.pack(anchor="w", pady=(0, 8))

        self.progress_bg = tk.Frame(
            card,
            bg=c["CARD2"],
            highlightbackground=c["BORDER"],
            highlightthickness=1,
            height=12,
        )
        self.progress_bg.pack(fill="x", pady=(0, 25))
        self.progress_bg.pack_propagate(False)

        self.progress_bar = tk.Frame(self.progress_bg, bg=c["GREEN"], width=0)
        self.progress_bar.pack(side="left", fill="y")

        tk.Label(
            card,
            text="Preparing dark mode dashboard and gradient UI...",
            font=("Segoe UI", 8),
            fg=c["GRAY"],
            bg=c["CARD"],
        ).pack(side="left")

        launch_btn = GradientButton(
            card,
            "LAUNCH NOW →",
            self.launch_main_app,
            c["BLUE"],
            c["BLUE_HOVER"],
            c["GREEN"],
            c["GREEN_HOVER"],
            border_color=c["BORDER"],
            width=130,
            height=35,
        )
        launch_btn.pack(side="right")

    def simulate_loading(self):
        if self.progress_value <= 100:
            if self.progress_value == 30:
                self.status_label.config(
                    text="Loading scheduling engines (FCFS, SJF, SRTF, Priority)..."
                )
            elif self.progress_value == 65:
                self.status_label.config(
                    text="Rendering dark mode surfaces and gradient button components..."
                )
            elif self.progress_value == 90:
                self.status_label.config(text="Ready! Launching application...")

            bar_width = int((self.progress_value / 100) * 508)
            self.progress_bar.config(width=bar_width)

            self.progress_value += 4
            self.root.after(35, self.simulate_loading)
        else:
            self.launch_main_app()

    def launch_main_app(self):
        self.root.destroy()
        main_root = tk.Tk()
        CPUSchedulingSimulator(main_root)
        main_root.mainloop()


# ==========================================================
# MAIN CPU SCHEDULING SIMULATOR APPLICATION
# ==========================================================

class CPUSchedulingSimulator:
    def __init__(self, root):
        self.root = root
        self.root.title("CPU Scheduling Simulator | PT 101")
        self.root.geometry("1250x860")
        self.root.minsize(1050, 700)

        self.current_theme_name = "Dark"
        self.colors = THEMES[self.current_theme_name]
        self.root.configure(bg=self.colors["BG"])

        self.processes = []
        self.saved_process_sets = []
        self.results = {}
        self.current_result = None
        self.current_algorithm = "FCFS"
        self.priority_mode = tk.StringVar(value="Non-preemptive")
        self.selected_algo_var = tk.StringVar(value="FCFS")

        self.float_offset = 0
        self.float_direction = 1
        self.animating_dashboard = False

        self.setup_styles()
        self.create_layout()
        self.show_dashboard()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        c = self.colors

        style.configure(
            "Treeview",
            background=c["CARD"],
            foreground=c["WHITE"],
            fieldbackground=c["CARD"],
            rowheight=26,
            font=("Segoe UI", 9),
            borderwidth=1,
            bordercolor=c["BORDER"],
        )

        style.configure(
            "Treeview.Heading",
            background=c["CARD2"],
            foreground=c["WHITE"],
            font=("Segoe UI", 9, "bold"),
            relief="flat",
        )

        style.map(
            "Treeview",
            background=[("selected", c["BLUE"])],
            foreground=[("selected", "#F8FAFC")],
        )

        style.configure(
            "TCombobox",
            fieldbackground=c["CARD2"],
            background=c["CARD2"],
            foreground=c["WHITE"],
            arrowcolor=c["WHITE"],
            bordercolor=c["BORDER"],
            lightcolor=c["CARD2"],
            darkcolor=c["CARD2"],
        )

        style.map(
            "TCombobox",
            fieldbackground=[("readonly", c["CARD2"])],
            foreground=[("readonly", c["WHITE"])],
            selectbackground=[("readonly", c["BLUE"])],
            selectforeground=[("readonly", "#F8FAFC")],
        )

        self.root.option_add("*TCombobox*Listbox*Background", c["CARD2"])
        self.root.option_add("*TCombobox*Listbox*Foreground", c["WHITE"])
        self.root.option_add("*TCombobox*Listbox*selectBackground", c["BLUE"])
        self.root.option_add("*TCombobox*Listbox*selectForeground", "#F8FAFC")

    def toggle_theme(self):
        self.current_theme_name = (
            "Light" if self.current_theme_name == "Dark" else "Dark"
        )
        self.colors = THEMES[self.current_theme_name]
        c = self.colors

        self.root.configure(bg=c["BG"])
        self.setup_styles()
        self.create_sidebar()

        self.sidebar.config(bg=c["SIDEBAR"], highlightbackground=c["BORDER"])
        self.main_area.config(bg=c["BG"])
        self.header.config(bg=c["BG"])
        self.page_title.config(bg=c["BG"], fg=c["WHITE"])
        self.page_content.config(bg=c["BG"])
        self.theme_btn.config(
            text="🌙 Dark Mode"
            if self.current_theme_name == "Light"
            else "☀️ Light Mode",
            bg=c["CARD"],
            fg=c["WHITE"],
            activebackground=c["CARD2"],
            activeforeground=c["WHITE"],
            highlightbackground=c["BORDER"],
        )

        current_title = self.page_title.cget("text")
        if current_title == "Dashboard":
            self.show_dashboard()
        elif current_title == "Process Management":
            self.show_process()
        elif current_title == "Simulation Setup":
            self.show_simulation()
        elif current_title == "Simulation Results":
            self.show_results()
        elif current_title == "Algorithm Comparison":
            self.show_comparison()

    # ======================================================
    # MAIN LAYOUT
    # ======================================================

    def create_layout(self):
        c = self.colors
        self.sidebar = tk.Frame(
            self.root,
            bg=c["SIDEBAR"],
            highlightbackground=c["BORDER"],
            highlightthickness=1,
            width=235,
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        self.main_area = tk.Frame(self.root, bg=c["BG"])
        self.main_area.pack(side="right", fill="both", expand=True)

        self.create_sidebar()

        self.header = tk.Frame(self.main_area, bg=c["BG"], height=55)
        self.header.pack(fill="x", padx=25, pady=6)

        self.page_title = tk.Label(
            self.header,
            text="Dashboard",
            font=("Segoe UI", 18, "bold"),
            fg=c["WHITE"],
            bg=c["BG"],
        )
        self.page_title.pack(side="left")

        self.theme_btn = tk.Button(
            self.header,
            text="☀️ Light Mode"
            if self.current_theme_name == "Dark"
            else "🌙 Dark Mode",
            command=self.toggle_theme,
            bg=c["CARD"],
            fg=c["WHITE"],
            activebackground=c["CARD2"],
            activeforeground=c["WHITE"],
            highlightbackground=c["BORDER"],
            highlightthickness=1,
            relief="flat",
            font=("Segoe UI", 9, "bold"),
            padx=12,
            pady=5,
            cursor="hand2",
        )
        self.theme_btn.pack(side="right")

        self.page_content = tk.Frame(self.main_area, bg=c["BG"])
        self.page_content.pack(fill="both", expand=True, padx=25, pady=2)

    # ======================================================
    # SIDEBAR (USING GRADIENT BUTTONS)
    # ======================================================

    def create_sidebar(self):
        c = self.colors
        for widget in self.sidebar.winfo_children():
            widget.destroy()

        tk.Label(
            self.sidebar,
            text="CPU",
            font=("Segoe UI", 32, "bold"),
            fg=c["BLUE"],
            bg=c["SIDEBAR"],
        ).pack(anchor="w", padx=22, pady=(20, 0))

        tk.Label(
            self.sidebar,
            text="SCHEDULING SIMULATOR",
            font=("Segoe UI", 9, "bold"),
            fg=c["WHITE"],
            bg=c["SIDEBAR"],
        ).pack(anchor="w", padx=22, pady=(0, 20))

        tk.Label(
            self.sidebar,
            text="MAIN MENU",
            font=("Segoe UI", 9, "bold"),
            fg=c["GRAY"],
            bg=c["SIDEBAR"],
        ).pack(anchor="w", padx=20, pady=6)

        nav_buttons = [
            ("  Dashboard", self.show_dashboard),
            ("  Process Management", self.show_process),
            ("  Simulation Setup", self.show_simulation),
            ("  Simulation Results", self.show_results),
            ("  Algorithm Comparison", self.show_comparison),
        ]

        nav_start = c["CARD2"]
        nav_end = "#243758" if self.current_theme_name == "Dark" else "#94A3B8"
        nav_border = c["BORDER"] if self.current_theme_name == "Dark" else None

        for label, command in nav_buttons:
            btn = GradientButton(
                self.sidebar,
                label,
                command,
                color_start=nav_start,
                color_end=nav_end,
                hover_start=c["BLUE"],
                hover_end=c["BLUE_HOVER"],
                text_color=c["WHITE"],
                border_color=nav_border,
                height=38,
                font=("Segoe UI", 10, "bold"),
            )
            btn.pack(fill="x", padx=10, pady=3)

        tk.Frame(self.sidebar, bg=c["BORDER"], height=1).pack(
            fill="x", padx=20, pady=10
        )

        tk.Label(
            self.sidebar,
            text="PT 101\nPLATFORM TECHNOLOGIES\n\nTopic 1: CPU Scheduling",
            font=("Segoe UI", 9),
            fg=c["GRAY"],
            bg=c["SIDEBAR"],
            justify="left",
        ).pack(side="bottom", pady=15)

    # ======================================================
    # PAGE MANAGEMENT & CARD HELPERS
    # ======================================================

    def clear_page(self, title):
        self.animating_dashboard = False
        for widget in self.page_content.winfo_children():
            widget.destroy()
        self.page_title.config(text=title)

    def make_card(self, parent, padx=15, pady=12):
        c = self.colors
        return tk.Frame(
            parent,
            bg=c["CARD"],
            highlightbackground=c["BORDER"],
            highlightthickness=1,
            padx=padx,
            pady=pady,
        )

    def make_gradient_button(
        self,
        parent,
        text,
        command,
        start_c=None,
        end_c=None,
        h_start=None,
        h_end=None,
        width=160,
        height=36,
    ):
        c = self.colors
        return GradientButton(
            parent,
            text,
            command,
            color_start=start_c or c["BLUE"],
            color_end=end_c or c["BLUE_HOVER"],
            hover_start=h_start or c["GREEN"],
            hover_end=h_end or c["GREEN_HOVER"],
            text_color="#F8FAFC",
            border_color=c["BORDER"] if self.current_theme_name == "Dark" else None,
            width=width,
            height=height,
        )

    # ======================================================
    # DASHBOARD (WITH FLOATING ANIMATION & CPU ALGORITHMS)
    # ======================================================

    def show_dashboard(self):
        self.clear_page("Dashboard")
        self.animating_dashboard = True
        c = self.colors

        self.float_container = self.make_card(self.page_content, padx=20, pady=15)
        self.float_container.pack(fill="x", pady=(2, 10))

        tk.Label(
            self.float_container,
            text="🚀 Welcome to CPU Scheduling Simulator by Group 1!",
            font=("Segoe UI", 16, "bold"),
            fg=c["WHITE"],
            bg=c["CARD"],
        ).pack(anchor="w", pady=(0, 3))

        tk.Label(
            self.float_container,
            text="Simulate FCFS, SJF, SRTF, and Priority Scheduling with live Gantt charts and step-by-step formula breakdowns.",
            font=("Segoe UI", 10),
            fg=c["GRAY"],
            bg=c["CARD"],
        ).pack(anchor="w")

        self.run_floating_animation()

        stats = tk.Frame(self.page_content, bg=c["BG"])
        stats.pack(fill="x", pady=4)

        self.stat_card(stats, "ALGORITHMS", "4", c["BLUE"])
        self.stat_card(stats, "PROCESSES", str(len(self.processes)), c["GREEN"])
        self.stat_card(
            stats, "SAVED PROCESS SETS", str(len(self.saved_process_sets)), c["PURPLE"]
        )

        tk.Label(
            self.page_content,
            text="AVAILABLE CPU SCHEDULING ALGORITHMS",
            font=("Segoe UI", 12, "bold"),
            fg=c["WHITE"],
            bg=c["BG"],
        ).pack(anchor="w", pady=(12, 6))

        algos_frame = tk.Frame(self.page_content, bg=c["BG"])
        algos_frame.pack(fill="x", pady=2)

        algo_items = [
            (
                "FCFS",
                "First Come, First Served",
                "Non-preemptive queue based on arrival order.",
            ),
            (
                "SJF",
                "Shortest Job First",
                "Executes the shortest available burst time first.",
            ),
            (
                "SRTF",
                "Shortest Remaining Time First",
                "Preemptive version of SJF.",
            ),
            (
                "Priority",
                "Priority Scheduling",
                "Executes highest priority (supports preemptive/non-preemptive).",
            ),
        ]

        for name, heading, desc in algo_items:
            card = self.make_card(algos_frame, padx=12, pady=8)
            card.pack(fill="x", pady=3)

            top_row = tk.Frame(card, bg=c["CARD"])
            top_row.pack(fill="x")

            tk.Label(
                top_row,
                text=name,
                font=("Segoe UI", 11, "bold"),
                fg=c["BLUE"],
                bg=c["CARD"],
            ).pack(side="left")
            tk.Label(
                top_row,
                text=heading,
                font=("Segoe UI", 10, "bold"),
                fg=c["WHITE"],
                bg=c["CARD"],
            ).pack(side="left", padx=10)

            tk.Label(
                card,
                text=desc,
                font=("Segoe UI", 9),
                fg=c["GRAY"],
                bg=c["CARD"],
            ).pack(anchor="w", pady=(2, 0))

        btn_box = tk.Frame(self.page_content, bg=c["BG"])
        btn_box.pack(anchor="w", pady=10)
        self.make_gradient_button(
            btn_box,
            "MANAGE PROCESSES & START SIMULATION →",
            self.show_process,
            start_c=c["GREEN"],
            end_c=c["GREEN_HOVER"],
            h_start=c["BLUE"],
            h_end=c["BLUE_HOVER"],
            width=300,
            height=38,
        ).pack(side="left")

    def run_floating_animation(self):
        if not self.animating_dashboard:
            return
        if hasattr(self, "float_container") and self.float_container.winfo_exists():
            if self.float_offset >= 5:
                self.float_direction = -1
            elif self.float_offset <= 0:
                self.float_direction = 1
            self.float_offset += self.float_direction
            top_pad = max(0, 2 + self.float_offset)
            bot_pad = max(5, 10 - self.float_offset)
            self.float_container.pack_configure(pady=(top_pad, bot_pad))
        self.root.after(120, self.run_floating_animation)

    def stat_card(self, parent, title, value, color):
        c = self.colors
        card = self.make_card(parent, padx=10, pady=8)
        card.configure(height=75)
        card.pack(side="left", fill="both", expand=True, padx=4)
        card.pack_propagate(False)

        tk.Label(
            card,
            text=title,
            font=("Segoe UI", 8, "bold"),
            fg=c["GRAY"],
            bg=c["CARD"],
        ).pack(anchor="w")
        tk.Label(
            card,
            text=value,
            font=("Segoe UI", 18, "bold"),
            fg=color,
            bg=c["CARD"],
        ).pack(anchor="w")

    # ======================================================
    # PROCESS MANAGEMENT (SAVE & RE-RUN SAVED PROCESS SETS)
    # ======================================================

    def show_process(self):
        self.clear_page("Process Management")
        c = self.colors

        tk.Label(
            self.page_content,
            text="Add Process Information",
            font=("Segoe UI", 13, "bold"),
            fg=c["WHITE"],
            bg=c["BG"],
        ).pack(anchor="w", pady=(2, 3))

        form = self.make_card(self.page_content, padx=15, pady=8)
        form.pack(fill="x", pady=2)

        self.entries = {}
        fields = [
            ("Process ID", "Example: P1"),
            ("Arrival Time", "Example: 0"),
            ("Burst Time", "Example: 5"),
            ("Priority", "Example: 1"),
        ]

        for i, (field, placeholder) in enumerate(fields):
            tk.Label(
                form,
                text=field,
                font=("Segoe UI", 9, "bold"),
                fg=c["WHITE"],
                bg=c["CARD"],
            ).grid(row=i, column=0, sticky="w", pady=2)
            entry = tk.Entry(
                form,
                width=25,
                font=("Segoe UI", 9),
                bg=c["CARD2"],
                fg=c["WHITE"],
                insertbackground=c["WHITE"],
                highlightbackground=c["BORDER"],
                highlightthickness=1,
                relief="flat",
            )
            entry.grid(row=i, column=1, padx=12, pady=2, ipady=2)
            tk.Label(
                form,
                text=placeholder,
                font=("Segoe UI", 8),
                fg=c["GRAY"],
                bg=c["CARD"],
            ).grid(row=i, column=2, sticky="w")
            self.entries[field] = entry

        btn_frame = tk.Frame(form, bg=c["CARD"])
        btn_frame.grid(row=4, column=1, sticky="w", pady=5)
        self.make_gradient_button(
            btn_frame,
            "ADD PROCESS",
            self.add_process,
            start_c=c["GREEN"],
            end_c=c["GREEN_HOVER"],
            h_start=c["BLUE"],
            h_end=c["BLUE_HOVER"],
            width=135,
            height=34,
        ).pack(side="left", padx=(0, 6))

        self.make_gradient_button(
            btn_frame,
            "SAVE PROCESS SET",
            self.save_process_set,
            start_c=c["PURPLE"],
            end_c="#7C3AED",
            h_start=c["BLUE"],
            h_end=c["BLUE_HOVER"],
            width=155,
            height=34,
        ).pack(side="left")

        tk.Label(
            self.page_content,
            text="Process List",
            font=("Segoe UI", 11, "bold"),
            fg=c["WHITE"],
            bg=c["BG"],
        ).pack(anchor="w", pady=(6, 2))

        columns = ("Process ID", "Arrival Time", "Burst Time", "Priority")
        self.process_table = ttk.Treeview(
            self.page_content, columns=columns, show="headings", height=4
        )
        for column in columns:
            self.process_table.heading(column, text=column)
            self.process_table.column(column, width=150, anchor="center")
        self.process_table.pack(fill="x", pady=2)

        for p in self.processes:
            self.process_table.insert(
                "", "end", values=(p["id"], p["arrival"], p["burst"], p["priority"])
            )

        controls = tk.Frame(self.page_content, bg=c["BG"])
        controls.pack(fill="x", pady=4)

        ctrl_left = tk.Frame(controls, bg=c["BG"])
        ctrl_left.pack(side="left")
        self.make_gradient_button(
            ctrl_left,
            "DELETE SELECTED",
            self.delete_process,
            start_c=c["RED"],
            end_c="#B91C1C",
            h_start=c["CARD2"],
            h_end=c["CARD"],
            width=140,
            height=34,
        ).pack(side="left", padx=(0, 6))

        self.make_gradient_button(
            ctrl_left,
            "CLEAR ALL",
            self.clear_processes,
            start_c=c["GRAY"],
            end_c="#475569",
            h_start=c["CARD2"],
            h_end=c["CARD"],
            width=110,
            height=34,
        ).pack(side="left")

        ctrl_right = tk.Frame(controls, bg=c["BG"])
        ctrl_right.pack(side="right")
        self.make_gradient_button(
            ctrl_right,
            "GO TO SIMULATION →",
            self.show_simulation,
            start_c=c["BLUE"],
            end_c=c["BLUE_HOVER"],
            width=170,
            height=34,
        ).pack(side="right")

        tk.Label(
            self.page_content,
            text="Saved Process Sets",
            font=("Segoe UI", 10, "bold"),
            fg=c["WHITE"],
            bg=c["BG"],
        ).pack(anchor="w", pady=(6, 2))

        set_cols = ("Set ID", "Saved At", "Processes", "Preview")
        self.process_sets_table = ttk.Treeview(
            self.page_content, columns=set_cols, show="headings", height=3
        )
        for col in set_cols:
            self.process_sets_table.heading(col, text=col)
            self.process_sets_table.column(
                col, width=260 if col == "Preview" else 120, anchor="center"
            )
        self.process_sets_table.pack(fill="x", pady=2)
        self.refresh_process_sets_table()

        set_btns = tk.Frame(self.page_content, bg=c["BG"])
        set_btns.pack(fill="x", pady=(4, 2))
        self.make_gradient_button(
            set_btns,
            "LOAD SELECTED SET",
            self.load_selected_process_set,
            start_c=c["GREEN"],
            end_c=c["GREEN_HOVER"],
            width=160,
            height=32,
        ).pack(side="left", padx=(0, 6))
        self.make_gradient_button(
            set_btns,
            "LOAD & RUN SET →",
            self.load_and_run_selected_set,
            start_c=c["BLUE"],
            end_c=c["BLUE_HOVER"],
            width=165,
            height=32,
        ).pack(side="left", padx=(0, 6))
        self.make_gradient_button(
            set_btns,
            "DELETE SET",
            self.delete_selected_process_set,
            start_c=c["RED"],
            end_c="#B91C1C",
            width=120,
            height=32,
        ).pack(side="left")

    def save_process_set(self):
        if not self.processes:
            messagebox.showwarning("Empty List", "Add at least one process before saving.")
            return
        preview = ", ".join(
            f"{p['id']}(AT={p['arrival']},BT={p['burst']},P={p['priority']})"
            for p in self.processes[:4]
        )
        if len(self.processes) > 4:
            preview += f" +{len(self.processes) - 4} more"

        saved_set = {
            "id": f"SET-{len(self.saved_process_sets) + 1:03d}",
            "time": datetime.now().strftime("%H:%M:%S"),
            "count": len(self.processes),
            "preview": preview,
            "items": deepcopy(self.processes),
        }
        self.saved_process_sets.append(saved_set)
        self.refresh_process_sets_table()
        messagebox.showinfo(
            "Saved", f"Saved {saved_set['id']} ({saved_set['count']} processes)."
        )

    def refresh_process_sets_table(self):
        if (
            not hasattr(self, "process_sets_table")
            or not self.process_sets_table.winfo_exists()
        ):
            return
        for item in self.process_sets_table.get_children():
            self.process_sets_table.delete(item)
        for s in self.saved_process_sets:
            self.process_sets_table.insert(
                "", "end", values=(s["id"], s["time"], s["count"], s["preview"])
            )

    def _get_selected_process_set(self):
        if (
            not hasattr(self, "process_sets_table")
            or not self.process_sets_table.winfo_exists()
        ):
            return None
        selected = self.process_sets_table.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Select a saved process set first.")
            return None
        set_id = self.process_sets_table.item(selected[0])["values"][0]
        return next((s for s in self.saved_process_sets if s["id"] == set_id), None)

    def load_selected_process_set(self):
        target = self._get_selected_process_set()
        if not target:
            return
        self.processes = deepcopy(target["items"])
        for idx, p in enumerate(self.processes):
            p["order"] = idx
        self.results.clear()
        self.current_result = None
        self.refresh_process_table()
        messagebox.showinfo("Loaded", f"Loaded {target['id']} into current process list.")

    def load_and_run_selected_set(self):
        target = self._get_selected_process_set()
        if not target:
            return
        self.processes = deepcopy(target["items"])
        for idx, p in enumerate(self.processes):
            p["order"] = idx
        self.results.clear()
        self.current_result = None
        self.show_simulation()

    def delete_selected_process_set(self):
        if (
            not hasattr(self, "process_sets_table")
            or not self.process_sets_table.winfo_exists()
        ):
            return
        selected = self.process_sets_table.selection()
        if not selected:
            messagebox.showwarning(
                "No Selection", "Select a saved process set to delete."
            )
            return
        selected_ids = {
            self.process_sets_table.item(item)["values"][0] for item in selected
        }
        self.saved_process_sets = [
            s for s in self.saved_process_sets if s["id"] not in selected_ids
        ]
        self.refresh_process_sets_table()
        messagebox.showinfo("Deleted", "Selected process set(s) deleted.")

    def add_process(self):
        process_id = self.entries["Process ID"].get().strip()
        try:
            arrival = int(self.entries["Arrival Time"].get())
            burst = int(self.entries["Burst Time"].get())
            priority = int(self.entries["Priority"].get())

            if not process_id:
                raise ValueError("Process ID is required.")
            if arrival < 0:
                raise ValueError("Arrival time cannot be negative.")
            if burst <= 0:
                raise ValueError("Burst time must be greater than zero.")
            if priority < 0:
                raise ValueError("Priority cannot be negative.")

            if any(p["id"].lower() == process_id.lower() for p in self.processes):
                messagebox.showerror("Duplicate ID", "This Process ID already exists.")
                return

            self.processes.append(
                {
                    "id": process_id,
                    "arrival": arrival,
                    "burst": burst,
                    "priority": priority,
                    "order": len(self.processes),
                }
            )
            self.results.clear()
            self.current_result = None

            for entry in self.entries.values():
                entry.delete(0, tk.END)

            self.refresh_process_table()
            messagebox.showinfo("Success", f"Process {process_id} added successfully!")
        except ValueError as error:
            messagebox.showerror(
                "Invalid Input", str(error) or "Enter valid integer values."
            )

    def refresh_process_table(self):
        if not hasattr(self, "process_table") or not self.process_table.winfo_exists():
            return
        for item in self.process_table.get_children():
            self.process_table.delete(item)
        for p in self.processes:
            self.process_table.insert(
                "", "end", values=(p["id"], p["arrival"], p["burst"], p["priority"])
            )

    def delete_process(self):
        selected = self.process_table.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Select a process first.")
            return
        selected_ids = [self.process_table.item(item)["values"][0] for item in selected]
        self.processes = [p for p in self.processes if p["id"] not in selected_ids]
        for idx, p in enumerate(self.processes):
            p["order"] = idx
        self.results.clear()
        self.current_result = None
        self.refresh_process_table()
        messagebox.showinfo("Deleted", "Selected processes deleted.")

    def clear_processes(self):
        if not self.processes:
            return
        if messagebox.askyesno("Confirm", "Delete all processes?"):
            self.processes.clear()
            self.results.clear()
            self.current_result = None
            self.refresh_process_table()

    # ======================================================
    # SIMULATION SETUP & EXECUTION
    # ======================================================

    def show_simulation(self):
        self.clear_page("Simulation Setup")
        c = self.colors

        card = self.make_card(self.page_content, padx=18, pady=14)
        card.pack(fill="x", pady=6)

        tk.Label(
            card,
            text="Select Scheduling Algorithm",
            font=("Segoe UI", 12, "bold"),
            fg=c["WHITE"],
            bg=c["CARD"],
        ).pack(anchor="w", pady=(0, 8))

        combo = ttk.Combobox(
            card,
            textvariable=self.selected_algo_var,
            values=ALGORITHMS,
            state="readonly",
            font=("Segoe UI", 10),
            width=24,
        )
        combo.pack(anchor="w", pady=(0, 10))

        mode_row = tk.Frame(card, bg=c["CARD"])
        mode_row.pack(anchor="w", pady=(0, 12))
        tk.Label(
            mode_row,
            text="Priority Mode:",
            font=("Segoe UI", 10, "bold"),
            fg=c["WHITE"],
            bg=c["CARD"],
        ).pack(side="left", padx=(0, 10))

        for mode_name in ("Non-preemptive", "Preemptive"):
            tk.Radiobutton(
                mode_row,
                text=mode_name,
                variable=self.priority_mode,
                value=mode_name,
                bg=c["CARD"],
                fg=c["WHITE"],
                selectcolor=c["CARD2"],
                activebackground=c["CARD"],
                activeforeground=c["WHITE"],
                font=("Segoe UI", 9),
            ).pack(side="left", padx=6)

        btn_row = tk.Frame(card, bg=c["CARD"])
        btn_row.pack(anchor="w")

        self.make_gradient_button(
            btn_row,
            "RUN SIMULATION",
            self.run_selected_simulation,
            start_c=c["GREEN"],
            end_c=c["GREEN_HOVER"],
            h_start=c["BLUE"],
            h_end=c["BLUE_HOVER"],
            width=165,
            height=38,
        ).pack(side="left", padx=(0, 10))

        self.make_gradient_button(
            btn_row,
            "RUN ALL ALGORITHMS",
            self.run_all_simulations,
            start_c=c["BLUE"],
            end_c=c["BLUE_HOVER"],
            h_start=c["PURPLE"],
            h_end="#7C3AED",
            width=185,
            height=38,
        ).pack(side="left")

        info_card = self.make_card(self.page_content, padx=18, pady=12)
        info_card.pack(fill="x", pady=8)
        tk.Label(
            info_card,
            text=(
                f"Loaded Processes: {len(self.processes)} | "
                f"Saved Process Sets: {len(self.saved_process_sets)} | "
                f"Simulated Algorithms: {len(self.results)}"
            ),
            font=("Segoe UI", 10, "bold"),
            fg=c["GRAY"],
            bg=c["CARD"],
        ).pack(anchor="w")

    def run_selected_simulation(self):
        algo = self.selected_algo_var.get()
        mode = self.priority_mode.get()
        try:
            res = self.simulate(algo, mode)
            key = f"{algo} ({mode})" if algo == "Priority" else algo
            self.results[key] = res
            self.current_result = res
            self.current_algorithm = algo
            self.show_results()
        except ValueError as err:
            messagebox.showerror("Simulation Error", str(err))

    def run_all_simulations(self):
        if not self.processes:
            messagebox.showerror("Simulation Error", "Please add processes first.")
            return
        mode = self.priority_mode.get()
        for algo in ALGORITHMS:
            key = f"{algo} ({mode})" if algo == "Priority" else algo
            self.results[key] = self.simulate(algo, mode)
        self.current_result = next(iter(self.results.values()))
        self.show_comparison()

    # ======================================================
    # SCHEDULING ENGINE
    # ======================================================

    def simulate(self, algorithm, priority_mode="Non-preemptive"):
        if not self.processes:
            raise ValueError("Please add processes first.")

        jobs = deepcopy(self.processes)
        for p in jobs:
            p["remaining"] = p["burst"]
            p["first_start"] = None
            p["completion"] = None

        segments = []
        timeline_steps = [
            f"Algorithm: {algorithm} ({priority_mode if algorithm == 'Priority' else 'Standard'})"
        ]

        def add_segment(pid, start, end):
            if end <= start:
                return
            if segments and segments[-1]["pid"] == pid:
                segments[-1]["end"] = end
            else:
                segments.append({"pid": pid, "start": start, "end": end})

        if algorithm == "FCFS":
            time = 0
            ordered = sorted(jobs, key=lambda p: (p["arrival"], p["order"]))
            for p in ordered:
                if time < p["arrival"]:
                    timeline_steps.append(
                        f"• [t={time} → t={p['arrival']}] CPU is IDLE."
                    )
                    add_segment("IDLE", time, p["arrival"])
                    time = p["arrival"]
                p["first_start"] = time
                start = time
                time += p["burst"]
                p["remaining"] = 0
                p["completion"] = time
                timeline_steps.append(
                    f"• [t={start} → t={time}] Process {p['id']} runs [CT={time}]"
                )
                add_segment(p["id"], start, time)

        elif algorithm == "SJF" or (
            algorithm == "Priority" and priority_mode == "Non-preemptive"
        ):
            time = 0
            completed = 0
            total = len(jobs)
            while completed < total:
                available = [
                    p for p in jobs if p["arrival"] <= time and p["remaining"] > 0
                ]
                if not available:
                    next_arrival = min(
                        p["arrival"] for p in jobs if p["remaining"] > 0
                    )
                    timeline_steps.append(
                        f"• [t={time} → t={next_arrival}] CPU is IDLE."
                    )
                    add_segment("IDLE", time, next_arrival)
                    time = next_arrival
                    continue
                if algorithm == "SJF":
                    chosen = min(
                        available,
                        key=lambda p: (p["burst"], p["arrival"], p["order"]),
                    )
                else:
                    chosen = min(
                        available,
                        key=lambda p: (p["priority"], p["arrival"], p["order"]),
                    )
                chosen["first_start"] = time
                start = time
                time += chosen["remaining"]
                chosen["remaining"] = 0
                chosen["completion"] = time
                completed += 1
                timeline_steps.append(
                    f"• [t={start} → t={time}] Process {chosen['id']} executed [CT={time}]"
                )
                add_segment(chosen["id"], start, time)

        elif algorithm == "SRTF" or (
            algorithm == "Priority" and priority_mode == "Preemptive"
        ):
            time = min(p["arrival"] for p in jobs)
            completed = 0
            total = len(jobs)
            while completed < total:
                available = [
                    p for p in jobs if p["arrival"] <= time and p["remaining"] > 0
                ]
                if not available:
                    next_arrival = min(
                        p["arrival"] for p in jobs if p["remaining"] > 0
                    )
                    timeline_steps.append(
                        f"• [t={time} → t={next_arrival}] CPU is IDLE."
                    )
                    add_segment("IDLE", time, next_arrival)
                    time = next_arrival
                    continue
                if algorithm == "SRTF":
                    chosen = min(
                        available,
                        key=lambda p: (p["remaining"], p["arrival"], p["order"]),
                    )
                else:
                    chosen = min(
                        available,
                        key=lambda p: (p["priority"], p["arrival"], p["order"]),
                    )
                if chosen["first_start"] is None:
                    chosen["first_start"] = time
                start = time
                time += 1
                chosen["remaining"] -= 1
                timeline_steps.append(
                    f"• [t={start} → t={time}] Process {chosen['id']} runs 1 unit (Rem={chosen['remaining']})"
                )
                add_segment(chosen["id"], start, time)
                if chosen["remaining"] == 0:
                    chosen["completion"] = time
                    completed += 1
                    timeline_steps.append(
                        f"  └─ Process {chosen['id']} completed at t={time}"
                    )
        else:
            raise ValueError("Unknown algorithm.")

        output = []
        process_cards = []
        for p in sorted(jobs, key=lambda p: p["order"]):
            ct = p["completion"]
            tat = ct - p["arrival"]
            wt = tat - p["burst"]
            rt = p["first_start"] - p["arrival"]

            output.append(
                {
                    "id": p["id"],
                    "arrival": p["arrival"],
                    "burst": p["burst"],
                    "priority": p["priority"],
                    "ct": ct,
                    "tat": tat,
                    "wt": wt,
                    "rt": rt,
                }
            )

            process_cards.append(
                {
                    "id": p["id"],
                    "breakdown": (
                        f"Process {p['id']} (AT={p['arrival']}, BT={p['burst']}):\n"
                        f"  • CT = {ct}\n"
                        f"  • TAT = CT - AT = {ct} - {p['arrival']} = {tat}\n"
                        f"  • WT  = TAT - BT = {tat} - {p['burst']} = {wt}\n"
                        f"  • RT  = Start - AT = {p['first_start']} - {p['arrival']} = {rt}"
                    ),
                }
            )

        count = len(output)
        avg_tat = sum(row["tat"] for row in output) / count if count else 0.0
        avg_wt = sum(row["wt"] for row in output) / count if count else 0.0
        avg_rt = sum(row["rt"] for row in output) / count if count else 0.0
        total_time = segments[-1]["end"] if segments else 0
        busy_time = sum(
            seg["end"] - seg["start"] for seg in segments if seg["pid"] != "IDLE"
        )
        cpu_util = (busy_time / total_time * 100) if total_time > 0 else 0.0

        return {
            "algorithm": algorithm,
            "mode": priority_mode if algorithm == "Priority" else "Standard",
            "rows": output,
            "segments": segments,
            "steps": timeline_steps,
            "cards": process_cards,
            "avg_tat": avg_tat,
            "avg_wt": avg_wt,
            "avg_rt": avg_rt,
            "cpu_util": cpu_util,
            "total_time": total_time,
        }

    # ======================================================
    # SIMULATION RESULTS, FORMULA BREAKDOWN & VISUAL SOLUTION
    # ======================================================

    def show_results(self):
        self.clear_page("Simulation Results")
        c = self.colors

        if not self.current_result:
            empty_card = self.make_card(self.page_content, padx=20, pady=20)
            empty_card.pack(fill="x", pady=10)
            tk.Label(
                empty_card,
                text="No simulation result available yet.",
                font=("Segoe UI", 12, "bold"),
                fg=c["WHITE"],
                bg=c["CARD"],
            ).pack(anchor="w")
            tk.Label(
                empty_card,
                text="Add processes and run a scheduling algorithm first.",
                font=("Segoe UI", 9),
                fg=c["GRAY"],
                bg=c["CARD"],
            ).pack(anchor="w", pady=(4, 12))
            self.make_gradient_button(
                empty_card,
                "GO TO SIMULATION SETUP →",
                self.show_simulation,
                width=200,
                height=36,
            ).pack(anchor="w")
            return

        res = self.current_result

        scroll_canvas = tk.Canvas(
            self.page_content, bg=c["BG"], highlightthickness=0, bd=0
        )
        scrollbar = ttk.Scrollbar(
            self.page_content, orient="vertical", command=scroll_canvas.yview
        )
        body = tk.Frame(scroll_canvas, bg=c["BG"])

        body.bind(
            "<Configure>",
            lambda e: scroll_canvas.configure(scrollregion=scroll_canvas.bbox("all")),
        )
        win_id = scroll_canvas.create_window((0, 0), window=body, anchor="nw")
        scroll_canvas.bind(
            "<Configure>", lambda e: scroll_canvas.itemconfig(win_id, width=e.width)
        )
        scroll_canvas.configure(yscrollcommand=scrollbar.set)

        scroll_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        summary = tk.Frame(body, bg=c["BG"])
        summary.pack(fill="x", pady=(0, 8))
        self.stat_card(summary, "AVG TURNAROUND", f"{res['avg_tat']:.2f}", c["BLUE"])
        self.stat_card(summary, "AVG WAITING", f"{res['avg_wt']:.2f}", c["GREEN"])
        self.stat_card(summary, "AVG RESPONSE", f"{res['avg_rt']:.2f}", c["PURPLE"])
        self.stat_card(
            summary, "CPU UTILIZATION", f"{res['cpu_util']:.1f}%", c["YELLOW"]
        )

        gantt_card = self.make_card(body, padx=14, pady=10)
        gantt_card.pack(fill="x", pady=4)
        tk.Label(
            gantt_card,
            text=f"Gantt Chart — {res['algorithm']} ({res['mode']})",
            font=("Segoe UI", 11, "bold"),
            fg=c["WHITE"],
            bg=c["CARD"],
        ).pack(anchor="w", pady=(0, 6))

        canvas = tk.Canvas(
            gantt_card,
            height=78,
            bg=c["CARD2"],
            highlightthickness=1,
            highlightbackground=c["BORDER"],
        )
        canvas.pack(fill="x")
        self.draw_gantt(canvas, res["segments"])

        cols = ("Process", "AT", "BT", "Priority", "CT", "TAT", "WT", "RT")
        table = ttk.Treeview(
            body, columns=cols, show="headings", height=min(6, max(3, len(res["rows"])))
        )
        for col in cols:
            table.heading(col, text=col)
            table.column(col, width=95, anchor="center")
        table.pack(fill="x", pady=8)

        for r in res["rows"]:
            table.insert(
                "",
                "end",
                values=(
                    r["id"],
                    r["arrival"],
                    r["burst"],
                    r["priority"],
                    r["ct"],
                    r["tat"],
                    r["wt"],
                    r["rt"],
                ),
            )

        action_bar = tk.Frame(body, bg=c["BG"])
        action_bar.pack(fill="x", pady=(2, 10))

        self.make_gradient_button(
            action_bar,
            "COMPARE ALGORITHMS →",
            self.show_comparison,
            start_c=c["BLUE"],
            end_c=c["BLUE_HOVER"],
            width=195,
            height=36,
        ).pack(side="left")

        tk.Label(
            body,
            text="FORMULA BREAKDOWN (CT, TAT, WT, RT)",
            font=("Segoe UI", 11, "bold"),
            fg=c["WHITE"],
            bg=c["BG"],
        ).pack(anchor="w", pady=(4, 4))

        cards_grid = tk.Frame(body, bg=c["BG"])
        cards_grid.pack(fill="x", pady=(0, 8))

        for idx, card_data in enumerate(res.get("cards", [])):
            f_card = self.make_card(cards_grid, padx=12, pady=8)
            f_card.grid(
                row=idx // 2,
                column=idx % 2,
                sticky="nsew",
                padx=4,
                pady=4,
            )
            cards_grid.columnconfigure(idx % 2, weight=1)

            tk.Label(
                f_card,
                text=card_data["breakdown"],
                font=("Consolas", 9),
                fg=c["WHITE"],
                bg=c["CARD"],
                justify="left",
            ).pack(anchor="w")

        steps_card = self.make_card(body, padx=14, pady=10)
        steps_card.pack(fill="x", pady=(4, 12))

        tk.Label(
            steps_card,
            text="EXECUTION TIMELINE & VISUAL SOLUTION",
            font=("Segoe UI", 11, "bold"),
            fg=c["WHITE"],
            bg=c["CARD"],
        ).pack(anchor="w", pady=(0, 6))

        for step in res.get("steps", []):
            tk.Label(
                steps_card,
                text=step,
                font=("Consolas", 9),
                fg=c["GRAY"] if step.startswith("  └─") else c["WHITE"],
                bg=c["CARD"],
                justify="left",
            ).pack(anchor="w", pady=1)

    def draw_gantt(self, canvas, segments):
        canvas.update_idletasks()
        c = self.colors
        width = max(canvas.winfo_width(), 600)
        if not segments:
            return
        total_span = max(1, segments[-1]["end"] - segments[0]["start"])
        margin = 16
        usable_w = max(100, width - margin * 2)
        palette = [c["BLUE"], c["GREEN"], c["PURPLE"], c["YELLOW"], c["RED"]]
        pid_colors = {}

        for seg in segments:
            pid = seg["pid"]
            if pid == "IDLE":
                fill = c["IDLE"]
            else:
                if pid not in pid_colors:
                    pid_colors[pid] = palette[len(pid_colors) % len(palette)]
                fill = pid_colors[pid]

            x1 = (
                margin + ((seg["start"] - segments[0]["start"]) / total_span) * usable_w
            )
            x2 = (
                margin + ((seg["end"] - segments[0]["start"]) / total_span) * usable_w
            )
            canvas.create_rectangle(
                x1, 14, max(x1 + 4, x2), 50, fill=fill, outline=c["BORDER"]
            )
            canvas.create_text(
                (x1 + x2) / 2,
                32,
                text=pid,
                fill="#F8FAFC",
                font=("Segoe UI", 9, "bold"),
            )
            canvas.create_text(
                x1, 63, text=str(seg["start"]), fill=c["GRAY"], font=("Segoe UI", 8)
            )

        last_x = margin + usable_w
        canvas.create_text(
            last_x, 63, text=str(segments[-1]["end"]), fill=c["GRAY"], font=("Segoe UI", 8)
        )

    # ======================================================
    # ALGORITHM COMPARISON (COMPARISON ONLY + DETAILED EXPLANATION)
    # ======================================================

    def build_detailed_comparison(self):
        items = list(self.results.items())
        if len(items) == 1:
            name, res = items[0]
            return {
                "overview": (
                    f"Only {name} has been run on the current process set. "
                    f"It finished in {res['total_time']} time units with an Average Waiting Time "
                    f"of {res['avg_wt']:.2f}, Average Turnaround Time of {res['avg_tat']:.2f}, "
                    f"Average Response Time of {res['avg_rt']:.2f}, and CPU Utilization of "
                    f"{res['cpu_util']:.1f}%. Click 'Run All Algorithms' in Simulation Setup to compare "
                    f"FCFS, SJF, SRTF, and Priority side by side."
                ),
                "bullets": [
                    f"Waiting Time (WT): {res['avg_wt']:.2f} average units spent waiting in the ready queue.",
                    f"Turnaround Time (TAT): {res['avg_tat']:.2f} average units from arrival to completion.",
                    f"Response Time (RT): {res['avg_rt']:.2f} average units until first CPU execution.",
                    f"CPU Utilization: {res['cpu_util']:.1f}% active CPU time across total schedule span.",
                ],
            }

        best_wt_name, best_wt_res = min(
            items, key=lambda kv: (kv[1]["avg_wt"], kv[1]["avg_tat"])
        )
        worst_wt_name, worst_wt_res = max(
            items, key=lambda kv: (kv[1]["avg_wt"], kv[1]["avg_tat"])
        )
        best_tat_name, best_tat_res = min(
            items, key=lambda kv: (kv[1]["avg_tat"], kv[1]["avg_wt"])
        )
        best_rt_name, best_rt_res = min(
            items, key=lambda kv: (kv[1]["avg_rt"], kv[1]["avg_wt"])
        )
        best_util_name, best_util_res = max(
            items, key=lambda kv: (kv[1]["cpu_util"], -kv[1]["avg_wt"])
        )

        overview = (
            f"For the current {len(self.processes)} process(es), {best_wt_name} is the most efficient "
            f"in minimizing waiting time (Avg WT = {best_wt_res['avg_wt']:.2f}), while {best_tat_name} "
            f"delivers the fastest overall completion per process (Avg TAT = {best_tat_res['avg_tat']:.2f}). "
            f"By contrast, {worst_wt_name} has the highest Average Waiting Time ({worst_wt_res['avg_wt']:.2f}), "
            f"meaning processes wait longer in line before finishing."
        )

        bullets = [
            (
                f"Lowest Waiting Time: {best_wt_name} ({best_wt_res['avg_wt']:.2f}) vs. "
                f"Highest: {worst_wt_name} ({worst_wt_res['avg_wt']:.2f}) — lower WT means less time "
                f"sitting idle in the ready queue."
            ),
            (
                f"Fastest Turnaround Time: {best_tat_name} ({best_tat_res['avg_tat']:.2f}) — "
                f"measures total time from arrival to completion (CT - AT)."
            ),
            (
                f"Quickest First Response: {best_rt_name} ({best_rt_res['avg_rt']:.2f}) — "
                f"preemptive or shorter-job scheduling often helps processes start sooner."
            ),
            (
                f"CPU Utilization: {best_util_name} leads at {best_util_res['cpu_util']:.1f}% "
                f"(active non-idle time divided by total schedule time)."
            ),
        ]

        return {"overview": overview, "bullets": bullets}

    def show_comparison(self):
        self.clear_page("Algorithm Comparison")
        c = self.colors

        if not self.results:
            card = self.make_card(self.page_content, padx=20, pady=20)
            card.pack(fill="x", pady=10)
            tk.Label(
                card,
                text="No algorithm simulations to compare yet.",
                font=("Segoe UI", 12, "bold"),
                fg=c["WHITE"],
                bg=c["CARD"],
            ).pack(anchor="w")
            tk.Label(
                card,
                text="Add processes and run one or all algorithms in Simulation Setup.",
                font=("Segoe UI", 9),
                fg=c["GRAY"],
                bg=c["CARD"],
            ).pack(anchor="w", pady=(4, 12))
            self.make_gradient_button(
                card,
                "GO TO SIMULATION SETUP →",
                self.show_simulation,
                width=200,
                height=36,
            ).pack(anchor="w")
            return

        detail = self.build_detailed_comparison()

        summary_card = self.make_card(self.page_content, padx=16, pady=12)
        summary_card.pack(fill="x", pady=(2, 8))

        tk.Label(
            summary_card,
            text="DETAILED COMPARISON ANALYSIS",
            font=("Segoe UI", 11, "bold"),
            fg=c["BLUE"],
            bg=c["CARD"],
        ).pack(anchor="w", pady=(0, 4))

        tk.Label(
            summary_card,
            text=detail["overview"],
            font=("Segoe UI", 10),
            fg=c["WHITE"],
            bg=c["CARD"],
            wraplength=920,
            justify="left",
        ).pack(anchor="w", pady=(0, 8))

        for line in detail["bullets"]:
            tk.Label(
                summary_card,
                text=f"• {line}",
                font=("Segoe UI", 9),
                fg=c["GRAY"],
                bg=c["CARD"],
                wraplength=920,
                justify="left",
            ).pack(anchor="w", pady=2)

        tk.Label(
            self.page_content,
            text="SIDE-BY-SIDE METRICS TABLE",
            font=("Segoe UI", 11, "bold"),
            fg=c["WHITE"],
            bg=c["BG"],
        ).pack(anchor="w", pady=(6, 4))

        cols = (
            "Algorithm",
            "Avg TAT",
            "Avg WT",
            "Avg RT",
            "CPU Util %",
            "Total Time",
        )
        table = ttk.Treeview(
            self.page_content,
            columns=cols,
            show="headings",
            height=min(6, max(2, len(self.results))),
        )
        for col in cols:
            table.heading(col, text=col)
            table.column(
                col, width=180 if col == "Algorithm" else 115, anchor="center"
            )
        table.pack(fill="x", pady=(0, 10))

        for label, res in self.results.items():
            table.insert(
                "",
                "end",
                values=(
                    label,
                    f"{res['avg_tat']:.2f}",
                    f"{res['avg_wt']:.2f}",
                    f"{res['avg_rt']:.2f}",
                    f"{res['cpu_util']:.1f}%",
                    res["total_time"],
                ),
            )

        btn_row = tk.Frame(self.page_content, bg=c["BG"])
        btn_row.pack(anchor="w", pady=(2, 6))
        self.make_gradient_button(
            btn_row,
            "RUN ANOTHER ALGORITHM →",
            self.show_simulation,
            start_c=c["GREEN"],
            end_c=c["GREEN_HOVER"],
            width=210,
            height=36,
        ).pack(side="left")


if __name__ == "__main__":
    splash_root = tk.Tk()
    EntranceSplashScreen(splash_root)
    splash_root.mainloop()