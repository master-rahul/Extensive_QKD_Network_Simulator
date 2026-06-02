import os
import tkinter as tk
import json
import copy
import math
from datetime import datetime
from tkinter import ttk, messagebox, filedialog
from collections import deque
from toolbar import Toolbar
from left_panel import LeftPanel
from canvas_area import CanvasArea
from logger import CanvasLogger
from properties_dialog import PropertiesDialog
from link_validator import LinkValidator

"""
Your Platform = Core Engine + Plugins

Plugins can be:
- Fiber models (standard SMF, MCF, FMF, hollow-core)
- QKD protocols (BB84, MDI-QKD, TF-QKD, CV-QKD)
- Repeater types (trusted, untrusted, entanglement-based)
- Failure models (fiber cut, amplifier, Byzantine)
- Protection strategies (1+1, restoration, key pooling)
- Traffic models (Poisson, self-similar, measured traces)
- Metrics collectors (availability, key starvation, cost)
"""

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
        self.current_color = None
        self.properties_dialog = PropertiesDialog(self)
        
        # For link creation
        self.first_node = None  # First selected node for link
        self.link_color = None

        # For link validation
        self.link_validator = LinkValidator(self)
        
        self.nodes = []
        self.links = []
        self.current_file = None
        self.undo_stack = deque(maxlen=50)
        self.redo_stack = deque(maxlen=50)

        # Track drag start position
        self.drag_start_x = None
        self.drag_start_y = None

        # Save initial state
        self.save_state()
        
        # Initialize logger
        self.logger = CanvasLogger()

        # Window setup
        self.root.update_idletasks()
        width = int(root.winfo_screenwidth() * 0.95)
        height = int(root.winfo_screenheight() * 0.85)
        root.geometry(f"{width}x{height}")
        root.minsize(900, 600)
        
        self.setup_ui()
        self.logger.logger.info("Application started successfully")
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def setup_ui(self):
        # Toolbar
        self.toolbar = Toolbar(self.root, self)
        
        # Main Container
        main_container = tk.Frame(self.root)
        main_container.pack(fill=tk.BOTH, expand=True)

        # Left Panel
        self.left_panel = LeftPanel(main_container, self)

        # Separator
        ttk.Separator(main_container, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=2)

        # Canvas
        self.canvas_area = CanvasArea(main_container, self)

        # Status bar
        self.status_bar = tk.Label(self.root, text="Ready", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def set_mode(self, mode):
        """Set interaction mode"""
        self.mode = mode
        self.first_node = None
        self.logger.log_mode_changed(mode)
        self.update_status(f"Mode: {mode}")
    
    def set_node_mode(self, name, color):
        """Set node placement mode"""
        node_type = name.lower().replace("  ", " ").replace(" ", "_")
        self.mode = f"add_{node_type}"
        self.current_color = color
        self.first_node = None
        self.logger.log_mode_changed(f"add_{node_type}")
        self.update_status(f"Click canvas to place {name}")
    
    def set_link_mode(self, name, color):
        """Set link creation mode"""
        link_type = name.lower().replace(" ", "_")
        self.mode = f"link_{link_type}"
        self.link_color = color
        self.first_node = None
        self.logger.log_mode_changed(f"link_{link_type}")
        self.update_status(f"Click first node to create {name}")
    
    def handle_canvas_click(self, x, y):
        """Handle canvas click based on current mode"""
        if self.mode and self.mode.startswith("add_"):
            # Node placement mode
            if not self.canvas_area.is_within_bounds(x, y):
                self.logger.log_warning(f"Node placement out of bounds at ({int(x)}, {int(y)})")
                messagebox.showwarning(
                    "Out of Bounds",
                    "Cannot place node too close to canvas border.\nPlease click further inside the canvas."
                )
                return
            
            # Check for overlap with existing nodes
            if self.is_overlapping(x, y):
                messagebox.showwarning(
                    "Overlap Detected",
                    "Cannot place node here. Too close to an existing node.\nMinimum distance is 50 pixels."
                )
                return
            
            node_type = self.mode.replace("add_", "")
            self.create_node(node_type, self.current_color, x, y)
            self.mode = None
            self.left_panel.deselect_all()
            
        elif self.mode and self.mode.startswith("link_"):
            # Link creation mode - handled by canvas click
            pass
        else:
            self.logger.logger.debug(f"Canvas clicked at ({int(x)}, {int(y)})")
            self.update_status(f"Canvas clicked at ({int(x)}, {int(y)})")
    
    def get_link_offset(self, source_id, target_id):
        """Get the offset index for parallel links between two nodes"""
        count = 0
        for link in self.links:
            if (link["source"] == source_id and link["target"] == target_id) or \
               (link["source"] == target_id and link["target"] == source_id):
                count += 1
        return count
    
    def create_link(self, source_id, target_id, link_type, color):
        """Create a link between two nodes"""
        # Validate link
        is_valid, message = self.link_validator.validate(source_id, target_id, link_type)
        if not is_valid:
            messagebox.showwarning("Invalid Link", message)
            self.logger.log_warning(f"Link validation failed: {message}")
            return

        self.link_counter += 1
        link_id = f"link_{self.link_counter}"
        
        # Get node positions
        source_node = self.get_node_by_id(source_id)
        target_node = self.get_node_by_id(target_id)
        
        if not source_node or not target_node:
            self.logger.log_warning(f"Failed to create link - node not found")
            return
        
        # Calculate offset for parallel links
        offset_index = self.get_link_offset(source_id, target_id)
        total_parallel = offset_index + 1
        
        # Draw the link
        line_items = self.canvas_area.create_link(
            source_node["x"], source_node["y"],
            target_node["x"], target_node["y"],
            link_type, color, offset_index, total_parallel, link_id
        )
        
        # Store link data
        link_data = {
            "id": link_id,
            "source": source_id,
            "target": target_id,
            "type": link_type,
            "color": color,
            "offset_index": offset_index,
            "items": line_items
        }
        
        self.links.append(link_data)
        self.logger.log_link_added(link_id, link_type, source_id, target_id)
        
        # Reset mode after creating link
        self.mode = None
        self.first_node = None
        self.left_panel.deselect_all()
        self.update_status(f"Created {link_type} link between nodes")
        self.save_state()
    
    def get_node_by_id(self, node_id):
        """Find a node by its ID"""
        for node in self.nodes:
            if node["id"] == node_id:
                return node
        return None
    
    def create_node(self, node_type, color, x, y):
        """Create a new node"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        items = self.canvas_area.create_node(node_type, color, x, y, node_id)
        
        node_data = {
            "id": node_id,
            "type": node_type,
            "color": color,
            "x": x,
            "y": y,
            "items": items
        }
        
        self.nodes.append(node_data)
        self.logger.log_node_added(node_id, node_type, x, y)
        self.update_status(f"Added {node_type} at ({int(x)}, {int(y)})")
        self.save_state()
    
    def delete_node(self, node_id):
        """Delete a node and its connected links"""
        # Delete connected links first
        links_to_delete = []
        for link in self.links:
            if link["source"] == node_id or link["target"] == node_id:
                links_to_delete.append(link["id"])
        
        for link_id in links_to_delete:
            self.delete_link(link_id, save_state=False)
        
        # Delete the node
        for item in self.canvas_area.canvas.find_withtag(node_id):
            self.canvas_area.canvas.delete(item)
        
        self.nodes = [node for node in self.nodes if node["id"] != node_id]
        self.logger.log_node_deleted(node_id, "node")
        self.save_state()
        self.update_status(f"Deleted node {node_id}")

    def delete_link(self, link_id, save_state=True):
        """Delete a link"""
        for link in self.links:
            if link["id"] == link_id:
                # Remove link items from canvas
                for item in link["items"]:
                    self.canvas_area.canvas.delete(item)
                self.links.remove(link)
                self.logger.log_link_deleted(link_id, link["type"])
                break
        
        if save_state:
            self.save_state()
        self.update_status(f"Deleted link")
    
    def update_node_position(self, node_id, dx, dy):
        """Update node position during drag (no logging)"""
        for node in self.nodes:
            if node["id"] == node_id:
                node["x"] += dx
                node["y"] += dy
                break
        
        # Redraw all links connected to this node
        self.redraw_links_for_node(node_id)

    def log_node_final_position(self, node_id):
        """Log the final position after dragging stops"""
        for node in self.nodes:
            if node["id"] == node_id:
                self.logger.log_node_moved(
                    node_id, 
                    node["x"], 
                    node["y"], 
                    "final_position"
                )
                break
    
    def redraw_links_for_node(self, node_id):
        """Redraw all links connected to a specific node"""
        for link in self.links:
            if link["source"] == node_id or link["target"] == node_id:
                # Delete old link items
                for item in link["items"]:
                    self.canvas_area.canvas.delete(item)
                
                # Get updated node positions
                source_node = self.get_node_by_id(link["source"])
                target_node = self.get_node_by_id(link["target"])
                
                if source_node and target_node:
                    # Redraw link
                    new_items = self.canvas_area.create_link(
                        source_node["x"], source_node["y"],
                        target_node["x"], target_node["y"],
                        link["type"], link["color"],
                        link["offset_index"],
                        self.get_link_offset(link["source"], link["target"]),
                        link["id"]
                    )
                    link["items"] = new_items
    
    def new_topology(self):
        """Start a new topology (clear + reset file)"""
        if self.nodes or self.links:
            response = messagebox.askyesnocancel(
                "New Topology",
                "Do you want to save the current topology before creating a new one?",
                detail="All unsaved changes will be lost."
            )
            if response is None:  # Cancel
                return
            elif response:  # Yes - save first
                self.save_topology()
        
                self.canvas_area.clear()

        self.canvas_area.clear()
        self.nodes.clear()
        self.links.clear()
        self.node_counter = 0
        self.link_counter = 0
        self.first_node = None
        self.logger.log_canvas_cleared()
        self.save_state()
        self.update_status("Canvas cleared")
        self.current_file = None
        self.root.title("Optical QKD Network GUI")
        self.logger.log_new_topology()
        self.update_status("New topology created")

    # def load_topology(self):
    #     filename = filedialog.askopenfilename(
    #         filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
    #     )
    #     if filename:
    #         try:
    #             with open(filename, 'r') as f:
    #                 data = json.load(f)
    #             self.current_file = filename
    #             self.clear_canvas()
    #             # Load nodes and links here (to be implemented)
    #             self.logger.log_topology_loaded(filename)
    #             self.update_status(f"Loaded from {filename}")
    #         except Exception as e:
    #             self.logger.log_error(f"Failed to load topology: {str(e)}")
    #             messagebox.showerror("Error", f"Failed to load file:\n{str(e)}")

    # def save_topology(self):
    #     if self.current_file:
    #         self._save_to_file(self.current_file)
    #     else:
    #         self.save_as_topology()

    # def save_as_topology(self):
    #     filename = filedialog.asksaveasfilename(
    #         defaultextension=".json",
    #         filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
    #     )
    #     if filename:
    #         self.current_file = filename
    #         self._save_to_file(filename)

    # def _save_to_file(self, filename):
    #     try:
    #         data = {
    #             "nodes": [{"id": n["id"], "type": n["type"], "x": n["x"], "y": n["y"]} 
    #                      for n in self.nodes],
    #             "links": [{"id": l["id"], "source": l["source"], "target": l["target"], 
    #                       "type": l["type"], "offset_index": l["offset_index"]} 
    #                      for l in self.links]
    #         }
    #         with open(filename, 'w') as f:
    #             json.dump(data, f, indent=2)
    #         self.logger.log_topology_saved(filename)
    #         self.update_status(f"Saved to {filename}")
    #     except Exception as e:
    #         self.logger.log_error(f"Failed to save topology: {str(e)}")
    #         messagebox.showerror("Error", f"Failed to save file:\n{str(e)}")

    def save_topology(self):
        """Save topology to file"""
        if self.current_file:
            self._save_to_file(self.current_file)
        else:
            self.save_as_topology()

    def save_as_topology(self):
        """Save topology to a new file"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[
                ("QKD Topology files", "*.qkd"),
                ("JSON files", "*.json"), 
                ("All files", "*.*")
            ]
        )
        if filename:
            self.current_file = filename
            self._save_to_file(filename)

    def _save_to_file(self, filename):
        """Internal method to save topology to file"""
        try:
            # Build topology data
            topology = {
                "version": "1.0",
                "metadata": {
                    "node_counter": self.node_counter,
                    "link_counter": self.link_counter,
                    "created_at": str(datetime.now())
                },
                "nodes": [],
                "links": []
            }
            
            # Save nodes with properties
            for node in self.nodes:
                node_data = {
                    "id": node["id"],
                    "type": node["type"],
                    "color": node["color"],
                    "x": node["x"],
                    "y": node["y"],
                    "properties": node.get("properties", {})
                }
                topology["nodes"].append(node_data)
            
            # Save links with properties
            for link in self.links:
                link_data = {
                    "id": link["id"],
                    "source": link["source"],
                    "target": link["target"],
                    "type": link["type"],
                    "color": link["color"],
                    "offset_index": link["offset_index"],
                    "properties": link.get("properties", {})
                }
                topology["links"].append(link_data)
            
            # Write to file
            with open(filename, 'w') as f:
                json.dump(topology, f, indent=2)
            
            self.logger.log_topology_saved(filename)
            self.update_status(f"Saved to {os.path.basename(filename)}")
            self.root.title(f"Optical QKD Network GUI - {os.path.basename(filename)}")
            
        except Exception as e:
            self.logger.log_error(f"Failed to save topology: {str(e)}")
            messagebox.showerror("Save Error", f"Failed to save file:\n{str(e)}")

    def load_topology(self):
        """Load topology from file"""
        if self.nodes or self.links:
            response = messagebox.askyesnocancel(
                "Load Topology",
                "Do you want to save the current topology before loading?",
                detail="All unsaved changes will be lost."
            )
            if response is None:
                return
            elif response:
                self.save_topology()
        
        filename = filedialog.askopenfilename(
            filetypes=[
                ("QKD Topology files", "*.qkd"),
                ("JSON files", "*.json"),
                ("All files", "*.*")
            ]
        )
        
        if filename:
            try:
                with open(filename, 'r') as f:
                    topology = json.load(f)
                
                # Clear current canvas
                self.clear_canvas()
                
                # Restore nodes with properties
                for node_data in topology["nodes"]:
                    self.node_counter = max(self.node_counter, int(node_data["id"].split("_")[1]))
                    self.create_node(
                        node_data["type"],
                        node_data["color"],
                        node_data["x"],
                        node_data["y"]
                    )
                    # Restore properties
                    node = self.nodes[-1]  # Last created node
                    if "properties" in node_data:
                        node["properties"] = node_data["properties"]
                
                # Restore links with properties
                for link_data in topology["links"]:
                    self.link_counter = max(self.link_counter, int(link_data["id"].split("_")[1]))
                    source_node = self.get_node_by_id(link_data["source"])
                    target_node = self.get_node_by_id(link_data["target"])
                    
                    if source_node and target_node:
                        offset_index = link_data.get("offset_index", 0)
                        total_parallel = self.get_link_offset(link_data["source"], link_data["target"])
                        
                        line_items = self.canvas_area.create_link(
                            source_node["x"], source_node["y"],
                            target_node["x"], target_node["y"],
                            link_data["type"], link_data["color"],
                            offset_index, total_parallel, link_data["id"]
                        )
                        
                        link_info = {
                            "id": link_data["id"],
                            "source": link_data["source"],
                            "target": link_data["target"],
                            "type": link_data["type"],
                            "color": link_data["color"],
                            "offset_index": offset_index,
                            "items": line_items,
                            "properties": link_data.get("properties", {})
                        }
                        self.links.append(link_info)
                
                self.current_file = filename
                self.root.title(f"Optical QKD Network GUI - {os.path.basename(filename)}")
                self.logger.log_topology_loaded(filename)
                self.save_state()
                self.update_status(f"Loaded from {os.path.basename(filename)}")
                
            except Exception as e:
                self.logger.log_error(f"Failed to load topology: {str(e)}")
                messagebox.showerror("Load Error", f"Failed to load file:\n{str(e)}")

    def undo(self):
        """Undo last action"""
        if len(self.undo_stack) > 1:
            current_state = self.undo_stack.pop()
            self.redo_stack.append(current_state)
            previous_state = self.undo_stack[-1]
            self.restore_state(previous_state)
            self.logger.logger.info("UNDO | Restored previous state")
            self.update_status("Undo successful")
        else:
            self.update_status("Nothing to undo")

    def redo(self):
        """Redo last undone action"""
        if self.redo_stack:
            state = self.redo_stack.pop()
            self.undo_stack.append(state)
            self.restore_state(state)
            self.logger.logger.info("REDO | Restored state")
            self.update_status("Redo successful")
        else:
            self.update_status("Nothing to redo")
    
    def clear_canvas(self):
        """Clear the canvas"""
        if self.nodes or self.links:
            if not messagebox.askyesno(
                "Clear Canvas",
                "Are you sure you want to clear the canvas?\nAll nodes and links will be deleted.",
                icon="warning"
            ):
                return
        
        self.canvas_area.clear()
        self.nodes.clear()
        self.links.clear()
        self.node_counter = 0
        self.link_counter = 0
        self.first_node = None
        self.logger.log_canvas_cleared()
        self.save_state()
        self.update_status("Canvas cleared")


    def save_state(self):
        """Save current state for undo"""
        state = {
            "nodes": copy.deepcopy(self.nodes),
            "links": copy.deepcopy(self.links),
            "node_counter": self.node_counter,
            "link_counter": self.link_counter
        }
        self.undo_stack.append(state)
        self.redo_stack.clear()

    def restore_state(self, state):
        """Restore canvas from saved state"""
        self.canvas_area.clear()
        self.nodes = copy.deepcopy(state["nodes"])
        self.links = copy.deepcopy(state["links"])
        self.node_counter = state["node_counter"]
        self.link_counter = state["link_counter"]
        
        # Redraw all nodes
        for node in self.nodes:
            items = self.canvas_area.create_node(
                node["type"], node["color"], node["x"], node["y"], node["id"]
            )
            node["items"] = items
        
        # Redraw all links
        for link in self.links:
            source_node = self.get_node_by_id(link["source"])
            target_node = self.get_node_by_id(link["target"])
            if source_node and target_node:
                total_parallel = self.get_link_offset(link["source"], link["target"])
                items = self.canvas_area.create_link(
                    source_node["x"], source_node["y"],
                    target_node["x"], target_node["y"],
                    link["type"], link["color"],
                    link["offset_index"], total_parallel, link["id"]
                )
                link["items"] = items
    def is_overlapping(self, x, y):
        """Check if new node position overlaps with existing nodes"""
        min_distance = 50  # Minimum distance between node centers
        
        for node in self.nodes:
            distance = math.sqrt((x - node["x"])**2 + (y - node["y"])**2)
            if distance < min_distance:
                return True
        return False

    def update_status(self, message):
        if hasattr(self, 'status_bar'):
            self.status_bar.config(text=message)
    
    def on_closing(self):
        """Handle window close event"""
        if self.nodes or self.links:
            response = messagebox.askyesnocancel(
                "Exit",
                "Do you want to save the topology before exiting?",
                detail="All unsaved changes will be lost."
            )
            if response is None:  # Cancel
                return
            elif response:  # Yes - save first
                self.save_topology()
        
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = QKDGuiApp(root)
    root.mainloop()