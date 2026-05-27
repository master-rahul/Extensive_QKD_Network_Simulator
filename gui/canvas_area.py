import tkinter as tk
import math

class CanvasArea:
    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        
        self.canvas = tk.Canvas(parent, bg="white", cursor="")
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # State
        self.drag_data = {"x": 0, "y": 0, "node_id": None}
        self.hovered_node = None
        self.node_radius = 25

        self.zoom_level = 1.0
        self.setup()
    
    def setup(self):
        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        self.canvas.bind("<Motion>", self.on_motion)
        self.canvas.bind("<Button-2>", self.on_right_click)  # Add right-click

    def on_right_click(self, event):
        """Handle right-click for properties"""
        x, y = event.x, event.y
        
        node_id = self.find_node_at_position(x, y)
        if node_id:
            self.app.properties_dialog.show_node_properties(node_id)
            return
        
        link_id = self.find_link_at_position(x, y)
        if link_id:
            self.app.properties_dialog.show_link_properties(link_id)
            return
    
    def is_within_bounds(self, x, y):
        """Check if position is within canvas bounds with margin"""
        margin = self.node_radius + 5
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()
        
        if x < margin or x > width - margin or y < margin or y > height - margin:
            return False
        return True
    
    def find_node_at_position(self, x, y):
        """Find if a node exists at the given position using its radius"""
        for node in self.app.nodes:
            node_x = node["x"]
            node_y = node["y"]
            distance = ((x - node_x) ** 2 + (y - node_y) ** 2) ** 0.5
            if distance <= self.node_radius:
                return node["id"]
        return None
    
    def highlight_node_border(self, node_id, color):
        """Change the border color of a node"""
        for item in self.canvas.find_withtag(node_id):
            if self.canvas.type(item) == "oval":
                self.canvas.itemconfig(item, outline=color, width=3 if color in ["red", "#FF6600"] else 2)
    
    def get_link_dash_pattern(self, link_type):
        """Get dash pattern based on link type"""
        patterns = {
            "classical_link": (8, 2),     # Dashed
            "quantum_link": (2, 4),       # Dotted
            "hybrid_link": (12, 4, 2, 4)  # Dash-dot
        }
        return patterns.get(link_type, ())
    
    def create_link(self, x1, y1, x2, y2, link_type, color, offset_index, total_parallel, link_id):
        """Create a curved link between two nodes with offset for parallel links"""
        # Calculate direction vector
        dx = x2 - x1
        dy = y2 - y1
        length = math.sqrt(dx*dx + dy*dy)
        
        if length == 0:
            return []
        
        # Normalize direction
        dx_norm = dx / length
        dy_norm = dy / length
        
        # Perpendicular direction for offset
        perp_x = -dy_norm
        perp_y = dx_norm
        
        # Calculate the spread of multiple links across the node boundary
        spacing = 15
        offset = (offset_index - (total_parallel - 1) / 2) * spacing
        
        # Calculate start point on first node boundary with perpendicular offset
        start_x = x1 + dx_norm * self.node_radius + perp_x * offset * 0.5
        start_y = y1 + dy_norm * self.node_radius + perp_y * offset * 0.5
        
        # Calculate end point on second node boundary with perpendicular offset
        end_x = x2 - dx_norm * self.node_radius + perp_x * offset * 0.5
        end_y = y2 - dy_norm * self.node_radius + perp_y * offset * 0.5
        
        # Calculate midpoint with full curve offset
        mid_x = (start_x + end_x) / 2 + perp_x * offset
        mid_y = (start_y + end_y) / 2 + perp_y * offset
        
        # Draw curved line
        dash_pattern = self.get_link_dash_pattern(link_type)
        
        if dash_pattern:
            line = self.canvas.create_line(
                start_x, start_y, mid_x, mid_y, end_x, end_y,
                smooth=True, fill=color, width=2,
                dash=dash_pattern, tags=(link_id, "link")
            )
        else:
            line = self.canvas.create_line(
                start_x, start_y, mid_x, mid_y, end_x, end_y,
                smooth=True, fill=color, width=2,
                tags=(link_id, "link")
            )
        
        # Draw arrow at the end of link
        arrow = self.create_arrow(mid_x, mid_y, end_x, end_y, color, link_id)
        
        return [line] + arrow
    
    def create_arrow(self, x1, y1, x2, y2, color, link_id):
        """Create arrowhead at midpoint of link"""
        # Calculate angle
        angle = math.atan2(y2 - y1, x2 - x1)
        
        # Arrow size
        arrow_length = 10
        
        # Arrow points
        x3 = x2 - arrow_length * math.cos(angle - 0.4)
        y3 = y2 - arrow_length * math.sin(angle - 0.4)
        x4 = x2 - arrow_length * math.cos(angle + 0.4)
        y4 = y2 - arrow_length * math.sin(angle + 0.4)
        
        arrow = self.canvas.create_polygon(
            x2, y2, x3, y3, x4, y4,
            fill=color, tags=(link_id, "link")
        )
        
        return [arrow]
    
    def on_motion(self, event):
        """Handle mouse movement for hover effects"""
            # Show preview if in node placement mode
        if self.app.mode and self.app.mode.startswith("add_"):
            if self.app.is_overlapping(event.x, event.y):
                self.canvas.config(cursor="circle")  # or "X_cursor" for not allowed
            else:
                self.canvas.config(cursor="crosshair")
            return
        if self.app.mode == "select" and not self.drag_data["node_id"]:
            node_id = self.find_node_at_position(event.x, event.y)
            
            if node_id and self.hovered_node != node_id:
                if self.hovered_node:
                    self.highlight_node_border(self.hovered_node, "black")
                
                self.hovered_node = node_id
                self.highlight_node_border(node_id, "#0066CC")
                self.canvas.config(cursor="hand2")
                
            elif not node_id and self.hovered_node:
                self.highlight_node_border(self.hovered_node, "black")
                self.hovered_node = None
                self.canvas.config(cursor="")
    
    def on_click(self, event):
        # First check if clicking on a node
        node_id = self.find_node_at_position(event.x, event.y)
        
        # If in delete mode
        if self.app.mode == "delete":
            if node_id:
                self.app.delete_node(node_id)
            else:
                # Check if clicked on a link
                link_id = self.find_link_at_position(event.x, event.y)
                if link_id:
                    self.app.delete_link(link_id)
            return
        
        # If in link mode and clicked on a node
        if self.app.mode and self.app.mode.startswith("link_"):
            if node_id:
                if self.app.first_node is None:
                    # First node selected
                    self.app.first_node = node_id
                    self.highlight_node_border(node_id, "red")
                    self.app.update_status(f"First node selected. Click second node to create link.")
                elif node_id == self.app.first_node:
                    # Clicked same node - deselect
                    self.highlight_node_border(self.app.first_node, "black")
                    self.app.first_node = None
                    self.app.mode = None
                    self.app.left_panel.deselect_all()
                    self.app.update_status("Selection cancelled.")
                else:
                    # Second node clicked - create link
                    link_type = self.app.mode.replace("link_", "")
                    
                    # Reset first node highlight before creating link
                    self.highlight_node_border(self.app.first_node, "black")
                    
                    self.app.create_link(self.app.first_node, node_id, link_type, self.app.link_color)
                return
        
        # If in select mode and clicked on a node - start dragging
        if node_id and self.app.mode == "select":
            self.app.drag_start_x = event.x
            self.app.drag_start_y = event.y
            self.drag_data["node_id"] = node_id
            self.drag_data["x"] = event.x
            self.drag_data["y"] = event.y
            
            self.highlight_node_border(node_id, "red")
            self.canvas.config(cursor="fleur")
            return
        
        # Clicked on empty space
        if self.app.mode and self.app.mode.startswith("link_"):
            # Deselect first node if clicking empty space
            if self.app.first_node:
                self.highlight_node_border(self.app.first_node, "black")
                self.app.first_node = None
                self.app.mode = None
                self.app.left_panel.deselect_all()
                self.app.update_status("Selection cancelled.")
            return
        
        # Handle regular canvas click
        self.app.handle_canvas_click(event.x, event.y)
    
    def on_drag(self, event):
        if self.drag_data["node_id"]:
            dx = event.x - self.drag_data["x"]
            dy = event.y - self.drag_data["y"]
            
            node_id = self.drag_data["node_id"]
            self.canvas.move(node_id, dx, dy)
            
            self.drag_data["x"] = event.x
            self.drag_data["y"] = event.y
            
            self.app.update_node_position(node_id, dx, dy)
    
    def on_release(self, event):
        if self.drag_data["node_id"]:
            self.highlight_node_border(self.drag_data["node_id"], "black")
            node_id = self.drag_data["node_id"]
            self.app.log_node_final_position(node_id)
            
            # Save state after drag ends
            self.app.save_state()
            
            self.drag_data["node_id"] = None
            self.canvas.config(cursor="")
    
    def get_node_label(self, node_type):
        labels = {
            "qkd_node": "QKD",
            "classical_node": "CN",
            "classical_repeater": "CR",
            "trusted_repeater_node": "TRN",
            "hybrid_repeater": "HR",
            "trusted__repeater_node": "TRN"
        }
        return labels.get(node_type, node_type[:3].upper())
    
    def create_node(self, node_type, color, x, y, node_id):
        radius = self.node_radius
        oval = self.canvas.create_oval(
            x - radius, y - radius, x + radius, y + radius,
            fill=color, outline="black", width=2, tags=(node_id, "node")
        )
        
        label_text = self.get_node_label(node_type)
        
        text = self.canvas.create_text(
            x, y, text=label_text,
            font=("Arial", 12, "bold"), fill="white", tags=(node_id, "label")
        )
        
        return [oval, text]
    
    def find_link_at_position(self, x, y):
        """Find if a link exists at the given position"""
        # Check items near the click position
        items = self.canvas.find_overlapping(x-5, y-5, x+5, y+5)
        for item in items:
            tags = self.canvas.gettags(item)
            if "link" in tags:
                return tags[0]  # Return link_id (first tag)
        return None
 
    def get_real_coordinates(self, event_x, event_y):
        """Convert canvas coordinates to real coordinates accounting for zoom"""
        return (
            self.canvas.canvasx(event_x),
            self.canvas.canvasy(event_y)
        )

    def clear(self):
        self.canvas.delete("all")
