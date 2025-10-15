#!/bin/bash

# =========================================================
#  Script: preprocess_data.sh
#  Description: Preprocess raw satellite imagery and metadata
#  Author: Mohamed Ahmed
#  Project: Multimodal Remote Sensing Analysis (GeoCLIP / Flamingo)
# =========================================================

set -e  # Exit on error
set -o pipefail

# ---------- CONFIGURATION ----------
RAW_DATA_DIR="${1:-data/raw}"
PROCESSED_DATA_DIR="${2:-data/processed}"
LOG_DIR="logs"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
LOG_FILE="${LOG_DIR}/preprocess_${TIMESTAMP}.log"

# ---------- ENVIRONMENT CHECK ----------
mkdir -p "${PROCESSED_DATA_DIR}" "${LOG_DIR}"

echo "========================================" | tee -a "${LOG_FILE}"
echo "[INFO] Starting preprocessing pipeline" | tee -a "${LOG_FILE}"
echo "[INFO] Raw data directory: ${RAW_DATA_DIR}" | tee -a "${LOG_FILE}"
echo "[INFO] Output directory: ${PROCESSED_DATA_DIR}" | tee -a "${LOG_FILE}"
echo "========================================" | tee -a "${LOG_FILE}"

# ---------- STEP 1: Validate Input Data ----------
echo "[STEP 1] Validating input files..." | tee -a "${LOG_FILE}"

if [ ! -d "${RAW_DATA_DIR}" ]; then
    echo "[ERROR] Raw data directory not found: ${RAW_DATA_DIR}" | tee -a "${LOG_FILE}"
    exit 1
fi

NUM_FILES=$(find "${RAW_DATA_DIR}" -type f | wc -l)
if [ "$NUM_FILES" -eq 0 ]; then
    echo "[ERROR] No input files found in ${RAW_DATA_DIR}" | tee -a "${LOG_FILE}"
    exit 1
fi
echo "[OK] Found ${NUM_FILES} raw files" | tee -a "${LOG_FILE}"

# ---------- STEP 2: Run Preprocessing Python Script ----------
echo "[STEP 2] Running Python preprocessing..." | tee -a "${LOG_FILE}"

python3 -m src.scripts.data_preprocessing \
    --input_dir "${RAW_DATA_DIR}" \
    --output_dir "${PROCESSED_DATA_DIR}" \
    --resize 512 \
    --normalize \
    --augment \
    2>&1 | tee -a "${LOG_FILE}"

# ---------- STEP 3: Verify Output ----------
echo "[STEP 3] Verifying processed data..." | tee -a "${LOG_FILE}"

if [ "$(find "${PROCESSED_DATA_DIR}" -type f | wc -l)" -eq 0 ]; then
    echo "[ERROR] No processed files generated in ${PROCESSED_DATA_DIR}" | tee -a "${LOG_FILE}"
    exit 1
fi

echo "[OK] Processed data saved successfully." | tee -a "${LOG_FILE}"

# ---------- COMPLETION ----------
echo "========================================" | tee -a "${LOG_FILE}"
echo "[SUCCESS] Preprocessing completed successfully!" | tee -a "${LOG_FILE}"
echo "[INFO] Log saved at: ${LOG_FILE}" | tee -a "${LOG_FILE}"
echo "========================================"

