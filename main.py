
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import time

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from core.config import (
    APP_NAME,
    APP_VERSION,
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    APP_BACKGROUND,
    PANEL_BACKGROUND,
    CARD_BACKGROUND,
    PRIMARY_COLOR,
    SECONDARY_COLOR,
    SUCCESS_COLOR,
    WARNING_COLOR,
    ERROR_COLOR,
    TEXT_COLOR,
    MUTED_TEXT_COLOR,
)
from core.input_loader import InputLoader
from modules.paging_tlb import PagingTLBSimulator
from modules.page_replacement import PageReplacementSimulator
from modules.belady_anomaly import BeladyAnomalySimulator


class VirtualMemoryApp:

    def __init__(self, root):
        self.root = root
        self.root.title(f"{APP_NAME} | v{APP_VERSION}")
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.minsize(1100, 680)
        self.root.configure(bg=APP_BACKGROUND)

        self.current_page = None
        self.reference_string = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
        self.last_replacement_result = None
        self.start_time = time.time()

        self.setup_styles()
        self.build_layout()
        self.show_dashboard()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background=CARD_BACKGROUND,
            foreground=TEXT_COLOR,
            fieldbackground=CARD_BACKGROUND,
            rowheight=32,
            borderwidth=0,
            font=("Segoe UI", 10)
        )

        style.configure(
            "Treeview.Heading",
            background=PANEL_BACKGROUND,
            foreground=PRIMARY_COLOR,
            font=("Segoe UI", 10, "bold"),
            relief="flat"
        )

        style.map(
            "Treeview",
            background=[("selected", SECONDARY_COLOR)],
            foreground=[("selected", "white")]
        )

        style.configure(
            "TCombobox",
            fieldbackground=CARD_BACKGROUND,
            background=PANEL_BACKGROUND,
            foreground=TEXT_COLOR
        )

    def build_layout(self):
        self.header = tk.Frame(
            self.root,
            bg=PANEL_BACKGROUND,
            height=76
        )
        self.header.pack(fill="x")
        self.header.pack_propagate(False)

        brand = tk.Frame(self.header, bg=PANEL_BACKGROUND)
        brand.pack(side="left", padx=25, pady=12)

        tk.Label(
            brand,
            text="◆  VIRTUAL MEMORY",
            bg=PANEL_BACKGROUND,
            fg=PRIMARY_COLOR,
            font=("Segoe UI", 19, "bold")
        ).pack(anchor="w")

        tk.Label(
            brand,
            text="MANAGEMENT SIMULATOR",
            bg=PANEL_BACKGROUND,
            fg=MUTED_TEXT_COLOR,
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w")

        self.header_status = tk.Label(
            self.header,
            text="● SYSTEM READY",
            bg=PANEL_BACKGROUND,
            fg=SUCCESS_COLOR,
            font=("Segoe UI", 9, "bold")
        )
        self.header_status.pack(side="right", padx=25)

        self.body = tk.Frame(
            self.root,
            bg=APP_BACKGROUND
        )
        self.body.pack(fill="both", expand=True)

        self.sidebar = tk.Frame(
            self.body,
            bg=PANEL_BACKGROUND,
            width=225
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar,
            text="NAVIGATION",
            bg=PANEL_BACKGROUND,
            fg=MUTED_TEXT_COLOR,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w", padx=20, pady=(25, 15))

        self.add_nav_button("⌂   Dashboard", self.show_dashboard)
        self.add_nav_button("▦   Paging & TLB", self.show_paging)
        self.add_nav_button("◫   Page Replacement", self.show_replacement)
        self.add_nav_button("▤   Belady's Anomaly", self.show_belady)

        tk.Frame(
            self.sidebar,
            bg="#20344B",
            height=1
        ).pack(fill="x", padx=18, pady=22)

        tk.Label(
            self.sidebar,
            text="PROJECT INFORMATION",
            bg=PANEL_BACKGROUND,
            fg=MUTED_TEXT_COLOR,
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w", padx=20, pady=5)

        tk.Label(
            self.sidebar,
            text="OS200\nOperating Systems\n\nPython + Tkinter\nMatplotlib",
            bg=PANEL_BACKGROUND,
            fg=TEXT_COLOR,
            justify="left",
            font=("Segoe UI", 9),
        ).pack(anchor="w", padx=20, pady=8)

        self.workspace = tk.Frame(
            self.body,
            bg=APP_BACKGROUND
        )
        self.workspace.pack(
            side="left",
            fill="both",
            expand=True,
            padx=22,
            pady=20
        )

        self.footer = tk.Label(
            self.root,
            text="VIRTUAL MEMORY MANAGEMENT SIMULATOR  |  OS200  |  READY",
            bg=PANEL_BACKGROUND,
            fg=MUTED_TEXT_COLOR,
            anchor="w",
            padx=20,
            pady=8,
            font=("Segoe UI", 8)
        )
        self.footer.pack(fill="x")

    def add_nav_button(self, text, command):
        button = tk.Button(
            self.sidebar,
            text=text,
            command=command,
            bg=PANEL_BACKGROUND,
            fg=TEXT_COLOR,
            activebackground=CARD_BACKGROUND,
            activeforeground=PRIMARY_COLOR,
            relief="flat",
            anchor="w",
            padx=20,
            pady=13,
            font=("Segoe UI", 10),
            cursor="hand2"
        )
        button.pack(fill="x", padx=8, pady=2)

        button.bind(
            "<Enter>",
            lambda event: button.configure(fg=PRIMARY_COLOR)
        )
        button.bind(
            "<Leave>",
            lambda event: button.configure(fg=TEXT_COLOR)
        )

    def clear_workspace(self):
        for widget in self.workspace.winfo_children():
            widget.destroy()

    def page_heading(self, title, subtitle):
        tk.Label(
            self.workspace,
            text=title,
            bg=APP_BACKGROUND,
            fg=TEXT_COLOR,
            font=("Segoe UI", 23, "bold")
        ).pack(anchor="w")

        tk.Label(
            self.workspace,
            text=subtitle,
            bg=APP_BACKGROUND,
            fg=MUTED_TEXT_COLOR,
            font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(4, 18))

    def create_card(self, parent, title, value, color=PRIMARY_COLOR):
        card = tk.Frame(
            parent,
            bg=CARD_BACKGROUND,
            padx=18,
            pady=15,
            highlightbackground="#203B54",
            highlightthickness=1
        )

        tk.Label(
            card,
            text=title.upper(),
            bg=CARD_BACKGROUND,
            fg=MUTED_TEXT_COLOR,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w")

        tk.Label(
            card,
            text=str(value),
            bg=CARD_BACKGROUND,
            fg=color,
            font=("Segoe UI", 22, "bold")
        ).pack(anchor="w", pady=(8, 0))

        return card

    def show_dashboard(self):
        self.current_page = "dashboard"
        self.clear_workspace()

        self.page_heading(
            "Virtual Memory Dashboard",
            "Monitor memory management simulations and algorithm performance."
        )

        stats = tk.Frame(self.workspace, bg=APP_BACKGROUND)
        stats.pack(fill="x", pady=8)

        cards = [
            ("Algorithms", "04", PRIMARY_COLOR),
            ("Memory Modules", "03", SUCCESS_COLOR),
            ("Reference Pages", len(self.reference_string), WARNING_COLOR),
            ("Application", "READY", SUCCESS_COLOR)
        ]

        for index, (title, value, color) in enumerate(cards):
            card = self.create_card(stats, title, value, color)
            card.grid(row=0, column=index, padx=6, sticky="nsew")
            stats.grid_columnconfigure(index, weight=1)

        section = tk.Frame(
            self.workspace,
            bg=PANEL_BACKGROUND,
            padx=22,
            pady=20
        )
        section.pack(fill="both", expand=True, pady=18)

        tk.Label(
            section,
            text="SIMULATION MODULES",
            bg=PANEL_BACKGROUND,
            fg=PRIMARY_COLOR,
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w", pady=(0, 15))

        modules = [
            (
                "01  PAGING & TLB",
                "Translate virtual addresses into physical addresses. "
                "Explore TLB hits, misses and page faults.",
                self.show_paging
            ),
            (
                "02  PAGE REPLACEMENT",
                "Compare FIFO, LRU, Optimal and Clock page replacement algorithms.",
                self.show_replacement
            ),
            (
                "03  BELADY'S ANOMALY",
                "Investigate how increasing the number of frames can "
                "sometimes increase FIFO page faults.",
                self.show_belady
            )
        ]

        for title, description, command in modules:
            item = tk.Frame(
                section,
                bg=CARD_BACKGROUND,
                padx=16,
                pady=13
            )
            item.pack(fill="x", pady=6)

            tk.Label(
                item,
                text=title,
                bg=CARD_BACKGROUND,
                fg=TEXT_COLOR,
                font=("Segoe UI", 11, "bold")
            ).pack(anchor="w")

            tk.Label(
                item,
                text=description,
                bg=CARD_BACKGROUND,
                fg=MUTED_TEXT_COLOR,
                font=("Segoe UI", 9),
                wraplength=850,
                justify="left"
            ).pack(anchor="w", pady=5)

            tk.Button(
                item,
                text="OPEN MODULE  →",
                command=command,
                bg=SECONDARY_COLOR,
                fg="white",
                activebackground=PRIMARY_COLOR,
                relief="flat",
                padx=13,
                pady=7,
                cursor="hand2",
                font=("Segoe UI", 9, "bold")
            ).pack(anchor="e", pady=(5, 0))



    def show_paging(self):
        self.current_page = "paging"
        self.clear_workspace()

        self.page_heading(
            "Paging & TLB Simulation",
            "Translate virtual addresses using page tables and the Translation Lookaside Buffer."
        )

        controls = tk.Frame(
            self.workspace,
            bg=PANEL_BACKGROUND,
            padx=18,
            pady=16
        )
        controls.pack(fill="x", pady=5)

        tk.Label(
            controls,
            text="PAGE SIZE (BYTES)",
            bg=PANEL_BACKGROUND,
            fg=MUTED_TEXT_COLOR
        ).grid(row=0, column=0, sticky="w")

        tk.Label(
            controls,
            text="FRAME COUNT",
            bg=PANEL_BACKGROUND,
            fg=MUTED_TEXT_COLOR
        ).grid(row=0, column=1, sticky="w", padx=15)

        tk.Label(
            controls,
            text="TLB SIZE",
            bg=PANEL_BACKGROUND,
            fg=MUTED_TEXT_COLOR
        ).grid(row=0, column=2, sticky="w", padx=15)

        page_size = tk.Entry(
            controls,
            bg=CARD_BACKGROUND,
            fg=TEXT_COLOR,
            insertbackground=TEXT_COLOR,
            relief="flat",
            width=12
        )
        page_size.insert(0, "1024")
        page_size.grid(row=1, column=0, pady=8, sticky="w")

        frame_count = tk.Entry(
            controls,
            bg=CARD_BACKGROUND,
            fg=TEXT_COLOR,
            insertbackground=TEXT_COLOR,
            relief="flat",
            width=12
        )
        frame_count.insert(0, "4")
        frame_count.grid(row=1, column=1, padx=15, pady=8, sticky="w")

        tlb_size = tk.Entry(
            controls,
            bg=CARD_BACKGROUND,
            fg=TEXT_COLOR,
            insertbackground=TEXT_COLOR,
            relief="flat",
            width=12
        )
        tlb_size.insert(0, "4")
        tlb_size.grid(row=1, column=2, padx=15, pady=8, sticky="w")

        tk.Label(
            controls,
            text="VIRTUAL ADDRESS",
            bg=PANEL_BACKGROUND,
            fg=MUTED_TEXT_COLOR
        ).grid(row=2, column=0, sticky="w", pady=(15, 0))

        address = tk.Entry(
            controls,
            bg=CARD_BACKGROUND,
            fg=TEXT_COLOR,
            insertbackground=TEXT_COLOR,
            relief="flat",
            width=20
        )
        address.insert(0, "100")
        address.grid(row=3, column=0, pady=8, sticky="w")

        result_area = tk.Frame(
            self.workspace,
            bg=CARD_BACKGROUND,
            padx=18,
            pady=15
        )
        result_area.pack(fill="both", expand=True, pady=12)

        tk.Label(
            result_area,
            text="TRANSLATION RESULT",
            bg=CARD_BACKGROUND,
            fg=PRIMARY_COLOR,
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w")

        result_text = tk.Label(
            result_area,
            text="Configure memory settings and translate an address.",
            bg=CARD_BACKGROUND,
            fg=TEXT_COLOR,
            justify="left",
            font=("Consolas", 11),
            wraplength=850
        )
        result_text.pack(anchor="w", pady=15)

        simulator_holder = {"simulator": None}

        def translate():
            try:
                ps = int(page_size.get())
                fc = int(frame_count.get())
                ts = int(tlb_size.get())
                virtual_address = int(address.get())

                if ps <= 0 or fc <= 0 or ts < 0:
                    raise ValueError(
                        "Page size and frame count must be positive. "
                        "TLB size cannot be negative."
                    )

                if virtual_address < 0:
                    raise ValueError("Virtual address cannot be negative.")

                if simulator_holder["simulator"] is None:
                    simulator_holder["simulator"] = PagingTLBSimulator(
                        ps, fc, ts
                    )

                    simulator_holder["simulator"].load_page(0, 0)
                    simulator_holder["simulator"].load_page(1, 1)
                    simulator_holder["simulator"].load_page(2, 2)
                    simulator_holder["simulator"].load_page(3, 3)

                simulator = simulator_holder["simulator"]

                if (
                    simulator.page_size != ps
                    or simulator.frame_count != fc
                    or simulator.tlb_size != ts
                ):
                    raise ValueError(
                        "Memory settings have changed. "
                        "Return to this module to start a new session."
                    )

                result = simulator.translate_address(virtual_address)
                statistics = simulator.get_statistics()

                status = (
                    "PAGE FAULT"
                    if result["page_fault"]
                    else result["tlb_status"]
                )

                result_text.configure(
                    text=(
                        f"Virtual Address: {result['virtual_address']}\n"
                        f"Page Number: {result['page_number']}\n"
                        f"Offset: {result['offset']}\n"
                        f"TLB Status: {result['tlb_status']}\n"
                        f"Translation Status: {status}\n"
                        f"Frame Number: {result['frame_number']}\n"
                        f"Physical Address: {result['physical_address']}\n\n"
                        f"TLB Hits: {statistics['tlb_hits']}\n"
                        f"TLB Misses: {statistics['tlb_misses']}\n"
                        f"Page Faults: {statistics['page_faults']}\n"
                        f"TLB Hit Rate: {statistics['tlb_hit_rate']:.2f}%"
                    ),
                    fg=ERROR_COLOR if result["page_fault"] else SUCCESS_COLOR
                )

            except (ValueError, KeyError) as error:
                messagebox.showerror("Translation Error", str(error))

        def reset():
            simulator_holder["simulator"] = None
            result_text.configure(
                text="Simulation reset. Enter an address to begin.",
                fg=TEXT_COLOR
            )

        tk.Button(
            controls,
            text="TRANSLATE ADDRESS",
            command=translate,
            bg=SECONDARY_COLOR,
            fg="white",
            relief="flat",
            padx=14,
            pady=9,
            cursor="hand2"
        ).grid(row=3, column=1, padx=15, sticky="w")

        tk.Button(
            controls,
            text="RESET",
            command=reset,
            bg="#33465C",
            fg="white",
            relief="flat",
            padx=18,
            pady=9,
            cursor="hand2"
        ).grid(row=3, column=2, padx=15, sticky="w")



    def show_replacement(self):
        self.current_page = "replacement"
        self.clear_workspace()

        self.page_heading(
            "Page Replacement Algorithms",
            "Simulate and compare FIFO, LRU, Optimal and Clock algorithms."
        )

        controls = tk.Frame(
            self.workspace,
            bg=PANEL_BACKGROUND,
            padx=15,
            pady=13
        )
        controls.pack(fill="x")

        tk.Label(
            controls,
            text="REFERENCE STRING",
            bg=PANEL_BACKGROUND,
            fg=MUTED_TEXT_COLOR
        ).grid(row=0, column=0, sticky="w")

        reference_entry = tk.Entry(
            controls,
            width=42,
            bg=CARD_BACKGROUND,
            fg=TEXT_COLOR,
            insertbackground=TEXT_COLOR,
            relief="flat"
        )
        reference_entry.insert(
            0,
            ", ".join(map(str, self.reference_string))
        )
        reference_entry.grid(row=1, column=0, padx=(0, 12), pady=7)

        tk.Label(
            controls,
            text="FRAMES",
            bg=PANEL_BACKGROUND,
            fg=MUTED_TEXT_COLOR
        ).grid(row=0, column=1, sticky="w")

        frames_entry = tk.Entry(
            controls,
            width=8,
            bg=CARD_BACKGROUND,
            fg=TEXT_COLOR,
            insertbackground=TEXT_COLOR,
            relief="flat"
        )
        frames_entry.insert(0, "3")
        frames_entry.grid(row=1, column=1, padx=8, pady=7)

        tk.Label(
            controls,
            text="ALGORITHM",
            bg=PANEL_BACKGROUND,
            fg=MUTED_TEXT_COLOR
        ).grid(row=0, column=2, sticky="w")

        algorithm = ttk.Combobox(
            controls,
            values=["FIFO", "LRU", "Optimal", "Clock"],
            state="readonly",
            width=12
        )
        algorithm.set("FIFO")
        algorithm.grid(row=1, column=2, padx=8, pady=7)

        def load_file():
            path = filedialog.askopenfilename(
                title="Load Reference String",
                filetypes=[
                    ("Supported files", "*.json *.csv"),
                    ("JSON files", "*.json"),
                    ("CSV files", "*.csv")
                ]
            )

            if not path:
                return

            try:
                pages = InputLoader.load_reference_string(path)
                reference_entry.delete(0, "end")
                reference_entry.insert(
                    0, ", ".join(map(str, pages))
                )
                messagebox.showinfo(
                    "Input Loaded",
                    f"Successfully loaded {len(pages)} page references."
                )
            except Exception as error:
                messagebox.showerror("Input Error", str(error))

        tk.Button(
            controls,
            text="LOAD CSV / JSON",
            command=load_file,
            bg="#33465C",
            fg="white",
            relief="flat",
            padx=10,
            pady=7
        ).grid(row=1, column=3, padx=8)

        actions = tk.Frame(
            self.workspace,
            bg=APP_BACKGROUND
        )
        actions.pack(fill="x", pady=10)

        results_area = tk.Frame(
            self.workspace,
            bg=PANEL_BACKGROUND,
            padx=12,
            pady=12
        )
        results_area.pack(fill="both", expand=True)

        summary = tk.Label(
            results_area,
            text="Run a simulation to see the results.",
            bg=PANEL_BACKGROUND,
            fg=PRIMARY_COLOR,
            font=("Segoe UI", 10, "bold")
        )
        summary.pack(anchor="w", pady=(0, 10))

        table_frame = tk.Frame(
            results_area,
            bg=PANEL_BACKGROUND
        )
        table_frame.pack(fill="both", expand=True)

        columns = (
            "Step", "Page", "Frames", "Status", "Faults", "Hits"
        )

        tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=9
        )

        for column in columns:
            tree.heading(column, text=column)
            tree.column(column, width=105, anchor="center")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=tree.yview
        )
        tree.configure(yscrollcommand=scrollbar.set)

        tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        chart_frame = tk.Frame(
            results_area,
            bg=PANEL_BACKGROUND
        )
        chart_frame.pack(fill="x", pady=(12, 0))

        chart_holder = {"canvas": None}

        def parse_references():
            values = reference_entry.get().replace(",", " ").split()

            if not values:
                raise ValueError("Enter a reference string.")

            try:
                pages = [int(value) for value in values]
            except ValueError:
                raise ValueError(
                    "Page references must contain integers only."
                )

            if any(page < 0 for page in pages):
                raise ValueError("Page numbers cannot be negative.")

            return pages

        
        def draw_chart(results):
            for widget in chart_frame.winfo_children():
                widget.destroy()

            # Comparison table heading
            comparison_title = ttk.Label(
                chart_frame,
                text="ALGORITHM PERFORMANCE COMPARISON",
                font=("Segoe UI", 11, "bold"),
                foreground=PRIMARY_COLOR,
                background=PANEL_BACKGROUND
            )
            comparison_title.pack(anchor="w", pady=(8, 6))

            # Comparison table
            columns = (
                "algorithm",
                "faults",
                "hits",
                "hit_rate",
                "fault_rate"
            )

            comparison_table = ttk.Treeview(
                chart_frame,
                columns=columns,
                show="headings",
                height=4
            )

            comparison_table.heading("algorithm", text="Algorithm")
            comparison_table.heading("faults", text="Page Faults")
            comparison_table.heading("hits", text="Hits")
            comparison_table.heading("hit_rate", text="Hit Rate")
            comparison_table.heading("fault_rate", text="Fault Rate")

            comparison_table.column("algorithm", width=130, anchor="center")
            comparison_table.column("faults", width=100, anchor="center")
            comparison_table.column("hits", width=80, anchor="center")
            comparison_table.column("hit_rate", width=100, anchor="center")
            comparison_table.column("fault_rate", width=100, anchor="center")

            for name, result in results.items():
                comparison_table.insert(
                    "",
                    "end",
                    values=(
                        name,
                        result["page_faults"],
                        result["hits"],
                        f'{result["hit_rate"]:.2f}%',
                        f'{result["fault_rate"]:.2f}%'
                    )
                )

            comparison_table.pack(fill="x", pady=(0, 12))

            # Page fault comparison chart
            figure = Figure(figsize=(7, 3.2), dpi=90)
            axis = figure.add_subplot(111)

            names = list(results.keys())
            faults = [
                results[name]["page_faults"]
                for name in names
            ]

            axis.bar(names, faults)
            axis.set_title("Page Fault Comparison")
            axis.set_ylabel("Page Faults")
            axis.set_facecolor(CARD_BACKGROUND)
            figure.patch.set_facecolor(PANEL_BACKGROUND)
            axis.tick_params(colors=TEXT_COLOR)
            axis.title.set_color(TEXT_COLOR)
            axis.yaxis.label.set_color(TEXT_COLOR)
            axis.spines["bottom"].set_color(MUTED_TEXT_COLOR)
            axis.spines["left"].set_color(MUTED_TEXT_COLOR)

            figure.tight_layout()

            canvas = FigureCanvasTkAgg(
                figure,
                master=chart_frame
            )
            canvas.draw()
            canvas.get_tk_widget().pack(fill="x")

            chart_holder["canvas"] = canvas


        def display_result(result):
            tree.delete(*tree.get_children())

            for item in result["history"]:
                frames = " | ".join(
                    "-" if frame is None else str(frame)
                    for frame in item["frames"]
                )

                tree.insert(
                    "",
                    "end",
                    values=(
                        item["step"],
                        item["page"],
                        frames,
                        item["status"],
                        item["page_faults"],
                        item["hits"]
                    )
                )

            summary.configure(
                text=(
                    f"{result['algorithm']}  |  "
                    f"Page Faults: {result['page_faults']}  |  "
                    f"Hits: {result['hits']}  |  "
                    f"Fault Rate: {result['fault_rate']:.2f}%"
                )
            )

        def run_simulation():
            try:
                pages = parse_references()
                frame_count = int(frames_entry.get())

                simulator = PageReplacementSimulator(
                    pages,
                    frame_count
                )

                result = simulator.simulate(algorithm.get())
                self.reference_string = pages
                self.last_replacement_result = result

                display_result(result)

                draw_chart({
                    result["algorithm"]: result
                })

            except (ValueError, KeyError) as error:
                messagebox.showerror("Simulation Error", str(error))

        def compare_algorithms():
            try:
                pages = parse_references()
                frame_count = int(frames_entry.get())

                simulator = PageReplacementSimulator(
                    pages,
                    frame_count
                )

                results = simulator.compare_algorithms()
                self.reference_string = pages

                selected = results[algorithm.get()]
                self.last_replacement_result = selected

                display_result(selected)
                draw_chart(results)

            except (ValueError, KeyError) as error:
                messagebox.showerror("Comparison Error", str(error))

        tk.Button(
            actions,
            text="▶ RUN SIMULATION",
            command=run_simulation,
            bg=SECONDARY_COLOR,
            fg="white",
            relief="flat",
            padx=15,
            pady=9
        ).pack(side="left", padx=(0, 8))

        tk.Button(
            actions,
            text="COMPARE ALL ALGORITHMS",
            command=compare_algorithms,
            bg=SUCCESS_COLOR,
            fg="#07111F",
            relief="flat",
            padx=15,
            pady=9
        ).pack(side="left")



    def show_belady(self):
        self.current_page = "belady"
        self.clear_workspace()

        self.page_heading(
            "Belady's Anomaly Analysis",
            "Investigate the relationship between memory frame count and FIFO page faults."
        )

        controls = tk.Frame(
            self.workspace,
            bg=PANEL_BACKGROUND,
            padx=18,
            pady=15
        )
        controls.pack(fill="x")

        tk.Label(
            controls,
            text="REFERENCE STRING",
            bg=PANEL_BACKGROUND,
            fg=MUTED_TEXT_COLOR
        ).grid(row=0, column=0, sticky="w")

        reference_entry = tk.Entry(
            controls,
            width=48,
            bg=CARD_BACKGROUND,
            fg=TEXT_COLOR,
            insertbackground=TEXT_COLOR,
            relief="flat"
        )
        reference_entry.insert(
            0,
            "1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5"
        )
        reference_entry.grid(row=1, column=0, padx=(0, 15), pady=8)

        tk.Label(
            controls,
            text="MIN FRAMES",
            bg=PANEL_BACKGROUND,
            fg=MUTED_TEXT_COLOR
        ).grid(row=0, column=1, sticky="w")

        min_entry = tk.Entry(
            controls,
            width=7,
            bg=CARD_BACKGROUND,
            fg=TEXT_COLOR,
            insertbackground=TEXT_COLOR,
            relief="flat"
        )
        min_entry.insert(0, "3")
        min_entry.grid(row=1, column=1, padx=8, pady=8)

        tk.Label(
            controls,
            text="MAX FRAMES",
            bg=PANEL_BACKGROUND,
            fg=MUTED_TEXT_COLOR
        ).grid(row=0, column=2, sticky="w")

        max_entry = tk.Entry(
            controls,
            width=7,
            bg=CARD_BACKGROUND,
            fg=TEXT_COLOR,
            insertbackground=TEXT_COLOR,
            relief="flat"
        )
        max_entry.insert(0, "7")
        max_entry.grid(row=1, column=2, padx=8, pady=8)

        result_area = tk.Frame(
            self.workspace,
            bg=PANEL_BACKGROUND,
            padx=16,
            pady=15
        )
        result_area.pack(fill="both", expand=True, pady=12)

        status_label = tk.Label(
            result_area,
            text="Configure the frame range and run the analysis.",
            bg=PANEL_BACKGROUND,
            fg=PRIMARY_COLOR,
            font=("Segoe UI", 11, "bold")
        )
        status_label.pack(anchor="w", pady=(0, 12))

        table = ttk.Treeview(
            result_area,
            columns=("Frames", "Page Faults"),
            show="headings",
            height=8
        )
        table.heading("Frames", text="Number of Frames")
        table.heading("Page Faults", text="FIFO Page Faults")
        table.column("Frames", width=180, anchor="center")
        table.column("Page Faults", width=180, anchor="center")
        table.pack(fill="x", pady=5)

        chart_frame = tk.Frame(
            result_area,
            bg=PANEL_BACKGROUND
        )
        chart_frame.pack(fill="both", expand=True, pady=10)

        def analyze():
            try:
                values = reference_entry.get().replace(",", " ").split()

                if not values:
                    raise ValueError("Enter a reference string.")

                try:
                    pages = [int(value) for value in values]
                except ValueError:
                    raise ValueError(
                        "Page references must be integers."
                    )

                if any(page < 0 for page in pages):
                    raise ValueError(
                        "Page references cannot be negative."
                    )

                minimum = int(min_entry.get())
                maximum = int(max_entry.get())

                simulator = BeladyAnomalySimulator(pages)
                result = simulator.analyze(minimum, maximum)

                table.delete(*table.get_children())

                for item in result["results"]:
                    table.insert(
                        "",
                        "end",
                        values=(
                            item["frames"],
                            item["page_faults"]
                        )
                    )

                if result["anomaly_detected"]:
                    status_label.configure(
                        text=(
                            "⚠ BELADY'S ANOMALY DETECTED — "
                            "Page faults increased when frames increased."
                        ),
                        fg=WARNING_COLOR
                    )
                else:
                    status_label.configure(
                        text=(
                            "NO BELADY'S ANOMALY DETECTED "
                            "IN THE SELECTED FRAME RANGE."
                        ),
                        fg=SUCCESS_COLOR
                    )

                for widget in chart_frame.winfo_children():
                    widget.destroy()

                figure = Figure(figsize=(7, 3), dpi=90)
                axis = figure.add_subplot(111)

                frame_values = [
                    item["frames"] for item in result["results"]
                ]
                fault_values = [
                    item["page_faults"] for item in result["results"]
                ]

                axis.plot(
                    frame_values,
                    fault_values,
                    marker="o",
                    linewidth=2
                )

                axis.set_title("FIFO Page Faults vs Memory Frames")
                axis.set_xlabel("Number of Frames")
                axis.set_ylabel("Page Faults")
                axis.set_xticks(frame_values)
                axis.grid(True, alpha=0.25)

                figure.patch.set_facecolor(PANEL_BACKGROUND)
                axis.set_facecolor(CARD_BACKGROUND)
                axis.tick_params(colors=TEXT_COLOR)
                axis.title.set_color(TEXT_COLOR)
                axis.xaxis.label.set_color(TEXT_COLOR)
                axis.yaxis.label.set_color(TEXT_COLOR)
                axis.spines["bottom"].set_color(MUTED_TEXT_COLOR)
                axis.spines["left"].set_color(MUTED_TEXT_COLOR)

                figure.subplots_adjust(left=0.22, right=0.97, bottom=0.22, top=0.88)

                canvas = FigureCanvasTkAgg(
                    figure,
                    master=chart_frame
                )
                canvas.draw()
                canvas.get_tk_widget().pack(fill="both", expand=True)

            except (ValueError, KeyError) as error:
                messagebox.showerror("Analysis Error", str(error))

        tk.Button(
            controls,
            text="ANALYZE BELADY'S ANOMALY",
            command=analyze,
            bg=SECONDARY_COLOR,
            fg="white",
            relief="flat",
            padx=15,
            pady=9,
            cursor="hand2"
        ).grid(row=1, column=3, padx=12)

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    root = tk.Tk()
    app = VirtualMemoryApp(root)
    app.run()
