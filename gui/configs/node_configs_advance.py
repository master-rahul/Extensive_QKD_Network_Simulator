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
                    "default": "BB84 with Decoy States",
                    "options": [
                        "BB84 with Decoy States",
                        "BB84 (Standard)",
                        "COW (Coherent One-Way)",
                        "DPS (Differential Phase Shift)",
                        "TF-QKD (Twin-Field)",
                        "MDI-QKD (Measurement Device Independent)",
                        "CV-QKD (Continuous Variable)"
                    ]
                },
                "source_type": {
                    "label": "Photon Source",
                    "default": "Weak Coherent Pulses (WCP)",
                    "options": [
                        "Weak Coherent Pulses (WCP)",
                        "Heralded Single Photon",
                        "Entangled Photon Pairs (SPDC)",
                        "Quantum Dot Single Photon"
                    ]
                },
                "wavelength": {
                    "label": "Quantum Wavelength",
                    "default": "1550.12 (C-band Ch.34)",
                    "unit": "nm",
                    "options": [
                        "1310 (O-band)",
                        "1550.12 (C-band Ch.34)",
                        "1550.92 (C-band Ch.38)",
                        "1547.72 (C-band Ch.44)"
                    ]
                },
                "pulse_rate": {
                    "label": "Pulse/Repetition Rate",
                    "default": "500",
                    "unit": "MHz",
                    "options": ["100", "500", "625", "1000", "2200"]
                },
                "mean_photon_number": {
                    "label": "Mean Photon Number (μ)",
                    "default": "0.8",
                    "unit": "photons/pulse",
                    "options": ["0.1", "0.5", "0.8", "1.0"]
                },
                "linewidth": {
                    "label": "Laser Linewidth",
                    "default": "100",
                    "unit": "kHz",
                    "options": ["10", "100", "1000"]
                },
                "extinction_ratio": {
                    "label": "Extinction Ratio",
                    "default": "25",
                    "unit": "dB",
                    "options": ["20", "25", "30"]
                }
            },
            "Receiver (Bob)": {
                "detector_type": {
                    "label": "Detector Type",
                    "default": "InGaAs/InP SPAD",
                    "options": [
                        "InGaAs/InP SPAD (Gated)",
                        "InGaAs/InP SPAD (Free-running)",
                        "SNSPD (Superconducting)",
                        "Transition Edge Sensor",
                        "Si SPAD (for O-band)"
                    ]
                },
                "detector_efficiency": {
                    "label": "Detector Efficiency (η)",
                    "default": "0.20",
                    "unit": "",
                    "options": ["0.10", "0.15", "0.20", "0.25", "0.80", "0.85", "0.93"]
                },
                "dark_count_rate": {
                    "label": "Dark Count Rate",
                    "default": "1e-6",
                    "unit": "per gate",
                    "options": ["1e-7", "5e-7", "1e-6", "5e-6", "1e-5"]
                },
                "dead_time": {
                    "label": "Detector Dead Time",
                    "default": "50",
                    "unit": "ns",
                    "options": ["10", "20", "50", "100"]
                },
                "qber_threshold": {
                    "label": "QBER Security Threshold",
                    "default": "0.11",
                    "unit": "",
                    "options": ["0.03", "0.05", "0.08", "0.11"]
                },
                "timing_jitter": {
                    "label": "Timing Jitter (FWHM)",
                    "default": "50",
                    "unit": "ps",
                    "options": ["20", "50", "100", "200"]
                }
            },
            "Transceiver": {
                "protocol": {
                    "label": "QKD Protocol",
                    "default": "BB84 with Decoy States",
                    "options": [
                        "BB84 with Decoy States",
                        "COW (Coherent One-Way)",
                        "DPS (Differential Phase Shift)",
                        "CV-QKD (Continuous Variable)"
                    ]
                },
                "source_type": {
                    "label": "Photon Source",
                    "default": "Weak Coherent Pulses (WCP)",
                    "options": [
                        "Weak Coherent Pulses (WCP)",
                        "Heralded Single Photon",
                        "Entangled Photon Pairs (SPDC)"
                    ]
                },
                "wavelength": {
                    "label": "Quantum Wavelength",
                    "default": "1550.12 (C-band Ch.34)",
                    "unit": "nm",
                    "options": ["1310 (O-band)", "1550.12 (C-band Ch.34)", "1550.92 (C-band Ch.38)"]
                },
                "pulse_rate": {
                    "label": "Pulse Rate",
                    "default": "500",
                    "unit": "MHz"
                },
                "detector_type": {
                    "label": "Detector Type",
                    "default": "InGaAs/InP SPAD (Gated)",
                    "options": ["InGaAs/InP SPAD (Gated)", "SNSPD"]
                },
                "detector_efficiency": {
                    "label": "Detector Efficiency (η)",
                    "default": "0.20",
                    "options": ["0.10", "0.15", "0.20", "0.25", "0.80", "0.85"]
                },
                "dark_count_rate": {
                    "label": "Dark Count Rate",
                    "default": "1e-6",
                    "unit": "per gate"
                },
                "qber_stability": {
                    "label": "QBER Stability",
                    "default": "±0.5%",
                    "unit": "",
                    "options": ["±0.2%", "±0.5%", "±1.0%"]
                }
            }
        }
    },
    
    "classical_node": {
        "label": "Classical Node",
        "color": "#2196F3",
        "parameters": {
            "transceiver_type": {
                "label": "Transceiver Type",
                "default": "CFP2-DCO",
                "options": ["SFP+", "CFP2-DCO", "CFP4", "QSFP28", "QSFP-DD"]
            },
            "bandwidth": {
                "label": "Line Rate",
                "default": "100",
                "unit": "Gbps",
                "options": ["10", "40", "100", "200", "400", "800"]
            },
            "modulation": {
                "label": "Modulation Format",
                "default": "DP-QPSK",
                "options": ["OOK", "DP-QPSK", "DP-16QAM", "DP-64QAM", "PCS-64QAM"]
            },
            "tx_power": {
                "label": "Tx Launch Power",
                "default": "0",
                "unit": "dBm",
                "options": ["-5", "-2", "0", "2", "5"]
            },
            "rx_sensitivity": {
                "label": "Rx Sensitivity (@BER=1e-3)",
                "default": "-20",
                "unit": "dBm",
                "options": ["-25", "-22", "-20", "-18", "-15"]
            },
            "osnr_tolerance": {
                "label": "Required OSNR",
                "default": "15",
                "unit": "dB",
                "options": ["12", "15", "18", "20"]
            },
            "wavelength": {
                "label": "ITU-T Channel",
                "default": "1550.12 (C-band Ch.34)",
                "unit": "nm",
                "options": ["1550.12 (C-band Ch.34)", "1550.92 (Ch.38)", "1547.72 (Ch.44)"]
            },
            "num_classical_channels": {
                "label": "Number of DWDM Channels",
                "default": "40",
                "unit": "",
                "options": ["1", "8", "16", "40", "80", "96"]
            },
            "fec_type": {
                "label": "FEC Type",
                "default": "SD-FEC (15%)",
                "options": ["HD-FEC (7%)", "SD-FEC (15%)", "SD-FEC (25%)", "oFEC"]
            }
        }
    },
    
    "classical_repeater": {
        "label": "Classical Repeater/Amplifier",
        "color": "#FF9800",
        "parameters": {
            "amplifier_type": {
                "label": "Amplifier Type",
                "default": "EDFA (C-band)",
                "options": ["EDFA (C-band)", "EDFA (L-band)", "SOA", "Raman (Distributed)", "Raman (Lumped)"]
            },
            "gain": {
                "label": "Amplifier Gain",
                "default": "20",
                "unit": "dB",
                "options": ["15", "20", "25", "30", "35"]
            },
            "noise_figure": {
                "label": "Noise Figure (NF)",
                "default": "4.5",
                "unit": "dB",
                "options": ["3.5", "4.0", "4.5", "5.0", "5.5", "6.0"]
            },
            "max_output_power": {
                "label": "Max Output Power",
                "default": "20",
                "unit": "dBm",
                "options": ["17", "20", "23", "26"]
            },
            "gain_flatness": {
                "label": "Gain Flatness",
                "default": "±1.0",
                "unit": "dB",
                "options": ["±0.5", "±1.0", "±1.5"]
            }
        }
    },
    
    "trusted_repeater_node": {
        "label": "Trusted QKD Repeater",
        "color": "#9C27B0",
        "parameters": {
            "protocol": {
                "label": "QKD Protocol Support",
                "default": "BB84 with Decoy States",
                "options": ["BB84 with Decoy States", "COW", "DPS"]
            },
            "detector_type": {
                "label": "Detector Type",
                "default": "InGaAs/InP SPAD",
                "options": ["InGaAs/InP SPAD", "SNSPD"]
            },
            "detector_efficiency": {
                "label": "Detector Efficiency",
                "default": "0.20",
                "options": ["0.15", "0.20", "0.25", "0.80", "0.85"]
            },
            "max_distance_per_hop": {
                "label": "Max Distance per Hop",
                "default": "70",
                "unit": "km",
                "options": ["50", "70", "100"]
            },
            "key_buffer_size": {
                "label": "Key Buffer Capacity",
                "default": "1000",
                "unit": "Mkeys",
                "options": ["500", "1000", "5000", "10000"]
            },
            "key_processing_latency": {
                "label": "Key Processing Latency",
                "default": "100",
                "unit": "μs",
                "options": ["50", "100", "200", "500"]
            }
        }
    },
    
    "hybrid_repeater": {
        "label": "Hybrid QKD-Classical Repeater",
        "color": "#E91E63",
        "parameters": {
            "classical_amplifier": {
                "label": "Classical Amplifier",
                "default": "EDFA (C-band)",
                "options": ["EDFA (C-band)", "SOA", "Raman"]
            },
            "amplifier_gain": {
                "label": "Classical Gain",
                "default": "20",
                "unit": "dB",
                "options": ["15", "20", "25"]
            },
            "qkd_protocol": {
                "label": "QKD Protocol",
                "default": "BB84 with Decoy States",
                "options": ["BB84 with Decoy States", "COW", "DPS"]
            },
            "quantum_bypass_loss": {
                "label": "Quantum Channel Bypass Loss",
                "default": "1.5",
                "unit": "dB",
                "options": ["0.5", "1.0", "1.5", "2.0"]
            },
            "num_classical_channels": {
                "label": "Number of Classical Channels",
                "default": "8",
                "options": ["1", "4", "8", "16", "32"]
            },
            "num_quantum_channels": {
                "label": "Number of Quantum Channels",
                "default": "1",
                "options": ["1", "2", "4"]
            },
            "classical_quantum_isolation": {
                "label": "C-Q Isolation",
                "default": "80",
                "unit": "dB",
                "options": ["70", "80", "90", "100"]
            }
        }
    }
}