# Link type configurations based on real QKD network deployments

LINK_CONFIGS = {
    "classical_link": {
        "label": "Classical Fiber Link",
        "color": "#2196F3",
        "dash_pattern": (8, 2),
        "parameters": {
            "fiber_type": {
                "label": "Fiber Type (ITU-T)",
                "default": "G.652.D (Standard SMF)",
                "options": [
                    "G.652.D (Standard SMF)",
                    "G.654.E (Low-loss SMF)",
                    "G.655 (NZ-DSF)",
                    "G.657.A1 (Bend-insensitive)"
                ]
            },
            "length": {
                "label": "Link Length",
                "default": "80",
                "unit": "km",
                "options": ["10", "40", "80", "100", "120"]
            },
            "attenuation_coefficient": {
                "label": "Attenuation @1550nm",
                "default": "0.20",
                "unit": "dB/km",
                "options": ["0.18 (G.654.E)", "0.20 (G.652.D)", "0.22 (G.652)", "0.25"]
            },
            "total_loss": {
                "label": "Total Span Loss",
                "default": "16",
                "unit": "dB",
                "options": ["8", "12", "16", "20", "24"]
            },
            "chromatic_dispersion": {
                "label": "Dispersion @1550nm",
                "default": "17",
                "unit": "ps/nm/km",
                "options": ["17", "18", "20", "4.5 (NZ-DSF)"]
            },
            "pmd_coefficient": {
                "label": "PMD Coefficient",
                "default": "0.1",
                "unit": "ps/√km",
                "options": ["0.04", "0.1", "0.2", "0.5"]
            },
            "connector_loss": {
                "label": "Connector/Splice Loss",
                "default": "0.5",
                "unit": "dB",
                "options": ["0.2", "0.5", "1.0"]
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
                "default": "G.652.D (Standard SMF)",
                "options": [
                    "G.652.D (SMF)",
                    "G.654.E (Ultra-low loss)",
                    "DSF (Dispersion Shifted)"
                ]
            },
            "length": {
                "label": "Link Length",
                "default": "50",
                "unit": "km",
                "options": ["10", "30", "50", "70", "100", "120"]
            },
            "attenuation_coefficient": {
                "label": "Attenuation @1550nm",
                "default": "0.20",
                "unit": "dB/km",
                "options": ["0.16 (G.654.E)", "0.20 (G.652.D)", "0.22", "0.35 (1310nm)"]
            },
            "total_channel_loss": {
                "label": "Total Channel Loss",
                "default": "12",
                "unit": "dB",
                "options": ["6", "10", "12", "15", "18", "21"]
            },
            "qber_expected": {
                "label": "Expected QBER",
                "default": "0.02",
                "unit": "",
                "options": ["0.01", "0.02", "0.05", "0.08"]
            },
            "skr_estimate": {
                "label": "Estimated SKR",
                "default": "2",
                "unit": "kbps",
                "options": ["0.5", "1", "2", "10", "100"]
            },
            "stokes_parameter_drift": {
                "label": "Polarization Drift Rate",
                "default": "0.1",
                "unit": "rad/ms",
                "options": ["0.05", "0.1", "0.5", "1.0"]
            }
        }
    },
    
    "hybrid_link": {
        "label": "Co-propagating QKD-Classical Link",
        "color": "#9C27B0",
        "dash_pattern": (12, 4, 2, 4),
        "parameters": {
            "fiber_type": {
                "label": "Fiber Type",
                "default": "G.652.D (Standard SMF)",
                "options": ["G.652.D (SMF)", "G.654.E", "MCF (4-core)"]
            },
            "length": {
                "label": "Link Length",
                "default": "10",
                "unit": "km",
                "options": ["2", "5", "10", "25", "50"]
            },
            "multiplexing": {
                "label": "Multiplexing Scheme",
                "default": "DWDM (100 GHz grid)",
                "options": ["DWDM (100 GHz)", "DWDM (50 GHz)", "CWDM", "O-band/C-band separation"]
            },
            "quantum_wavelength": {
                "label": "Quantum Wavelength",
                "default": "1547.72 (C-band Ch.44)",
                "unit": "nm",
                "options": ["1310 (O-band)", "1547.72 (Ch.44)", "1550.12 (Ch.34)"]
            },
            "classical_power": {
                "label": "Classical Launch Power",
                "default": "-5",
                "unit": "dBm/ch",
                "options": ["-10", "-5", "0", "2"]
            },
            "spontaneous_raman_noise": {
                "label": "Spontaneous Raman Scattering",
                "default": "-45",
                "unit": "dBm (at QD)",
                "options": ["-50", "-45", "-40", "-35"]
            },
            "channel_spacing": {
                "label": "Classical-Quantum Spacing",
                "default": "200",
                "unit": "GHz",
                "options": ["100", "200", "400", "800"]
            },
            "num_classical_channels": {
                "label": "Number of Classical Channels",
                "default": "4",
                "options": ["1", "2", "4", "8"]
            }
        }
    }
}