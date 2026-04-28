# /src/config/node_configuration.py
node_param_config = {
    "classical_node": [
        # --- Processing ---
        ("cpu_processing_delay_ms", "float"),
        ("queue_size", "int"),
        # --- Communication ---
        ("bandwidth_Gbps", "float"),
        ("latency_ms", "float"),
        ("packet_loss_rate", "float"),
        # --- Protocol handling ---
        ("supports_error_correction", "bool"),
        ("supports_privacy_amplification", "bool"),
        # --- Synchronization ---
        ("time_sync_accuracy_ns", "float"),
        # --- Routing ---
        ("routing_algorithm", "str"),        # static / dynamic
        # --- Security overhead ---
        ("auth_latency_ms", "float"),
        ("key_management_delay_ms", "float")
    ],
    "qkd_node": [
        # --- Source (Tx) ---
        ("protocol", "str"),                 # BB84, decoy_BB84, etc.
        ("pulse_rate_Hz", "float"),          # clock rate
        ("mean_photon_number_mu", "float"),  # signal intensity
        ("decoy_mu1", "float"),              # decoy intensity 1
        ("decoy_mu2", "float"),              # decoy intensity 2
        ("source_efficiency", "float"),      # coupling + internal loss
        # --- Encoding ---
        ("encoding_type", "str"),            # polarization / phase
        ("basis_probability_Z", "float"),    # e.g. 0.5
        ("basis_probability_X", "float"),
        # --- Channel interface ---
        ("tx_wavelength_nm", "float"),       # typically 1310 or 1550
        ("tx_loss_db", "float"),             # connector + modulator loss
        # --- Receiver (Rx) ---
        ("detector_type", "str"),            # APD / SNSPD
        ("detector_efficiency", "float"),    # η
        ("dark_count_rate", "float"),        # counts/sec
        ("dead_time_ns", "float"),
        ("timing_jitter_ps", "float"),
        # --- Optical imperfections ---
        ("misalignment_error", "float"),     # polarization/phase error
        ("interference_visibility", "float"),
        # --- Filtering ---
        ("spectral_filter_bandwidth_nm", "float"),
        ("temporal_filter_window_ns", "float"),
        # --- Post-processing ---
        ("error_correction_efficiency", "float"),  # f_ec
        ("privacy_amplification_factor", "float"),
        # --- Synchronization ---
        ("clock_sync_error_ns", "float"),
        # --- Hardware constraints ---
        ("max_key_buffer", "int")
    ],
    "hybrid_node": [
        # --- QKD (same as QKD node core) ---
        ("mean_photon_number_mu", "float"),
        ("detector_efficiency", "float"),
        ("dark_count_rate", "float"),
        ("misalignment_error", "float"),
        # --- Classical coexistence ---
        ("num_classical_channels", "int"),
        ("classical_power_dBm", "float"),
        ("channel_spacing_GHz", "float"),
        # --- Crosstalk ---
        ("raman_scattering_coeff", "float"),
        ("four_wave_mixing_coeff", "float"),
        ("crosstalk_noise", "float"),
        # --- WDM ---
        ("quantum_wavelength_nm", "float"),
        ("classical_wavelengths_nm", "list"),
        # --- Filtering ---
        ("isolation_db", "float"),
        ("filter_bandwidth_nm", "float"),
        # --- Hardware ---
        ("mux_loss_db", "float"),
        ("demux_loss_db", "float"),
        # --- Performance ---
        ("qber_threshold", "float"),
        ("skr_threshold", "float")
    ],
    "trn_node": [
        # --- Relay behavior ---
        ("relay_mode", "str"),               # trusted / semi-trusted
        # --- Detection (incoming QKD) ---
        ("detector_efficiency", "float"),
        ("dark_count_rate", "float"),
        ("misalignment_error", "float"),
        # --- Regeneration ---
        ("retransmission_loss_db", "float"),
        ("retransmission_mu", "float"),
        # --- Switching ---
        ("switching_time_ns", "float"),
        ("switching_loss_db", "float"),
        # --- Trust model ---
        ("is_fully_trusted", "bool"),
        # --- Key handling ---
        ("key_storage_capacity", "int"),
        ("key_refresh_rate", "float"),
        # --- Processing ---
        ("processing_delay_ms", "float")
    ]
}