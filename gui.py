import tkinter as tk
import json
from tkinter import ttk, messagebox, filedialog
from collections import deque

class QKDGuiApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Optical QKD Network GUI")
        self.mode = None
        self.selected_node = None
        self.hover_node = None
        self.drag_node = None
        self.node_counter = 0
        self.link_counter = 0
        self.is_locked = False
        
        # Stores the nodes and link present in canvas
        self.nodes = []
        self.links = []

        # Used to load canvas with toplogy from a file
        self.current_file = None

        # Undo/Redo Stacks
        self.undo_stack = deque(maxlen=50)
        self.redo_stack = deque(maxlen=50)

        # Window setup
        self.root.update_idletasks() # Forces tkinter to caluculate windows metrics
        width = int(root.winfo_screenwidth() * 0.95)
        height = int(root.winfo_screenheight() * 0.85)
        root.geometry(f"{width}x{height}")
        root.minsize(900, 600)
        
        # Setup UI
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the main UI Layout"""

        # Setup Toolbar
        self.setup_toolbar()

        # Main Container
        main_container = tk.Frame(self.root)
        main_container.pack(fill=tk.BOTH, expand=True)

        # Left Panel
        self.setup_left_panel(main_container)

        # Separator
        ttk.Separator(main_container, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=2)

        # Canvas (right side)
        self.setup_canvas(main_container)

        # Status bar
        self.status_bar = tk.Label(self.root, text="Ready", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    def setup_toolbar(self):
        """Create a toolbar at the top with buttons"""
        toolbar = tk.Frame(self.root, bd=1, relief=tk.RAISED, bg="#e0e0e0")
        toolbar.pack(side=tk.TOP, fill=tk.X)
        
        # Left section - Title (fixed width 200)
        left_section = tk.Frame(toolbar, bg="#e0e0e0", width=200)
        left_section.pack(side=tk.LEFT, fill=tk.Y)
        left_section.pack_propagate(False)
        
        tk.Label(left_section, text="QKD Topology",
                font=("Arial", 12, "bold"), bg="#e0e0e0").pack(expand=True)
        
        ttk.Separator(toolbar, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y)
        
        # Buttons section - fills remaining space
        buttons_frame = tk.Frame(toolbar, bg="#e0e0e0")
        buttons_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Configure grid to distribute space equally
        buttons_frame.grid_columnconfigure(0, weight=1)  # New
        buttons_frame.grid_columnconfigure(1, weight=1)  # Load
        buttons_frame.grid_columnconfigure(2, weight=1)  # Save
        buttons_frame.grid_columnconfigure(3, weight=1)  # Undo
        buttons_frame.grid_columnconfigure(4, weight=1)  # Redo
        buttons_frame.grid_columnconfigure(5, weight=1)  # Clear
        
        # File buttons
        tk.Button(buttons_frame, text="New Topology", command=self.new_topology, bg="#f0f0f0", 
                font=("Arial", 11)).grid(row=0, column=0, padx=2, pady=2, sticky="ew")
        tk.Button(buttons_frame, text="Load Topology", command=self.load_topology, bg="#f0f0f0", 
                font=("Arial", 11)).grid(row=0, column=1, padx=2, pady=2, sticky="ew")
        tk.Button(buttons_frame, text="Save Topology", command=self.save_topology, bg="#f0f0f0", 
                font=("Arial", 11)).grid(row=0, column=2, padx=2, pady=2, sticky="ew")
        
        # Edit buttons
        tk.Button(buttons_frame, text="Undo", command=self.undo, bg="#f0f0f0", 
                font=("Arial", 11)).grid(row=0, column=3, padx=2, pady=2, sticky="ew")
        tk.Button(buttons_frame, text="Redo", command=self.redo, bg="#f0f0f0", 
                font=("Arial", 11)).grid(row=0, column=4, padx=2, pady=2, sticky="ew")
        
        # Clear button
        tk.Button(buttons_frame, text="Clear Topology", command=self.clear_canvas, bg="#f0f0f0", 
                font=("Arial", 11)).grid(row=0, column=5, padx=2, pady=2, sticky="ew")
        
    def new_topology(self):
        """Start a new topology (clear + reset file)"""
        self.clear_canvas()
        self.current_file = None
        self.root.title("Optical QKD Network GUI")
        self.update_status("New topology created")

    def load_topology(self):
        """Load topology from file"""
        self.update_status("Load - to be implemented")

    def save_topology(self):
        """Save topology to file"""
        self.update_status("Save - to be implemented")

    def undo(self):
        """Undo last action"""
        self.update_status("Undo - to be implemented")

    def redo(self):
        """Redo last action"""
        self.update_status("Redo - to be implemented")
    
    def clear_canvas(self):
        """Clear the canvas"""
        if hasattr(self, 'canvas'):
            self.canvas.delete("all")
            self.nodes.clear()
            self.links.clear()
            self.node_counter = 0
            self.link_counter = 0
            self.update_status("Canvas cleared")

    def update_status(self, message):
        """Update status bar"""
        if hasattr(self, 'status_bar'):
            self.status_bar.config(text=message)
    
    def setup_left_panel(self, main_container):
        """Create the left side panel"""
        left_panel = tk.Frame(main_container, width=200, bg="#e0e0e0")
        left_panel.pack(side=tk.LEFT, fill=tk.Y)
        left_panel.pack_propagate(False)

        # Title
        tk.Label(left_panel, text="Component Palette",
                 font=("Arial", 12, "bold"), bg="#e0e0e0").pack(pady=10)

        # Nodes
        node_frame = tk.LabelFrame(left_panel, text="Nodes", bg="#f0f0f0",
                                   font=("Arial", 11, "bold"))
        node_frame.pack(fill=tk.X, padx=10, pady=5)
        nodes = [
            ("QKD Node", "#4CAF50"),
            ("Classical Node", "#2196F3"),
            ("Classical Repeater", "#FF9800"),
            ("Trusted  Repeater Node", "#9C27B0"),
            ("Hybrid Repeater", "#E91E63")
        ]

        for name, color in nodes:
            frame = tk.Frame(node_frame, bg="#f0f0f0")
            frame.pack(fill=tk.X, padx=5, pady=2)

            tk.Canvas(frame, width=16, height=16, bg=color,
                      highlightthickness=1).pack(side=tk.LEFT, padx=(5, 8))
            
            tk.Button(frame, text=name, bg="#E0E0E0",
                      font=("Arial", 10)).pack(fill=tk.X, expand=True)
            
        # Links
        ttk.Separator(left_panel, orient=tk.HORIZONTAL).pack(fill=tk.X, padx=10, pady=10)
        links_frame = tk.LabelFrame(left_panel, text="Links", bg="#F0F0F0",
                                    font=("Arial", 11, "bold"))
        links_frame.pack(fill=tk.X, padx=10, pady=5)

        links = [
            ("Classical Link", "#2196F3"),
            ("Quantum Link", "#F44336"),
            ("Hybrid Link", "#9C27B0")
        ]
        for name, color in links:
            frame = tk.Frame(links_frame, bg="#f0f0f0")
            frame.pack(fill=tk.X, padx=5, pady=2)
            
            line = tk.Canvas(frame, width=30, height=16, bg="#f0f0f0", highlightthickness=0)
            line.create_line(2, 8, 28, 8, fill=color, width=3)
            line.pack(side=tk.LEFT, padx=(5, 8))
            
            tk.Button(frame, text=name, bg="#E0E0E0", 
                     font=("Arial", 10)).pack(fill=tk.X, expand=True)
    
    def setup_canvas(self, parent):
        """Setup the main canvas"""
        self.canvas = tk.Canvas(parent, bg="white")
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Bind click event for adding nodes later
        self.canvas.bind("<Button-1>", self.on_canvas_click)

    # Click Handler 
    def on_canvas_click(self, event):
        """Handle canvas click"""
        print(f"Canvas clicked at: ({event.x}, {event.y})")

    

if __name__ == "__main__":
    root = tk.Tk()
    app = QKDGuiApp(root)
    root.mainloop()
