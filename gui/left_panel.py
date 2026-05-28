import tkinter as tk
from tkinter import ttk

class LeftPanel:
    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        
        self.frame = tk.Frame(parent, width=210, bg="#e0e0e0")
        self.frame.pack(side=tk.LEFT, fill=tk.Y)
        self.frame.pack_propagate(False)
        
        # Track all buttons and selected state
        self.node_buttons = {}
        self.link_buttons = {}
        self.tool_buttons = {}
        self.selected_button = None
        
        self.setup()
    
    def setup(self):
        # Title
        tk.Label(self.frame, text="Component Palette",
                 font=("Arial", 12, "bold"), bg="#e0e0e0").pack(pady=10)

        # Nodes
        node_frame = tk.LabelFrame(self.frame, text="Nodes", bg="#f0f0f0",
                                   font=("Arial", 15, "bold"))
        node_frame.pack(fill=tk.X, padx=10, pady=5)
        
        nodes = [
            ("QKD Node", "#4CAF50"),
            ("Classical Node", "#2196F3"),
            ("Classical Repeater", "#FF9800"),
            ("Trusted Repeater Node", "#9C27B0"),
            ("Hybrid Repeater", "#E91E63")
        ]

        for name, color in nodes:
            frame = tk.Frame(node_frame, bg="#f0f0f0")
            frame.pack(fill=tk.X, padx=5, pady=3)  # Increased from 2 to 3

            tk.Canvas(frame, width=16, height=16, bg=color,
                      highlightthickness=1).pack(side=tk.LEFT, padx=(5, 8))
            
            btn = tk.Button(frame, text=name, bg="#E0E0E0",
                          font=("Arial", 12),
                          height=1,  # Add height (in text lines)
                          command=lambda n=name, c=color: self.select_node_mode(n, c))
            btn.pack(fill=tk.X, expand=True, ipady=2)  # Add ipady for internal padding
            self.node_buttons[name] = btn
        
        # Links
        ttk.Separator(self.frame, orient=tk.HORIZONTAL).pack(fill=tk.X, padx=10, pady=10)
        
        links_frame = tk.LabelFrame(self.frame, text="Links", bg="#F0F0F0",
                                    font=("Arial", 15, "bold"))
        links_frame.pack(fill=tk.X, padx=10, pady=5)

        links = [
            ("Classical Link", "#2196F3"),
            ("Quantum Link", "#F44336"),
            ("Hybrid Link", "#9C27B0")
        ]
        
        for name, color in links:
            frame = tk.Frame(links_frame, bg="#f0f0f0")
            frame.pack(fill=tk.X, padx=5, pady=3)  # Increased from 2 to 3
            
            line = tk.Canvas(frame, width=30, height=16, bg="#f0f0f0", highlightthickness=0)
            line.create_line(2, 8, 28, 8, fill=color, width=3)
            line.pack(side=tk.LEFT, padx=(5, 8))
            
            btn = tk.Button(frame, text=name, bg="#E0E0E0", 
                          font=("Arial", 12),
                          height=1,  # Add height
                          command=lambda n=name, c=color: self.select_link_mode(n, c))
            btn.pack(fill=tk.X, expand=True, ipady=2)  # Add ipady
            self.link_buttons[name] = btn
        
        # Tools
        ttk.Separator(self.frame, orient=tk.HORIZONTAL).pack(fill=tk.X, padx=10, pady=10)
        
        tools_frame = tk.LabelFrame(self.frame, text="Tools", bg="#F0F0F0",
                                    font=("Arial", 15, "bold"))
        tools_frame.pack(fill=tk.X, padx=15, pady=5)
        
        select_btn = tk.Button(tools_frame, text="Select/Move", bg="#E0E0E0",
                              font=("Arial", 14),
                              height=2,  # Add height
                              command=self.select_mode)
        select_btn.pack(fill=tk.X, padx=5, pady=3, ipady=2)  # Increased padding
        self.tool_buttons["Select/Move"] = select_btn

        # Remove button
        delete_btn = tk.Button(tools_frame, text="Delete", bg="#E0E0E0",
                            font=("Arial", 14),
                            height=2,  # Add height
                            command=self.delete_mode)
        delete_btn.pack(fill=tk.X, padx=5, pady=3, ipady=2)  # Increased padding
        self.tool_buttons["Delete"] = delete_btn
            
    def deselect_all(self):
        """Deselect all buttons - restore default colors"""
        for btn in self.node_buttons.values():
            btn.config(relief=tk.RAISED, bg="#E0E0E0")
        for btn in self.link_buttons.values():
            btn.config(relief=tk.RAISED, bg="#E0E0E0")
        for btn in self.tool_buttons.values():
            btn.config(relief=tk.RAISED, bg="#E0E0E0")
        self.selected_button = None
    
    def select_button(self, button):
        """Highlight a button to show it's selected"""
        self.deselect_all()
        button.config(relief=tk.SUNKEN, bg="#A0D0FF")
        self.selected_button = button
    
    def select_node_mode(self, name, color):
        """Enter node placement mode"""
        if name in self.node_buttons:
            self.select_button(self.node_buttons[name])
            self.app.set_node_mode(name, color)
    
    def select_link_mode(self, name, color):
        """Enter link creation mode"""
        if name in self.link_buttons:
            self.select_button(self.link_buttons[name])
            self.app.set_link_mode(name, color)
    
    def select_mode(self):
        """Enter select/move mode"""
        self.select_button(self.tool_buttons["Select/Move"])
        self.app.set_mode("select")

    def delete_mode(self):
        """Enter delete mode"""
        self.select_button(self.tool_buttons["Delete"])
        self.app.set_mode("delete")