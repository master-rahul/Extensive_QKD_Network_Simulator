import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from configs import NODE_CONFIGS, LINK_CONFIGS

class PropertiesDialog:
    def __init__(self, app):
        self.app = app
    
    def show_node_properties(self, node_id):
        """Show properties dialog for a node"""
        node = self.app.get_node_by_id(node_id)
        if not node:
            return
        
        node_type = node["type"]
        config = NODE_CONFIGS.get(node_type)
        if not config:
            return
        
        dialog = tk.Toplevel(self.app.root)
        dialog.title(f"Properties - {config['label']}")
        dialog.geometry("400x550")
        dialog.resizable(False, False)
        dialog.transient(self.app.root)
        dialog.grab_set()
        
        # Create a canvas with scrollbar for the entire dialog
        canvas = tk.Canvas(dialog, highlightthickness=0)
        scrollbar = ttk.Scrollbar(dialog, orient=tk.VERTICAL, command=canvas.yview)
        
        # Main scrollable frame
        main_frame = tk.Frame(canvas, padx=10, pady=10)
        
        main_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=main_frame, anchor=tk.NW, width=380)
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind mouse wheel for scrolling
        def on_mousewheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        
        canvas.bind_all("<MouseWheel>", on_mousewheel)
        dialog.bind("<Destroy>", lambda e: canvas.unbind_all("<MouseWheel>"))
        
        # Content starts here
        tk.Label(main_frame, text="Node Information", font=("Arial", 12, "bold")).pack(anchor=tk.W, pady=(0, 10))
        
        info_frame = tk.LabelFrame(main_frame, text="General", font=("Arial", 10, "bold"))
        info_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(info_frame, text=f"ID: {node['id']}", font=("Arial", 10)).pack(anchor=tk.W, padx=5, pady=2)
        tk.Label(info_frame, text=f"Type: {config['label']}", font=("Arial", 10)).pack(anchor=tk.W, padx=5, pady=2)
        
        # Position
        pos_frame = tk.Frame(info_frame)
        pos_frame.pack(fill=tk.X, padx=5, pady=2)
        tk.Label(pos_frame, text="X:", font=("Arial", 10)).pack(side=tk.LEFT)
        x_var = tk.StringVar(value=str(int(node["x"])))
        tk.Entry(pos_frame, textvariable=x_var, width=8, font=("Arial", 10)).pack(side=tk.LEFT, padx=5)
        tk.Label(pos_frame, text="Y:", font=("Arial", 10)).pack(side=tk.LEFT, padx=(10, 0))
        y_var = tk.StringVar(value=str(int(node["y"])))
        tk.Entry(pos_frame, textvariable=y_var, width=8, font=("Arial", 10)).pack(side=tk.LEFT, padx=5)
        
        existing_props = node.get("properties", {})
        
        # Check if node has mode_parameters
        has_modes = "mode_parameters" in config
        
        if has_modes:
            # QKD Node with mode selection
            current_mode = existing_props.get("node_mode", config["parameters"]["node_mode"]["default"])
            
            mode_frame = tk.LabelFrame(main_frame, text="Node Mode", font=("Arial", 10, "bold"))
            mode_frame.pack(fill=tk.X, pady=5)
            
            mode_var = tk.StringVar(value=current_mode)
            mode_combo = ttk.Combobox(mode_frame, textvariable=mode_var, 
                                    values=config["parameters"]["node_mode"]["options"],
                                    font=("Arial", 10), state="readonly")
            mode_combo.pack(fill=tk.X, padx=5, pady=5)
            
            hw_frame = tk.LabelFrame(main_frame, text="Hardware Parameters", font=("Arial", 10, "bold"))
            hw_frame.pack(fill=tk.X, pady=5)
            
            params = {}
            param_widgets = []
            
            def update_parameters(selected_mode):
                for widget in param_widgets:
                    widget.destroy()
                param_widgets.clear()
                params.clear()
                
                mode_params = config.get("mode_parameters", {}).get(selected_mode, {})
                
                for key, param_config in mode_params.items():
                    default_value = existing_props.get(key, param_config.get("default", ""))
                    params[key] = tk.StringVar(value=default_value)
                    
                    row_frame = tk.Frame(hw_frame)
                    row_frame.pack(fill=tk.X, padx=5, pady=2)
                    param_widgets.append(row_frame)
                    
                    tk.Label(row_frame, text=param_config["label"] + ":", 
                            font=("Arial", 10), width=22, anchor=tk.W).pack(side=tk.LEFT)
                    
                    if "options" in param_config:
                        combo = ttk.Combobox(row_frame, textvariable=params[key], 
                                            values=param_config["options"],
                                            font=("Arial", 10), width=18, state="readonly")
                        combo.pack(side=tk.LEFT, padx=5)
                    else:
                        tk.Entry(row_frame, textvariable=params[key], 
                                width=15, font=("Arial", 10)).pack(side=tk.LEFT, padx=5)
                    
                    if param_config.get("unit"):
                        tk.Label(row_frame, text=param_config["unit"], 
                                font=("Arial", 10)).pack(side=tk.LEFT)
            
            update_parameters(current_mode)
            mode_combo.bind("<<ComboboxSelected>>", lambda e: update_parameters(mode_var.get()))
            
        else:
            # Regular nodes
            hw_frame = tk.LabelFrame(main_frame, text="Hardware Parameters", font=("Arial", 10, "bold"))
            hw_frame.pack(fill=tk.X, pady=5)
            
            params = {}
            mode_var = None
            
            for key, param_config in config.get("parameters", {}).items():
                default_value = existing_props.get(key, param_config.get("default", ""))
                params[key] = tk.StringVar(value=default_value)
                
                row_frame = tk.Frame(hw_frame)
                row_frame.pack(fill=tk.X, padx=5, pady=2)
                
                tk.Label(row_frame, text=param_config["label"] + ":", 
                        font=("Arial", 10), width=22, anchor=tk.W).pack(side=tk.LEFT)
                
                if "options" in param_config:
                    combo = ttk.Combobox(row_frame, textvariable=params[key], 
                                        values=param_config["options"],
                                        font=("Arial", 10), width=18, state="readonly")
                    combo.pack(side=tk.LEFT, padx=5)
                else:
                    tk.Entry(row_frame, textvariable=params[key], 
                            width=15, font=("Arial", 10)).pack(side=tk.LEFT, padx=5)
                
                if param_config.get("unit"):
                    tk.Label(row_frame, text=param_config["unit"], 
                            font=("Arial", 10)).pack(side=tk.LEFT)
        
        # Spacer
        spacer = tk.Frame(main_frame, height=10)
        spacer.pack(fill=tk.X)
        
        # Buttons at the bottom of scrollable content
        btn_frame = tk.Frame(main_frame, bg="#f0f0f0", padx=10, pady=10)
        btn_frame.pack(fill=tk.X)
        
        def save_properties():
            try:
                node["x"] = float(x_var.get())
                node["y"] = float(y_var.get())
            except ValueError:
                pass
            
            node["properties"] = {}
            if mode_var:
                node["properties"]["node_mode"] = mode_var.get()
            for key, var in params.items():
                node["properties"][key] = var.get()
            
            self.app.canvas_area.canvas.delete(node["id"])
            items = self.app.canvas_area.create_node(node["type"], node["color"], node["x"], node["y"], node["id"])
            node["items"] = items
            self.app.redraw_links_for_node(node["id"])
            
            self.app.logger.log_properties_updated(node["id"], node["type"])
            self.app.save_state()
            self.app.update_status(f"Updated properties for {node['id']}")
            dialog.destroy()
        
        cancel_btn = ttk.Button(btn_frame, text="Cancel", command=dialog.destroy)
        cancel_btn.pack(side=tk.RIGHT, padx=2)
        
        save_btn = ttk.Button(btn_frame, text="Save", command=save_properties)
        save_btn.pack(side=tk.RIGHT, padx=2)
    


    def show_link_properties(self, link_id):
        """Show properties dialog for a link"""
        link = None
        for l in self.app.links:
            if l["id"] == link_id:
                link = l
                break
        
        if not link:
            return
        
        link_type = link["type"]
        config = LINK_CONFIGS.get(link_type)
        if not config:
            return
        
        dialog = tk.Toplevel(self.app.root)
        dialog.title(f"Properties - {config['label']}")
        dialog.geometry("400x400")
        dialog.resizable(False, False)
        dialog.transient(self.app.root)
        dialog.grab_set()

         # Create a canvas with scrollbar for the entire dialog
        canvas = tk.Canvas(dialog, highlightthickness=0)
        scrollbar = ttk.Scrollbar(dialog, orient=tk.VERTICAL, command=canvas.yview)
        
        # Main scrollable frame
        main_frame = tk.Frame(canvas, padx=10, pady=10)
        
        main_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=main_frame, anchor=tk.NW, width=380)
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind mouse wheel for scrolling
        def on_mousewheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        
        canvas.bind_all("<MouseWheel>", on_mousewheel)
        dialog.bind("<Destroy>", lambda e: canvas.unbind_all("<MouseWheel>"))
        
        tk.Label(main_frame, text="Link Information", font=("Arial", 12, "bold")).pack(anchor=tk.W, pady=(0, 10))
        
        info_frame = tk.LabelFrame(main_frame, text="General", font=("Arial", 10, "bold"))
        info_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(info_frame, text=f"ID: {link['id']}", font=("Arial", 10)).pack(anchor=tk.W, padx=5, pady=2)
        tk.Label(info_frame, text=f"Type: {config['label']}", font=("Arial", 10)).pack(anchor=tk.W, padx=5, pady=2)
        tk.Label(info_frame, text=f"Source: {link['source']}", font=("Arial", 10)).pack(anchor=tk.W, padx=5, pady=2)
        tk.Label(info_frame, text=f"Target: {link['target']}", font=("Arial", 10)).pack(anchor=tk.W, padx=5, pady=2)
        
        hw_frame = tk.LabelFrame(main_frame, text="Hardware Parameters", font=("Arial", 10, "bold"))
        hw_frame.pack(fill=tk.X, pady=5)
        
        params = {}
        existing_props = link.get("properties", {})
        
        for key, param_config in config["parameters"].items():
            default_value = existing_props.get(key, param_config["default"])
            params[key] = tk.StringVar(value=default_value)
            self._add_param_row(
                hw_frame, 
                param_config["label"] + ":", 
                params[key], 
                param_config["unit"]
            )
        
        btn_frame = tk.Frame(main_frame)
        btn_frame.pack(fill=tk.X, pady=(10, 0))
        
        def save_properties():
            link["properties"] = {}
            for key, var in params.items():
                link["properties"][key] = var.get()
            
            self.app.save_state()
            self.app.update_status(f"Updated properties for {link['id']}")
            dialog.destroy()
        
        tk.Button(btn_frame, text="Save", command=save_properties, 
                bg="#4CAF50", font=("Arial", 10)).pack(side=tk.RIGHT, padx=2)
        tk.Button(btn_frame, text="Cancel", command=dialog.destroy, 
                bg="#f44336", font=("Arial", 10)).pack(side=tk.RIGHT, padx=2)
    
    def _add_param_row(self, parent, label, variable, unit, options=None):
        """Add a parameter row to properties dialog"""
        row = tk.Frame(parent)
        row.pack(fill=tk.X, padx=5, pady=2)
        
        tk.Label(row, text=label, font=("Arial", 10), width=22, anchor=tk.W).pack(side=tk.LEFT)
        
        if options:
            # Use dropdown for options
            combo = ttk.Combobox(row, textvariable=variable, values=options, 
                                font=("Arial", 10), width=18, state="readonly")
            combo.pack(side=tk.LEFT, padx=5)
        else:
            tk.Entry(row, textvariable=variable, width=15, font=("Arial", 10)).pack(side=tk.LEFT, padx=5)
        
        if unit:
            tk.Label(row, text=unit, font=("Arial", 10)).pack(side=tk.LEFT)