# /src/gui/node_dialog.
import tkinter as tk
from tkinter import ttk

class NodeDialog:
    def __init__(self, parent, node_param_config, node_defaults, callback):
        self.parent = parent
        self.node_param_config = node_param_config
        self.node_defaults = node_defaults
        self.callback = callback

        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Create Node")
        self.dialog.geometry("520x550")
        self.dialog.configure(bg="#1e1e1e")
        self.dialog.grab_set()

        self.build_ui()

    def build_ui(self):
        # ===== Container =====
        container = tk.Frame(self.dialog, bg="#1e1e1e")
        container.pack(fill="both", expand=True)

        canvas = tk.Canvas(container, bg="#1e1e1e", highlightthickness=0)
        scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview)

        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        canvas.configure(yscrollcommand=scrollbar.set)

        # ===== Scrollable Frame =====
        self.scrollable_frame = tk.Frame(canvas, bg="#1e1e1e")

        window_id = canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")

        # ===== Resize Fix =====
        def resize_frame(event):
            canvas.itemconfig(window_id, width=event.width)

        canvas.bind("<Configure>", resize_frame)

        # ===== Scroll region update =====
        def update_scrollregion(event=None):
            canvas.configure(scrollregion=canvas.bbox("all"))

        self.scrollable_frame.bind("<Configure>", update_scrollregion)

        # ===== Main Form Frame =====
        frame = tk.Frame(self.scrollable_frame, bg="#1e1e1e")
        frame.pack(padx=20, pady=20, anchor="n")

        # Grid alignment
        frame.grid_columnconfigure(0, weight=1)
        frame.grid_columnconfigure(1, weight=1)

        # ===== Node Type =====
        self.node_type_var = tk.StringVar(value="qkd_node")

        tk.Label(frame, text="Node Type", bg="#1e1e1e", fg="white")\
            .grid(row=0, column=0, sticky="w", padx=10, pady=5)

        option = tk.OptionMenu(frame, self.node_type_var, *self.node_param_config.keys())
        option.config(width=18)
        option.grid(row=0, column=1, padx=10, pady=5)

        # ===== Node Name =====
        tk.Label(frame, text="Node Name", bg="#1e1e1e", fg="white")\
            .grid(row=1, column=0, sticky="w", padx=10, pady=5)

        self.name_entry = tk.Entry(frame, width=20)
        self.name_entry.grid(row=1, column=1, padx=10, pady=5)

        # ===== Parameters =====
        self.param_frame = tk.Frame(frame, bg="#1e1e1e")
        self.param_frame.grid(row=2, column=0, columnspan=2, pady=10)

        self.param_vars = {}

        self.node_type_var.trace_add("write", self.update_fields)
        self.update_fields()

        # ===== Submit Button =====
        
        btn = ttk.Button(frame, text="Create Node", command=self.submit)
        btn.grid(row=3, column=0, columnspan=2, pady=15)

        # ===== Mouse scroll =====
        def _on_mousewheel(event):
            if not canvas.winfo_exists():
                return
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        canvas.bind("<Enter>", lambda e: canvas.bind("<MouseWheel>", _on_mousewheel))
        canvas.bind("<Leave>", lambda e: canvas.unbind("<MouseWheel>"))

        # Force scroll init
        canvas.update_idletasks()
        canvas.configure(scrollregion=canvas.bbox("all"))

    def update_fields(self, *args):
        for w in self.param_frame.winfo_children():
            w.destroy()

        self.param_vars.clear()

        node_type = self.node_type_var.get()
        params = self.node_param_config[node_type]

        for i, (param_name, _) in enumerate(params):

            # ===== Label (LEFT) =====
            tk.Label(
                self.param_frame,
                text=param_name,
                bg="#1e1e1e",
                fg="#cccccc",
                anchor="w",
                width=20
            ).grid(row=i, column=0, sticky="w", padx=10, pady=4)

            # ===== OptionMenu (RIGHT) =====
            values = self.node_defaults[node_type][param_name]
            var = tk.StringVar(value=str(values[0]))

            option = tk.OptionMenu(self.param_frame, var, *values)

            # ===== Style the main button =====
            option.config(
                width=18,
                bg="#2a2a2a",
                fg="#ffffff",
                activebackground="#444444",
                activeforeground="#ffffff",
                highlightthickness=0,
                bd=0,
                relief="flat"
            )

            # ===== Style the dropdown menu =====
            menu = option["menu"]
            menu.config(
                bg="#2a2a2a",
                fg="#ffffff",
                activebackground="#555555",
                activeforeground="#ffffff"
            )

            option.grid(row=i, column=1, sticky="w", padx=10, pady=4)

            self.param_vars[param_name] = var

    def submit(self):
        node_type = self.node_type_var.get()
        name = self.name_entry.get().strip()

        if not name:
            name = "Node"

        params = {k: v.get() for k, v in self.param_vars.items()}

        self.callback(name, node_type, params)

        self.dialog.destroy()