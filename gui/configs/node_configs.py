# Node type configurations
NODE_CONFIGS = {
    "qkd_node": {
        "label": "QKD Node",
        "color": "#4CAF50",
        "parameters": {
            "detector_efficiency": {"label": "Detector Efficiency", "default": "0.8", "unit": "0-1"},
            "dark_count_rate": {"label": "Dark Count Rate (/s)", "default": "1e-6", "unit": ""},
            "dead_time": {"label": "Dead Time (ns)", "default": "50", "unit": "ns"},
            "wavelength": {"label": "Wavelength (nm)", "default": "1550", "unit": "nm"},
            "pulse_rate": {"label": "Pulse Rate (MHz)", "default": "100", "unit": "MHz"},
            "qber_threshold": {"label": "QBER Threshold", "default": "0.11", "unit": ""}
        }
    },
    "classical_node": {
        "label": "Classical Node",
        "color": "#2196F3",
        "parameters": {
            "bandwidth": {"label": "Bandwidth (Gbps)", "default": "10", "unit": "Gbps"},
            "tx_power": {"label": "Tx Power (dBm)", "default": "0", "unit": "dBm"},
            "rx_sensitivity": {"label": "Rx Sensitivity (dBm)", "default": "-20", "unit": "dBm"},
            "modulation": {"label": "Modulation", "default": "OOK", "unit": ""},
            "wavelength": {"label": "Wavelength (nm)", "default": "1550", "unit": "nm"}
        }
    },
    "classical_repeater": {
        "label": "Classical Repeater",
        "color": "#FF9800",
        "parameters": {
            "gain": {"label": "Gain (dB)", "default": "20", "unit": "dB"},
            "noise_figure": {"label": "Noise Figure (dB)", "default": "4", "unit": "dB"},
            "max_distance": {"label": "Max Distance (km)", "default": "80", "unit": "km"},
            "amplifier_type": {"label": "Amplifier Type", "default": "EDFA", "unit": ""}
        }
    },
    "trusted_repeater_node": {
        "label": "Trusted Repeater Node",
        "color": "#9C27B0",
        "parameters": {
            "detector_efficiency": {"label": "Detector Efficiency", "default": "0.8", "unit": "0-1"},
            "dark_count_rate": {"label": "Dark Count Rate (/s)", "default": "1e-6", "unit": ""},
            "dead_time": {"label": "Dead Time (ns)", "default": "50", "unit": "ns"},
            "wavelength": {"label": "Wavelength (nm)", "default": "1550", "unit": "nm"},
            "max_distance": {"label": "Max Distance (km)", "default": "50", "unit": "km"},
            "memory_time": {"label": "Memory Time (μs)", "default": "100", "unit": "μs"}
        }
    },
    "hybrid_repeater": {
        "label": "Hybrid Repeater",
        "color": "#E91E63",
        "parameters": {
            "gain": {"label": "Gain (dB)", "default": "20", "unit": "dB"},
            "noise_figure": {"label": "Noise Figure (dB)", "default": "4", "unit": "dB"},
            "detector_efficiency": {"label": "Detector Efficiency", "default": "0.8", "unit": "0-1"},
            "dark_count_rate": {"label": "Dark Count Rate (/s)", "default": "1e-6", "unit": ""},
            "max_distance": {"label": "Max Distance (km)", "default": "60", "unit": "km"},
            "memory_time": {"label": "Memory Time (μs)", "default": "100", "unit": "μs"}
        }
    }
}