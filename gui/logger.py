import logging
import os
from datetime import datetime

class CanvasLogger:
    def __init__(self, log_dir="logs"):
        self.log_dir = log_dir
        
        # Create logs directory if it doesn't exist
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
        
        # Setup logger
        self.logger = logging.getLogger("QKD_Canvas")
        self.logger.setLevel(logging.DEBUG)
        
        # File handler - logs everything
        log_file = os.path.join(log_dir, f"qkd_canvas_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log")
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.DEBUG)
        
        # Console handler - logs only warnings and above
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.WARNING)
        
        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s | %(levelname)-8s | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        # Add handlers
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
        
        self.logger.info("="*60)
        self.logger.info("QKD Canvas Logger Started")
        self.logger.info("="*60)
    
    def log_node_added(self, node_id, node_type, x, y):
        """Log when a node is added"""
        self.logger.info(f"NODE_ADDED | ID: {node_id} | Type: {node_type} | Position: ({int(x)}, {int(y)})")
    
    def log_node_moved(self, node_id, new_x, new_y, dx="final", dy=0):
        """Log when a node is moved"""
        if dx == "final_position":
            self.logger.info(f"NODE_MOVED | ID: {node_id} | Final Position: ({int(new_x)}, {int(new_y)})")
        else:
            self.logger.debug(f"NODE_MOVED | ID: {node_id} | Position: ({int(new_x)}, {int(new_y)}) | Delta: ({int(dx)}, {int(dy)})")
    
    def log_node_deleted(self, node_id, node_type):
        """Log when a node is deleted"""
        self.logger.info(f"NODE_DELETED | ID: {node_id} | Type: {node_type}")
    
    def log_link_added(self, link_id, link_type, source_id, target_id):
        """Log when a link is added"""
        self.logger.info(f"LINK_ADDED | ID: {link_id} | Type: {link_type} | Source: {source_id} | Target: {target_id}")
    
    def log_link_deleted(self, link_id, link_type):
        """Log when a link is deleted"""
        self.logger.info(f"LINK_DELETED | ID: {link_id} | Type: {link_type}")
    
    def log_canvas_cleared(self):
        """Log when canvas is cleared"""
        self.logger.info(f"CANVAS_CLEARED | All nodes and links removed")
    
    def log_mode_changed(self, mode):
        """Log when mode changes"""
        self.logger.info(f"MODE_CHANGED | New Mode: {mode}")
    
    def log_topology_saved(self, filename):
        """Log when topology is saved"""
        node_count = len(self.app.nodes) if hasattr(self, 'app') else 0
        link_count = len(self.app.links) if hasattr(self, 'app') else 0
        self.logger.info(f"TOPOLOGY_SAVED | File: {filename} | Nodes: {node_count} | Links: {link_count}")

    def log_topology_loaded(self, filename):
        """Log when topology is loaded"""
        node_count = len(self.app.nodes) if hasattr(self, 'app') else 0
        link_count = len(self.app.links) if hasattr(self, 'app') else 0
        self.logger.info(f"TOPOLOGY_LOADED | File: {filename} | Nodes: {node_count} | Links: {link_count}")

    def log_properties_updated(self, item_id, item_type):
        """Log when properties are updated"""
        self.logger.info(f"PROPERTIES_UPDATED | ID: {item_id} | Type: {item_type}")

    def log_node_deleted(self, node_id, node_type):
        """Log when a node is deleted"""
        self.logger.info(f"NODE_DELETED | ID: {node_id} | Type: {node_type}")

    def log_link_deleted(self, link_id, link_type):
        """Log when a link is deleted"""
        self.logger.info(f"LINK_DELETED | ID: {link_id} | Type: {link_type}")
    
    def log_new_topology(self):
        """Log when new topology is created"""
        self.logger.info(f"NEW_TOPOLOGY | Fresh topology started")
    
    def log_error(self, error_message):
        """Log errors"""
        self.logger.error(f"ERROR | {error_message}")
    
    def log_warning(self, warning_message):
        """Log warnings"""
        self.logger.warning(f"WARNING | {warning_message}")
    
    def log_node_deleted(self, node_id, node_type):
        """Log when a node is deleted"""
        self.logger.info(f"NODE_DELETED | ID: {node_id} | Type: {node_type}")

    def log_link_deleted(self, link_id, link_type):
        """Log when a link is deleted"""
        self.logger.info(f"LINK_DELETED | ID: {link_id} | Type: {link_type}")