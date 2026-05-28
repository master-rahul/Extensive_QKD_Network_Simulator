# Node type configurations based on real QKD hardware and ITU-T standards

NODE_CONFIGS = {
    "qkd_node": {
        "label": "QKD Node",
        "color": "#4CAF50",
        "parameters": {
            "node_mode": {
                "label": "Node Mode",
                "default": "Transceiver",
                "unit": "",
                "options": ["Transmitter (Alice)", "Receiver (Bob)", "Transceiver"],
                "affects_visibility": True
            }
        },
        "mode_parameters": {
            "Transmitter (Alice)": {
                "protocol": {
                    "label": "QKD Protocol",
                    "default": "BB84",
                    "options": ["BB84", "Decoy State BB84", "COW", "DPS", "TF-QKD"]
                },
                "source_type": {
                    "label": "Source Type",
                    "default": "Weak Coherent Pulses",
                    "options": ["Weak Coherent Pulses", "Single Photon", "Entangled Photons"]
                },
                "wavelength": {
                    "label": "Quantum λ",
                    "default": "1550",
                    "unit": "nm",
                    "options": ["1310", "1550"]
                },
                "num_quantum_channels": {
                    "label": "Number of Quantum Channels",
                    "default": "1",
                    "unit": "",
                    "options": ["1", "2", "4", "8"]
                },
                "pulse_rate": {
                    "label": "Pulse Rate",
                    "default": "500",
                    "unit": "MHz",
                    "options": ["100", "500", "1000", "2200"]
                },
                "mean_photon_number": {
                    "label": "Mean Photon Number",
                    "default": "0.8",
                    "unit": "photons/pulse",
                    "options": ["0.2", "0.5", "0.8"]
                }
            },
            "Receiver (Bob)": {
                "detector_type": {
                    "label": "Detector Type",
                    "default": "InGaAs SPAD",
                    "options": ["InGaAs SPAD", "SNSPD", "Superconducting"]
                },
                "detector_efficiency": {
                    "label": "Detector Efficiency",
                    "default": "0.20",
                    "options": ["0.10", "0.15", "0.20", "0.25", "0.85"]
                },
                "num_quantum_channels": {
                    "label": "Number of Quantum Detectors",
                    "default": "1",
                    "unit": "",
                    "options": ["1", "2", "4", "8"]
                },
                "dark_count_rate": {
                    "label": "Dark Count Rate",
                    "default": "1e-6",
                    "unit": "/pulse"
                },
                "dead_time": {
                    "label": "Dead Time",
                    "default": "50",
                    "unit": "ns"
                },
                "qber_threshold": {
                    "label": "QBER Threshold",
                    "default": "0.05",
                    "options": ["0.03", "0.05", "0.08", "0.11"]
                }
            },
            "Transceiver": {
                "protocol": {
                    "label": "QKD Protocol",
                    "default": "BB84",
                    "options": ["BB84", "Decoy State BB84", "COW", "DPS"]
                },
                "source_type": {
                    "label": "Source Type",
                    "default": "Weak Coherent Pulses",
                    "options": ["Weak Coherent Pulses", "Single Photon", "Entangled Photons"]
                },
                "wavelength": {
                    "label": "Quantum λ",
                    "default": "1550",
                    "unit": "nm",
                    "options": ["1310", "1550"]
                },
                "num_quantum_channels": {
                    "label": "Number of Quantum Channels",
                    "default": "1",
                    "unit": "",
                    "options": ["1", "2", "4", "8"]
                },
                "pulse_rate": {
                    "label": "Pulse Rate",
                    "default": "500",
                    "unit": "MHz"
                },
                "detector_type": {
                    "label": "Detector Type",
                    "default": "InGaAs SPAD",
                    "options": ["InGaAs SPAD", "SNSPD", "Superconducting"]
                },
                "detector_efficiency": {
                    "label": "Detector Efficiency",
                    "default": "0.20",
                    "options": ["0.10", "0.15", "0.20", "0.25", "0.85"]
                },
                "dark_count_rate": {
                    "label": "Dark Count Rate",
                    "default": "1e-6",
                    "unit": "/pulse"
                },
                "mean_photon_number": {
                    "label": "Mean Photon Number",
                    "default": "0.8",
                    "unit": "photons/pulse",
                    "options": ["0.2", "0.5", "0.8"]
                },
                "dead_time": {
                    "label": "Dead Time",
                    "default": "50",
                    "unit": "ns"
                },
                "secure_key_rate_target": {
                    "label": "Target SKR",
                    "default": "2",
                    "unit": "kbps"
                }
            }
        }
    },
    
    "classical_node": {
        "label": "Classical Node",
        "color": "#2196F3",
        "parameters": {
            "bandwidth": {
                "label": "Bandwidth",
                "default": "100",
                "unit": "Gbps",
                "options": ["10", "40", "100", "400"]
            },
            "tx_power": {
                "label": "Tx Power",
                "default": "0",
                "unit": "dBm",
                "options": ["-5", "0", "5", "10"]
            },
            "rx_sensitivity": {
                "label": "Rx Sensitivity",
                "default": "-20",
                "unit": "dBm",
                "options": ["-25", "-20", "-15"]
            },
            "modulation": {
                "label": "Modulation Format",
                "default": "QPSK",
                "unit": "",
                "options": ["OOK", "QPSK", "16-QAM", "64-QAM"]
            },
            "wavelength": {
                "label": "λ",
                "default": "1550",
                "unit": "nm",
                "options": ["1310", "1550"]
            },
            "num_classical_channels": {
                "label": "Number of λ",
                "default": "1",
                "unit": "",
                "options": ["1", "4", "8", "16", "32", "40", "80"]
            }
        }
    },
    
    "classical_repeater": {
        "label": "Classical Repeater",
        "color": "#FF9800",
        "parameters": {
            "amplifier_type": {
                "label": "Amplifier Type",
                "default": "EDFA",
                "unit": "",
                "options": ["EDFA", "SOA", "Raman"]
            },
            "gain": {
                "label": "Gain",
                "default": "20",
                "unit": "dB",
                "options": ["15", "20", "25", "30"]
            },
            "noise_figure": {
                "label": "Noise Figure",
                "default": "4",
                "unit": "dB",
                "options": ["3", "4", "5", "6"]
            },
            "num_classical_channels": {
                "label": "Number of λ",
                "default": "40",
                "unit": "",
                "options": ["1", "4", "8", "16", "32", "40", "80"]
            },
            "max_distance": {
                "label": "Max Span Distance",
                "default": "80",
                "unit": "km",
                "options": ["60", "80", "100", "120"]
            }
        }
    },
    
    "trusted_repeater_node": {
        "label": "Trusted Repeater Node",
        "color": "#9C27B0",
        "parameters": {
            "protocol": {
                "label": "QKD Protocol",
                "default": "BB84",
                "unit": "",
                "options": ["BB84", "Decoy State BB84", "COW"]
            },
            "detector_efficiency": {
                "label": "Detector Efficiency",
                "default": "0.20",
                "unit": "",
                "options": ["0.10", "0.15", "0.20", "0.25"]
            },
            "dark_count_rate": {
                "label": "Dark Count Rate",
                "default": "1e-6",
                "unit": "/pulse",
                "options": ["1e-7", "1e-6", "1e-5"]
            },
            "max_distance_per_hop": {
                "label": "Max Distance per Hop",
                "default": "70",
                "unit": "km",
                "options": ["50", "70", "100"]
            },
            "key_buffer_size": {
                "label": "Key Buffer Size",
                "default": "1000",
                "unit": "keys",
                "options": ["500", "1000", "5000"]
            }
        }
    },
    
    "hybrid_repeater": {
        "label": "Hybrid Repeater",
        "color": "#E91E63",
        "parameters": {
            "amplifier_type": {
                "label": "Classical Amplifier",
                "default": "EDFA",
                "unit": "",
                "options": ["EDFA", "SOA", "Raman"]
            },
            "gain": {
                "label": "Gain",
                "default": "20",
                "unit": "dB",
                "options": ["15", "20", "25"]
            },
            "num_classical_channels": {
                "label": "Number of Classical λ",
                "default": "8",
                "unit": "",
                "options": ["1", "4", "8", "16", "32"]
            },
            "num_quantum_channels": {
                "label": "Number of Quantum λ",
                "default": "1",
                "unit": "",
                "options": ["1", "2", "4"]
            },
            "qkd_protocol": {
                "label": "QKD Protocol",
                "default": "BB84",
                "unit": "",
                "options": ["BB84", "Decoy State BB84", "COW"]
            },
            "detector_efficiency": {
                "label": "Detector Efficiency",
                "default": "0.20",
                "unit": "",
                "options": ["0.10", "0.15", "0.20"]
            },
            "max_distance": {
                "label": "Max Distance",
                "default": "60",
                "unit": "km",
                "options": ["40", "60", "80"]
            }
        }
    }
}