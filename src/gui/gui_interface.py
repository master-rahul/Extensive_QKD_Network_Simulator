# /src/gui/test3.py
import math
import tkinter as tk
from tkinter import messagebox
from src.gui.link_dialog import LinkDialog
from src.gui.node_dialog import NodeDialog
from src.config.node_defaults import node_defaults
from src.config.node_configuration import node_param_config
from src.config.link_defaults import link_defaults
from src.config.link_configuration import link_param_config


class QKDGuiApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Optical QKD Network Topology GUI")
        self.mode = None
        self.selected_node = None
        self.hover_node = None
        self.drag_node = None
        self.node_counter = 0
        self.link_counter = 0
        self.is_locked = False
        self.nodes = []
        self.links = []

        # ========== Node Configuration ===========
        self.node_param_config = node_param_config
        self.node_radius = 40

        self.scale = 1.0
        self.min_scale = 0.4
        self.max_scale = 2.5

        # ==========  Colours ==========

        self.bg_menubar = "#3D3D3D"
        self.bg_button = "#98db5e"
        self.bg_button_hover = "#005a9e"
        self.fg_menubar_text = "#FFFFFF"
        self.fg_button_text = "#0A0101"
        self.menubar_font = ("Helvetica", 18, "bold")
        self.button_font = ("Arial", 14, "bold")
        self.bg_button_active = "#ffcc00" 

        # ========== Window Dimesions ==========

        width = int(root.winfo_screenwidth() * 0.8)
        height = int(root.winfo_screenheight() * 0.8)
        x = (root.winfo_screenwidth() - width) // 2
        y = (root.winfo_screenheight() - height) // 2
        print(f"Widow of dimension: {width}x{height} created with starting coordinates as ({x},{y})")
        root.geometry(f"{width}x{height}+{x}+{y}")
        root.minsize(int(width * 0.8), int(height * 0.8))

        # ========== Menu Bar =========
        self.menubar = tk.Frame(root, 
                                height=int(height * 0.05), 
                                bg=self.bg_menubar, 
                                padx=10, 
                                pady=5)
        self.menubar.pack(side='top', fill='x')
        
        self.menubar_title = tk.Label(self.menubar, 
                                      text="QKD Optical Network Topology MenuBar", 
                                      bg=self.bg_menubar, 
                                      fg=self.fg_menubar_text, 
                                      font=self.menubar_font)
        self.menubar_title.pack(side='left', padx=20)

        # ========== Menu Bar Buttons =========
        self.add_node_button = tk.Button(self.menubar, 
                                         text="Add Node", 
                                         command=self.set_add_node,
                                         #command=lambda: print("Button pressed"),
                                         bg=self.bg_button, 
                                         fg=self.fg_button_text, 
                                         activebackground=self.bg_button_hover,
                                         bd=2,
                                         padx=20,
                                         pady=5,                                        
                                         relief='solid', 
                                         font=self.button_font, 
                                         cursor='hand2')
        self.add_node_button.pack(side='left', pady=0)

        self.add_link_button = tk.Button(self.menubar,
                                         text="Add Link",
                                         command=self.set_add_link,
                                         bg=self.bg_button,
                                         fg=self.fg_button_text,
                                         activebackground=self.bg_button_hover,
                                         bd=2,
                                         padx=20,
                                         pady=5,
                                         relief='solid',
                                         font=self.button_font,
                                         cursor='hand2')
        self.add_link_button.pack(side='left', pady=0)

        # ===== Zoom Button Container (RIGHT SIDE) =====
        self.zoom_frame = tk.Frame(self.menubar, bg=self.bg_menubar)
        self.zoom_frame.pack(side="right", padx=10)

        # ===== Zoom In (TOP) =====
        self.zoom_in_btn = tk.Button(
            self.zoom_frame,
            text="Zoom +",
            command=lambda: self.zoom(
                1.1,
                self.canvas.winfo_width() // 2,
                self.canvas.winfo_height() // 2
            ),
            bg=self.bg_button,
            fg=self.fg_button_text,
            relief='solid',
            activebackground=self.bg_button_hover
        )
        self.zoom_in_btn.pack(side="top", pady=2)

        # ===== Zoom Out (BOTTOM) =====
        self.zoom_out_btn = tk.Button(
            self.zoom_frame,
            text="Zoom -",
            command=lambda: self.zoom(
                0.9,
                self.canvas.winfo_width() // 2,
                self.canvas.winfo_height() // 2
            ),
            bg=self.bg_button,
            fg=self.fg_button_text,
            relief='solid',
            activebackground=self.bg_button_hover
        )
        self.zoom_out_btn.pack(side="top", pady=2)

        # ========= Canvas Configuration =========
        # ===== Canvas Container =====
        canvas_container = tk.Frame(root)
        canvas_container.pack(fill="both", expand=True)

        # Grid layout (IMPORTANT)
        canvas_container.rowconfigure(0, weight=1)
        canvas_container.columnconfigure(0, weight=1)

        # Canvas
        self.canvas = tk.Canvas(
            canvas_container,
            bg="#595d76",
            highlightthickness=1
        )

        # Scrollbars
        self.v_scroll = tk.Scrollbar(canvas_container, orient="vertical", command=self.canvas.yview)
        self.h_scroll = tk.Scrollbar(canvas_container, orient="horizontal", command=self.canvas.xview)

        self.canvas.configure(
            yscrollcommand=self.v_scroll.set,
            xscrollcommand=self.h_scroll.set
        )

        # GRID (better than pack here)
        self.canvas.grid(row=0, column=0, sticky="nsew")
        self.v_scroll.grid(row=0, column=1, sticky="ns")
        self.h_scroll.grid(row=1, column=0, sticky="ew")

        # Initial large scroll region
        self.canvas.configure(scrollregion=(-2000, -2000, 2000, 2000))

        self.canvas.bind("<Button-1>", self.on_canvas_click)

        self.canvas.tag_bind("node", "<ButtonPress-1>", self.on_node_press)
        self.canvas.tag_bind("node", "<B1-Motion>", self.on_node_drag)
        self.canvas.tag_bind("node", "<ButtonRelease-1>", self.on_node_release)

        # Windows / Mac
        self.canvas.bind("<MouseWheel>", self.on_mouse_wheel)

        # Linux
        # self.canvas.bind("<Button-4>", self.on_mouse_wheel)  # scroll up
        # self.canvas.bind("<Button-5>", self.on_mouse_wheel)  # scroll down

        self.canvas.tag_lower("link")   # all links behind
        self.canvas.tag_raise("node")   # all nodes on top
        
        #self.canvas.bind("<Motion>", self.on_mouse_move)
       
    
    # ========= Button Functions ==========
    def set_add_node(self):
        self.mode = "add_node"
        self.root.config(cursor="cross")

        # Highlight button
        self.add_node_button.config(bg=self.bg_button_hover)

    def set_add_link(self):
        self.mode = "add_link"
        self.root.config(cursor="cross")

        self.add_link_button.config(bg=self.bg_button_hover)

    def button_hover(self):
        pass
    
    # ========== Forms for Parameters of Node, Links ======== 
    def open_node_dialog(self, x, y):
        def callback(name, node_type, params):
            if name == "Node":
                name = f"N{self.node_counter}"

            self.create_node_with_config(x, y, name, node_type, params)
        
        NodeDialog(self.root, 
                   node_param_config, 
                   node_defaults, 
                   callback)

    def open_link_dialog(self, n1, n2):
        t1 = n1["type"]
        t2 = n2["type"]

        if t1 == "quantum" and t2 == "quantum":
            link_type = "quantum"
        elif t1 == "classical" and t2 == "classical":
            link_type = "classical"
        else:
            link_type = "hybrid"

        def callback(params):
            self.create_link(n1, n2, params)
            self.links[-1]["params"] = params
            print("LINK PARAMS:", params)

        LinkDialog(
            self.root,
            link_param_config,
            link_defaults,
            link_type,
            callback
    )

    def reset_mode(self):
        self.mode = None
        self.selected_node = None
        self.hover_node = None
        self.root.config(cursor="")
        # Reset button color
        self.add_node_button.config(bg=self.bg_button)

    # ============== MOUSE SCROLL ==============
    def update_scroll_region(self):
        bbox = self.canvas.bbox("all")
        if bbox:
            x1, y1, x2, y2 = bbox
            margin = 1000
            self.canvas.configure(
                scrollregion=(x1 - margin, y1 - margin, x2 + margin, y2 + margin)
            )
    def on_mouse_wheel(self, event):
        if event.num == 4 or event.delta > 0:
            self.zoom(1.1, event.x, event.y)   # zoom in
        elif event.num == 5 or event.delta < 0:
            self.zoom(0.9, event.x, event.y)   # zoom out
    
    def zoom(self, factor, cx, cy):
        new_scale = self.scale * factor

        if new_scale < self.min_scale or new_scale > self.max_scale:
            return

        self.scale = new_scale

        # ✅ scale node positions
        for node in self.nodes:
            node["x"] = cx + (node["x"] - cx) * factor
            node["y"] = cy + (node["y"] - cy) * factor

        # ✅ scale node radius
        self.node_radius *= factor

        # ✅ update visuals
        for node in self.nodes:
            x, y = node["x"], node["y"]
            r = self.node_radius

            self.canvas.coords(
                node["id"],
                x - r, y - r,
                x + r, y + r
            )

            self.canvas.coords(node["text_id"], x, y)

        self.update_link_positions()
        self.update_scroll_region()

    # ========= Mouse Click Functions ==========

    def on_canvas_click(self, event):
        if self.is_locked:
            return

        if self.mode == "add_node":
            if self.selected_node:
                self.canvas.itemconfig(self.selected_node["id"], outline="black", width=2)
                self.selected_node = None
            self.open_node_dialog(event.x, event.y)
            self.reset_mode()

        elif self.mode == "add_link":
            node = self.get_node(event.x, event.y)
            if node is None:
                messagebox.showwarning("Link", "Select a nodes ")
                self.disselect_node()
                self.reset_mode()
                return
            
            if self.selected_node is None:
                self.selected_node = node
                self.canvas.itemconfig(node["id"], outline="red", width=5)
            else:
                if node == self.selected_node:
                    self.canvas.itemconfig(node["id"], outline="black", width=2)
                    self.disselect_node()
                    return
                
                if self.link_exists(self.selected_node, node):
                    messagebox.showwarning("Link", "Link already exits")
                    self.disselect_node()
                    return
                
                #self.create_link(self.selected_node, node)
                
                self.open_link_dialog(self.selected_node, node)
                self.disselect_node()
                
    # ========== Node Creation ===========
    def create_node_with_config(self, x, y, name, node_type, params):
        # ===== Overlap Check =====
        r = self.node_radius
        self.canvas.update_idletasks()
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        # --- Enforce border gap ---
        x = max(r, min(x, canvas_width - r))
        y = max(r, min(y, canvas_height - r))
        
        if self.is_overlapping_node(x, y):
            messagebox.showwarning("Overlap", "Nodes cannot overlap")
            self.root.bell() 
            print("Node overlap not allowed")
            return
        
        r = self.node_radius

        node_id = self.canvas.create_oval(
            x - r, y - r,
            x + r, y + r,
            fill="#3498db",
            outline="black",
            width=2,
            tags=("node",)
        )

        text_id = self.canvas.create_text(
            x, y,
            text=name,
            fill="white",
            font=("Helvetica", 12, "bold"),
            tags=("node", "label")
        )
       
        self.canvas.tag_raise("node")
        self.nodes.append({
            "id": node_id,
            "text_id": text_id,
            "x": x,
            "y": y,
            "name": name,
            "type": node_type,
            "params": params
        })
        self.node_counter += 1
        self.update_scroll_region()
        print(f"{name} ({node_type}) → {params}")
    
    # ===================== NODE MOVEMENT ====================
    def on_node_press(self, event):
        items = self.canvas.find_withtag("current")
        if not items:
            return

        item_id = items[0]

        for node in self.nodes:
            if item_id == node["id"] or item_id == node["text_id"]:
                self.drag_node = node

                # ✅ store offset between mouse and node center
                self.drag_offset_x = event.x - node["x"]
                self.drag_offset_y = event.y - node["y"]
                break
            
    def on_node_drag(self, event):
        if self.mode is not None:
            return

        if not self.drag_node:
            return

        r = self.node_radius

        self.canvas.update_idletasks()
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()

        # ✅ apply offset (this removes jump)
        x = event.x - self.drag_offset_x
        y = event.y - self.drag_offset_y

        # clamp inside canvas
        x = max(r, min(x, w - r))
        y = max(r, min(y, h - r))

        # update model
        self.drag_node["x"] = x
        self.drag_node["y"] = y

        # move visuals
        self.canvas.coords(
            self.drag_node["id"],
            x - r, y - r,
            x + r, y + r
        )

        self.canvas.coords(
            self.drag_node["text_id"],
            x, y
        )

        # update links
        self.update_link_positions()
        self.update_scroll_region()

    def on_node_release(self, event):
        self.drag_node = None
    
    def update_link_positions(self):
        for link in self.links:
            n1 = link["node1"]
            n2 = link["node2"]

            x1, y1 = n1["x"], n1["y"]
            x2, y2 = n2["x"], n2["y"]

            dx = x2 - x1
            dy = y2 - y1
            dist = math.hypot(dx, dy)
            if dist == 0:
                continue

            ux = dx / dist
            uy = dy / dist

            sx = x1 + ux * self.node_radius
            sy = y1 + uy * self.node_radius
            ex = x2 - ux * self.node_radius
            ey = y2 - uy * self.node_radius

            self.canvas.coords(link["id"], sx, sy, ex, ey)

            mid_x = (sx + ex) / 2
            mid_y = (sy + ey) / 2

            self.canvas.coords(link["text_id"], mid_x, mid_y)
    # ==================== LINK CREATION ======================

    def create_link(self, n1, n2, params=None):
        x1, y1 = n1["x"], n1["y"]
        x2, y2 = n2["x"], n2["y"]

        dx = x2 - x1
        dy = y2 - y1
        dist = math.hypot(dx, dy)
        if dist == 0:
            return

        ux = dx / dist
        uy = dy / dist

        start_x = x1 + ux * self.node_radius
        start_y = y1 + uy * self.node_radius
        end_x = x2 - ux * self.node_radius
        end_y = y2 - uy * self.node_radius

        # -------- Compute metrics (basic placeholders) --------
        params = params or {}
        length = params.get("length", dist / 100)  # approx scaling
        attenuation = params.get("attenuation", 0.2)

        loss = attenuation * length

        # Simple placeholder physics (replace later with real model)
        qber = params.get("noise", 0.01) + 0.001 * loss
        ber = qber / 2
        skr = max(0, (1 - 2*qber)) * 100  # dummy secure key rate

        data_rate = params.get("data_rate", None)

        # -------- Draw link --------
        line_id = self.canvas.create_line(
            start_x, start_y,
            end_x, end_y,
            width=4,
            fill="#C9E7FC",
            tags=("link",)
        )

        # -------- Label text --------
        label_lines = [
            f"L: {length:.1f} km",
            f"QBER: {qber:.4f}",
            f"SKR: {skr:.2f}"
        ]

        if data_rate:
            label_lines.append(f"DR: {data_rate} Gbps")

        label_text = "\n".join(label_lines)

        mid_x = (start_x + end_x) / 2
        mid_y = (start_y + end_y) / 2

        text_id = self.canvas.create_text(
            mid_x, mid_y,
            text=label_text,
            fill="white",
            font=("Arial", 9, "bold"),
            tags=("link_label",)
        )

        self.links.append({
            "id": line_id,
            "text_id": text_id,
            "node1": n1,
            "node2": n2,
            "params": params,
            "metrics": {
                "length": length,
                "loss": loss,
                "qber": qber,
                "ber": ber,
                "skr": skr,
                "data_rate": data_rate
            }
        })

        # -------- Layering --------
        self.canvas.tag_lower("link")
        self.canvas.tag_raise("link_label")
        self.canvas.tag_raise("node")
        self.canvas.tag_raise("label")
            
    # ================= CHECK NODE OVERLAP ====================
    def is_overlapping_node(self, x, y):
        for node in self.nodes:
            dx = x - node["x"]
            dy = y - node["y"]

            distance = (dx**2 + dy**2) ** 0.5

            # minimum allowed distance = 2 * radius
            if distance < (2 * self.node_radius + 10):  
                return True
        return False
    # ==================== CHECK EXISTING LINK ===============
    def link_exists(self, n1, n2):
        for link in self.links:
            if (link["node1"] == n1 and link["node2"] == n2) or \
               (link["node1"] == n2 and link["node2"] == n1):
                return True
        return False
    # ====================== GET NODE ====================
    def get_node(self, x, y):
        # scale-aware hit radius
        hit_radius = max(5, int(10 * self.scale))
        items = self.canvas.find_overlapping(
            x - hit_radius,
            y - hit_radius,
            x + hit_radius,
            y + hit_radius
        )
        for item in items:
            for node in self.nodes:
                if item == node["id"] or item == node["text_id"]:
                    return node
        return None
        
    # ============ Validate Input Entires ============
    def validate_float(self, value):
        if value == "":
            return True
        try:
            float(value)
            return True
        except ValueError:
            return False


    def validate_int(self, value):
        if value == "":
            return True
        return value.isdigit()
    # ======================== DISSELCT NODE =======================
    def disselect_node(self):
        if self.selected_node:
            self.canvas.itemconfig(self.selected_node["id"], outline="black", width=2)
            self.selected_node = None

if __name__ == "__main__":
    root = tk.Tk()
    app = QKDGuiApp(root)
    print(type(app))
    root.mainloop()
    print("NODES CONFIGURATION")
    print(app.nodes)
