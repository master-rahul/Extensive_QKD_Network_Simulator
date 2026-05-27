# Link type configurations
LINK_CONFIGS = {
    "classical_link": {
        "label": "Classical Link",
        "color": "#2196F3",
        "dash_pattern": (8, 2),
        "parameters": {
            "attenuation": {"label": "Attenuation (dB/km)", "default": "0.2", "unit": "dB/km"},
            "dispersion": {"label": "Dispersion (ps/nm/km)", "default": "17", "unit": "ps/nm/km"},
            "length": {"label": "Length (km)", "default": "10", "unit": "km"},
            "bandwidth": {"label": "Bandwidth (Gbps)", "default": "10", "unit": "Gbps"}
        }
    },
    "quantum_link": {
        "label": "Quantum Link",
        "color": "#F44336",
        "dash_pattern": (2, 4),
        "parameters": {
            "attenuation": {"label": "Attenuation (dB/km)", "default": "0.2", "unit": "dB/km"},
            "qber": {"label": "QBER", "default": "0.01", "unit": ""},
            "length": {"label": "Length (km)", "default": "10", "unit": "km"},
            "wavelength": {"label": "Wavelength (nm)", "default": "1550", "unit": "nm"},
            "photon_rate": {"label": "Photon Rate (MHz)", "default": "10", "unit": "MHz"}
        }
    },
    "hybrid_link": {
        "label": "Hybrid Link",
        "color": "#9C27B0",
        "dash_pattern": (12, 4, 2, 4),
        "parameters": {
            "attenuation": {"label": "Attenuation (dB/km)", "default": "0.2", "unit": "dB/km"},
            "length": {"label": "Length (km)", "default": "10", "unit": "km"},
            "channels": {"label": "Channels", "default": "4", "unit": ""},
            "classical_bandwidth": {"label": "Classical Bandwidth (Gbps)", "default": "10", "unit": "Gbps"},
            "quantum_wavelength": {"label": "Quantum Wavelength (nm)", "default": "1550", "unit": "nm"}
        }
    }
}