import tkinter as tk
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
        dialog.geometry("400x500")
        dialog.resizable(False, False)
        dialog.transient(self.app.root)
        dialog.grab_set()
        
        main_frame = tk.Frame(dialog, padx=10, pady=10)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Node info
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
        
        # Hardware parameters
        hw_frame = tk.LabelFrame(main_frame, text="Hardware Parameters", font=("Arial", 10, "bold"))
        hw_frame.pack(fill=tk.X, pady=5)
        
        params = {}
        existing_props = node.get("properties", {})
        
        for key, param_config in config["parameters"].items():
            default_value = existing_props.get(key, param_config["default"])
            params[key] = tk.StringVar(value=default_value)
            self._add_param_row(
                hw_frame, 
                param_config["label"] + ":", 
                params[key], 
                param_config["unit"]
            )
        
        # Buttons
        btn_frame = tk.Frame(main_frame)
        btn_frame.pack(fill=tk.X, pady=(10, 0))
        
        def save_properties():
            try:
                node["x"] = float(x_var.get())
                node["y"] = float(y_var.get())
            except ValueError:
                pass
            
            node["properties"] = {}
            for key, var in params.items():
                node["properties"][key] = var.get()
            
            self.app.canvas_area.canvas.delete(node["id"])
            items = self.app.canvas_area.create_node(node["type"], node["color"], node["x"], node["y"], node["id"])
            node["items"] = items
            self.app.redraw_links_for_node(node["id"])
            
            self.app.save_state()
            self.app.update_status(f"Updated properties for {node['id']}")
            dialog.destroy()
        
        tk.Button(btn_frame, text="Save", command=save_properties, 
                bg="#4CAF50", font=("Arial", 10)).pack(side=tk.RIGHT, padx=2)
        tk.Button(btn_frame, text="Cancel", command=dialog.destroy, 
                bg="#f44336", font=("Arial", 10)).pack(side=tk.RIGHT, padx=2)
    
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
        
        main_frame = tk.Frame(dialog, padx=10, pady=10)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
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
    
    def _add_param_row(self, parent, label, variable, unit):
        """Add a parameter row to properties dialog"""
        row = tk.Frame(parent)
        row.pack(fill=tk.X, padx=5, pady=2)
        
        tk.Label(row, text=label, font=("Arial", 10), width=22, anchor=tk.W).pack(side=tk.LEFT)
        tk.Entry(row, textvariable=variable, width=15, font=("Arial", 10)).pack(side=tk.LEFT, padx=5)
        if unit:
            tk.Label(row, text=unit, font=("Arial", 10)).pack(side=tk.LEFT)