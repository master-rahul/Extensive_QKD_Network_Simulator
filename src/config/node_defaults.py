# /src/config/node_defaults.py
node_defaults = {

    # ================= CLASSICAL NODE =================
    "classical_node": {
        "cpu_processing_delay_ms": [0.1, 1, 5],
        "queue_size": [100, 1000, 10000],

        "bandwidth_Gbps": [1, 10, 100],
        "latency_ms": [0.5, 1, 5],
        "packet_loss_rate": [0.0, 1e-6, 1e-3],

        "supports_error_correction": [True, False],
        "supports_privacy_amplification": [True, False],

        "time_sync_accuracy_ns": [1, 10, 100],

        "routing_algorithm": ["static", "dynamic"],

        "auth_latency_ms": [0.1, 1, 5],
        "key_management_delay_ms": [1, 5, 10]
    },

    # ================= QKD NODE =================
    "qkd_node": {
        "protocol": ["BB84", "decoy_BB84"],

        "pulse_rate_Hz": [1e6, 1e7, 1e9],

        "mean_photon_number_mu": [0.1, 0.2, 0.5],
        "decoy_mu1": [0.05, 0.1],
        "decoy_mu2": [0.01, 0.02],

        "source_efficiency": [0.5, 0.7, 0.9],

        "encoding_type": ["polarization", "phase"],

        "basis_probability_Z": [0.5, 0.8, 0.9],
        "basis_probability_X": [0.5, 0.2, 0.1],

        "tx_wavelength_nm": [1310, 1550],
        "tx_loss_db": [1, 3, 5],

        "detector_type": ["APD", "SNSPD"],
        "detector_efficiency": [0.1, 0.3, 0.8],
        "dark_count_rate": [1e-6, 1e-5, 1e-4],

        "dead_time_ns": [10, 50, 100],
        "timing_jitter_ps": [50, 100, 500],

        "misalignment_error": [0.01, 0.02, 0.05],
        "interference_visibility": [0.9, 0.95, 0.99],

        "spectral_filter_bandwidth_nm": [0.1, 0.5, 1],
        "temporal_filter_window_ns": [0.5, 1, 5],

        "error_correction_efficiency": [1.1, 1.2, 1.5],
        "privacy_amplification_factor": [0.8, 0.9, 1.0],

        "clock_sync_error_ns": [0.1, 1, 5],

        "max_key_buffer": [1e6, 1e7, 1e8]
    },

    # ================= HYBRID NODE =================
    "hybrid_node": {
        "mean_photon_number_mu": [0.1, 0.2, 0.5],
        "detector_efficiency": [0.1, 0.3, 0.8],
        "dark_count_rate": [1e-6, 1e-5, 1e-4],
        "misalignment_error": [0.01, 0.02, 0.05],

        "num_classical_channels": [1, 10, 40],
        "classical_power_dBm": [-10, 0, 10],
        "channel_spacing_GHz": [50, 100],

        "raman_scattering_coeff": [1e-9, 1e-8, 1e-7],
        "four_wave_mixing_coeff": [1e-9, 1e-8],
        "crosstalk_noise": [1e-6, 1e-5, 1e-4],

        "quantum_wavelength_nm": [1310, 1550],
        "classical_wavelengths_nm": [
            "[1530,1550]", "[1550,1570]"
        ],

        "isolation_db": [30, 40, 50],
        "filter_bandwidth_nm": [0.1, 0.5, 1],

        "mux_loss_db": [1, 2, 3],
        "demux_loss_db": [1, 2, 3],

        "qber_threshold": [0.05, 0.08, 0.11],
        "skr_threshold": [1e3, 1e5, 1e6]
    },

    # ================= TRN NODE =================
    "trn_node": {
        "relay_mode": ["trusted", "semi_trusted"],

        "detector_efficiency": [0.1, 0.3, 0.8],
        "dark_count_rate": [1e-6, 1e-5, 1e-4],
        "misalignment_error": [0.01, 0.02, 0.05],

        "retransmission_loss_db": [1, 3, 5],
        "retransmission_mu": [0.1, 0.2, 0.5],

        "switching_time_ns": [10, 50, 100],
        "switching_loss_db": [1, 2, 3],

        "is_fully_trusted": [True, False],

        "key_storage_capacity": [1e6, 1e7, 1e8],
        "key_refresh_rate": [1e3, 1e5, 1e6],

        "processing_delay_ms": [1, 5, 10]
    }
}