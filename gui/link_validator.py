class LinkValidator:
    """Validates link creation between nodes based on QKD network rules"""
    
    def __init__(self, app):
        self.app = app
    
    def validate(self, source_id, target_id, link_type):
        """Validate if a link can be created between two nodes"""
        source_node = self.app.get_node_by_id(source_id)
        target_node = self.app.get_node_by_id(target_id)
        
        if not source_node or not target_node:
            return False, "Node not found"
        
        source_type = source_node["type"]
        target_type = target_node["type"]
        
        # Get QKD node modes if applicable
        source_mode = self._get_qkd_mode(source_node)
        target_mode = self._get_qkd_mode(target_node)
        
        # Check based on link type
        if link_type == "classical_link":
            return self._validate_classical_link(source_type, target_type, source_id, target_id)
        elif link_type == "quantum_link":
            return self._validate_quantum_link(source_type, target_type, source_mode, target_mode, source_id, target_id)
        elif link_type == "hybrid_link":
            return self._validate_hybrid_link(source_type, target_type, source_mode, target_mode, source_id, target_id)
        elif link_type == "multicore_quantum_link":
            return self._validate_multicore_link(source_type, target_type, source_id, target_id)
        elif link_type == "free_space_link":
            return self._validate_free_space_link(source_type, target_type, source_id, target_id)
        else:
            return False, f"Unknown link type: {link_type}"
    
    def _get_qkd_mode(self, node):
        """Get the mode of a QKD node"""
        if node["type"] == "qkd_node":
            return node.get("properties", {}).get("node_mode", "Transceiver")
        return None
    
    def _check_duplicate(self, source_id, target_id, link_type):
        """Check if a link of the same type already exists"""
        for link in self.app.links:
            if link["type"] == link_type:
                if (link["source"] == source_id and link["target"] == target_id) or \
                   (link["source"] == target_id and link["target"] == source_id):
                    return True
        return False
    
    def _validate_classical_link(self, source_type, target_type, source_id, target_id):
        """Validate classical link"""
        allowed_types = ["classical_node", "classical_repeater", "hybrid_repeater"]
        
        if source_type not in allowed_types:
            return False, f"Source must be a classical/hybrid node (got {source_type})"
        if target_type not in allowed_types:
            return False, f"Target must be a classical/hybrid node (got {target_type})"
        if self._check_duplicate(source_id, target_id, "classical_link"):
            return False, "A classical link already exists between these nodes"
        
        return True, "Valid classical link"
    
    def _validate_quantum_link(self, source_type, target_type, source_mode, target_mode, source_id, target_id):
        """Validate quantum link"""
        # Check node types support quantum
        quantum_capable = ["qkd_node", "trusted_repeater_node", "hybrid_repeater"]
        
        if source_type not in quantum_capable:
            return False, f"Source must support quantum communication (got {source_type})"
        if target_type not in quantum_capable:
            return False, f"Target must support quantum communication (got {target_type})"
        
        # Check QKD node modes
        if source_type == "qkd_node":
            if source_mode == "Receiver (Bob)":
                return False, "QKD Receiver cannot initiate quantum link (cannot send photons)"
        
        if target_type == "qkd_node":
            if target_mode == "Transmitter (Alice)":
                return False, "QKD Transmitter cannot receive quantum link (has no detector)"
        
        # Check QKD node compatibility
        if source_type == "qkd_node" and target_type == "qkd_node":
            if source_mode == "Transmitter (Alice)" and target_mode == "Transmitter (Alice)":
                return False, "Transmitter cannot connect to Transmitter (both send, none receive)"
            if source_mode == "Receiver (Bob)" and target_mode == "Receiver (Bob)":
                return False, "Receiver cannot connect to Receiver (both receive, none send)"
            if source_mode == "Receiver (Bob)" and target_mode == "Transceiver":
                return False, "Receiver cannot initiate link to Transceiver"
        
        if self._check_duplicate(source_id, target_id, "quantum_link"):
            return False, "A quantum link already exists between these nodes"
        
        return True, "Valid quantum link"
    
    def _validate_hybrid_link(self, source_type, target_type, source_mode, target_mode, source_id, target_id):
        """Validate hybrid (quantum + classical) link"""
        # Must involve at least one hybrid-capable node
        hybrid_capable = ["hybrid_repeater"]
        
        # QKD Transceiver can use hybrid
        if source_type == "qkd_node" and source_mode == "Transceiver":
            hybrid_capable.append("qkd_node")
        if target_type == "qkd_node" and target_mode == "Transceiver":
            hybrid_capable.append("qkd_node")
        
        # Classical nodes can use hybrid
        if source_type == "classical_node":
            hybrid_capable.append("classical_node")
        if target_type == "classical_node":
            hybrid_capable.append("classical_node")
        
        # Classical repeaters can use hybrid
        if source_type == "classical_repeater":
            hybrid_capable.append("classical_repeater")
        if target_type == "classical_repeater":
            hybrid_capable.append("classical_repeater")
        
        if source_type not in hybrid_capable and target_type not in hybrid_capable:
            return False, "At least one node must support hybrid links"
        
        if self._check_duplicate(source_id, target_id, "hybrid_link"):
            return False, "A hybrid link already exists between these nodes"
        
        return True, "Valid hybrid link"
    

    
