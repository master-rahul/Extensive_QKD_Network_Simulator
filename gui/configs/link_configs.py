# Link type configurations based on real QKD network deployments

LINK_CONFIGS = {
    "classical_link": {
        "label": "Classical Data Link",
        "color": "#2196F3",
        "dash_pattern": (8, 2),
        "parameters": {
            "fiber_type": {
                "label": "Fiber Type",
                "default": "G.652",
                "unit": "",
                "options": ["G.652", "G.655", "G.657"]
            },
            "length": {
                "label": "Length",
                "default": "80",
                "unit": "km",
                "options": ["10", "40", "80", "120"]
            },
            "attenuation": {
                "label": "Attenuation",
                "default": "0.2",
                "unit": "dB/km",
                "options": ["0.2", "0.25", "0.3"]
            },
            "dispersion": {
                "label": "Chromatic Dispersion",
                "default": "17",
                "unit": "ps/nm/km",
                "options": ["17", "18", "20"]
            },
            "bandwidth": {
                "label": "Bandwidth",
                "default": "100",
                "unit": "Gbps",
                "options": ["10", "40", "100"]
            }
        }
    },
    
    "quantum_link": {
        "label": "Quantum Channel (Dark Fiber)",
        "color": "#F44336",
        "dash_pattern": (2, 4),
        "parameters": {
            "fiber_type": {
                "label": "Fiber Type",
                "default": "G.652",
                "unit": "",
                "options": ["G.652", "G.652D", "SMF-28"]
            },
            "length": {
                "label": "Length",
                "default": "50",
                "unit": "km",
                "options": ["10", "30", "50", "70", "100"]
            },
            "attenuation": {
                "label": "Attenuation",
                "default": "0.2",
                "unit": "dB/km",
                "options": ["0.2 (C-band)", "0.3 (O-band)"]
            },
            "channel_loss": {
                "label": "Total Channel Loss",
                "default": "12",
                "unit": "dB",
                "options": ["6", "12", "18", "23"]
            },
            "qber": {
                "label": "Quantum BER",
                "default": "0.02",
                "unit": "",
                "options": ["0.01", "0.02", "0.05", "0.08"]
            },
            "secure_key_rate": {
                "label": "Secure Key Rate",
                "default": "2",
                "unit": "kbps",
                "options": ["1 (DPS)", "2 (COW)", "10 (BB84)", "100 (High-speed)"]
            }
        }
    },
    
    "hybrid_link": {
        "label": "Hybrid Quantum-Classical Link",
        "color": "#9C27B0",
        "dash_pattern": (12, 4, 2, 4),
        "parameters": {
            "fiber_type": {
                "label": "Fiber Type",
                "default": "Multicore G.652",
                "unit": "",
                "options": ["G.652", "Multicore Fiber (MCF)", "Few-Mode Fiber"]
            },
            "length": {
                "label": "Length",
                "default": "10",
                "unit": "km",
                "options": ["1", "2", "10", "25"]
            },
            "multiplexing": {
                "label": "Multiplexing Type",
                "default": "DWDM",
                "unit": "",
                "options": ["DWDM", "CWDM", "SDM (MCF)"]
            },
            "quantum_wavelength": {
                "label": "Quantum Wavelength",
                "default": "1550",
                "unit": "nm",
                "options": ["1310 (O-band)", "1550 (C-band)"]
            },
            "classical_power": {
                "label": "Classical Channel Power",
                "default": "0",
                "unit": "dBm",
                "options": ["-10", "0", "5"]
            },
            "channels": {
                "label": "Number of Classical Channels",
                "default": "4",
                "unit": "",
                "options": ["1", "4", "8", "16"]
            }
        }
    },
    
    "multicore_quantum_link": {
        "label": "Multicore Fiber Quantum Link",
        "color": "#FF5722",
        "dash_pattern": (6, 3, 2, 3),
        "parameters": {
            "fiber_type": {
                "label": "Fiber Type",
                "default": "4-core MCF",
                "unit": "",
                "options": ["4-core MCF", "7-core MCF", "19-core MCF"]
            },
            "length": {
                "label": "Length",
                "default": "4",
                "unit": "km",
                "options": ["1", "2", "4", "10"]
            },
            "core_assignment": {
                "label": "Core Assignment",
                "default": "Dedicated Quantum Core",
                "unit": "",
                "options": ["Dedicated Quantum Core", "Shared Core (DWDM)"]
            },
            "icxt": {
                "label": "Inter-Core Crosstalk",
                "default": "-30",
                "unit": "dB",
                "options": ["-40", "-30", "-20"]
            }
        }
    }
}