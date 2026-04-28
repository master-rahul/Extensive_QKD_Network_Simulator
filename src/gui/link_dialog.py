import tkinter as tk
from tkinter import messagebox


class LinkDialog:
    def __init__(self, root, config, defaults, link_type, callback):
        self.root = root
        self.config = config
        self.defaults = defaults
        self.link_type = link_type
        self.callback = callback

        self.entries = {}

        self.win = tk.Toplevel(root)
        self.win.title(f"{link_type.capitalize()} Link Configuration")
        self.win.geometry("350x450")
        self.win.grab_set()

        self.build_form()

    # ================= BUILD FORM =================
    def build_form(self):
        tk.Label(
            self.win,
            text=f"{self.link_type.capitalize()} Link Parameters",
            font=("Arial", 12, "bold")
        ).pack(pady=10)

        # Merge configs
        merged_config = {}
        merged_config.update(self.config["common"])
        merged_config.update(self.config[self.link_type])

        merged_defaults = {}
        merged_defaults.update(self.defaults["common"])
        merged_defaults.update(self.defaults[self.link_type])

        # Create fields dynamically
        for key, meta in merged_config.items():
            tk.Label(self.win, text=meta["label"]).pack()

            entry = tk.Entry(self.win)
            entry.insert(0, str(merged_defaults.get(key, "")))
            entry.pack(pady=3)

            self.entries[key] = (entry, meta["type"])

        # Submit button
        tk.Button(
            self.win,
            text="Create Link",
            bg="#98db5e",
            font=("Arial", 11, "bold"),
            command=self.submit
        ).pack(pady=15)

    # ================= SUBMIT =================
    def submit(self):
        params = {"type": self.link_type}

        try:
            for key, (entry, dtype) in self.entries.items():
                value = entry.get()

                if dtype == "float":
                    params[key] = float(value)
                elif dtype == "int":
                    params[key] = int(value)
                else:
                    params[key] = value

        except ValueError:
            messagebox.showerror("Error", "Invalid input values")
            return

        self.callback(params)
        self.win.destroy()