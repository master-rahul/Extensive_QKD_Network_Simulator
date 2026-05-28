import tkinter as tk
from tkinter import ttk

class Toolbar:
    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        
        self.frame = tk.Frame(parent, bd=1, relief=tk.RAISED, bg="#e0e0e0")
        self.frame.pack(side=tk.TOP, fill=tk.X)
        
        self.setup()
    
    def setup(self):
        # Left section - Title (fixed width 200)
        left_section = tk.Frame(self.frame, bg="#e0e0e0", width=211)
        left_section.pack(side=tk.LEFT, fill=tk.Y)
        left_section.pack_propagate(False)
        
        tk.Label(left_section, text="QKD Topology",
                font=("Arial", 12, "bold"), bg="#e0e0e0").pack(expand=True)
        
        ttk.Separator(self.frame, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y)
        
        # Buttons section
        buttons_frame = tk.Frame(self.frame, bg="#e0e0e0")
        buttons_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Configure grid
        for i in range(6):
            buttons_frame.grid_columnconfigure(i, weight=1)
        
        # Buttons
        tk.Button(buttons_frame, text="New Topology", command=self.app.new_topology, 
                bg="#f0f0f0", font=("Arial", 11)).grid(row=0, column=0, padx=2, pady=2, sticky="ew")
        tk.Button(buttons_frame, text="Load Topology", command=self.app.load_topology, 
                bg="#f0f0f0", font=("Arial", 11)).grid(row=0, column=1, padx=2, pady=2, sticky="ew")
        tk.Button(buttons_frame, text="Save Topology", command=self.app.save_topology, 
                bg="#f0f0f0", font=("Arial", 11)).grid(row=0, column=2, padx=2, pady=2, sticky="ew")
        tk.Button(buttons_frame, text="Undo", command=self.app.undo, 
                bg="#f0f0f0", font=("Arial", 11)).grid(row=0, column=3, padx=2, pady=2, sticky="ew")
        tk.Button(buttons_frame, text="Redo", command=self.app.redo, 
                bg="#f0f0f0", font=("Arial", 11)).grid(row=0, column=4, padx=2, pady=2, sticky="ew")
        tk.Button(buttons_frame, text="Clear Topology", command=self.app.clear_canvas, 
                bg="#f0f0f0", font=("Arial", 11)).grid(row=0, column=5, padx=2, pady=2, sticky="ew")