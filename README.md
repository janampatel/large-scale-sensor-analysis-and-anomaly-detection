# Large Scale IoT Sensor Analysis and Anomaly Detection

End-to-end pipeline for large-scale IoT accelerometer data: streaming ETL at 2.7 billion rows, exploratory signal analysis, transient event detection, and SHAP-explained Isolation Forest anomaly scoring.

---

## Dataset

**Source:** 48 days of 3-axis accelerometer data (800 Hz) from a sensor mounted on industrial conveyor belt infrastructure at a high-throughput facility.

| Property | Value |
|---|---|
| Files | 48 × compressed log files |
| Total rows | ~2.71 billion |
| Compressed size | ~26 GB |
| Format | CSV — `accel_x, accel_y, accel_z, unix_timestamp` |
| Time span | ~77 calendar days (Oct 2025 – Jan 2026) |
| Sampling rate | 800 Hz nominal (810.31 Hz ± 10 Hz actual — MEMS clock drift) |

Raw data is not included in this repo. The notebook is fully reproducible given data in the same format.

---

## Pipeline Overview

```
Raw .gz logs
    │
    ▼
[1] ETL         gzip -dc │ awk NF==4 │ polars sink_parquet()
                Streaming; never loads full file into RAM
    │
    ▼
[2] EDA         Time domain · Frequency (Welch PSD + STFT) · Statistics
                Orientation · Magnitude · Stationary detection · Multi-day heatmap
    │
    ▼
[3] Anomaly     Rolling MAD outlier detection → transient event extraction
    Detection   → K-Means clustering (k=5) → Isolation Forest scoring
                → SHAP TreeExplainer attribution
```

---

## Key Findings

- **Conveyor resonance at 243–247 Hz** on X/Z axes; lateral mode at 224 Hz on Y
- **148 transient events** detected on a representative day; 96% are single-sample bag-strike impulses (< 1.25 ms)
- **Peak shock: 32.6 m/s² (3.32g)** — single instantaneous sample
- **8 events flagged as anomalous** (5.4%) across 3 physically distinct classes:
  - Extreme-energy impulses (heavy bag strikes)
  - Long-duration structural vibration bursts (belt engagement ring-down)
  - Axis-anomalous impacts (XZ-only — no lateral Y response)
- **SHAP top drivers:** `energy_int` and `peak_mag` are co-equal at ~0.61 mean |SHAP|

---

## Key Technical Decisions & Trade-offs

| Decision | Choice | Trade-off / Why |
|---|---|---|
| CSV parsing | `gzip -dc \| awk NF==4 \| polars sink_parquet` | C-speed streaming; never loads 3.5 GB of CSV into RAM. pandas would require 5+ GB per file. |
| Malformed rows | Drop `"."` chars | Zero recoverable content; interpolation would fabricate data at unknown timestamps. |
| Parquet dtype | `float32` accel, `float64` timestamp | Halves RAM for the 3 accel columns (~32 GB saved across 48 files) while preserving microsecond timestamp precision. |
| Time-domain viz | Multi-resolution (decimated overview + zoom) | Raw 800 Hz at 19 hours is unrenderable. 1 Hz rollup loses transient detail. Both panels together preserve macro and micro structure. |
| Frequency analysis | Welch PSD + STFT | Welch: clean peak identification on stationary segments. STFT: temporal evolution. Naive full-day FFT smears non-stationary signal. |
| Stationary detection | Rolling std of \|a\|, 0.8 s window | Orientation-invariant (magnitude-based). Per-axis or `\|a\|−g` thresholds fail for tilted sensors. |
| Outlier detection | Rolling MAD, k = 5 | 50% breakdown point vs z-score's 0%. Local (rolling) window respects non-stationarity. |
| Event threshold | 5× rolling 60-second energy baseline | Adapts to local signal level across quiet and active periods. Fixed global threshold over-fires in busy periods or misses events in quiet ones. |
| Clustering k | k = 5 (elbow method) | k = 3 lumps all 142 near-identical impulses into one undifferentiated cluster. k = 5 reveals heavy / standard / XZ-only / micro-burst / vibration sub-types. |
| Anomaly detection | Isolation Forest | Model-free; no density assumptions; handles unequal cluster sizes (C0: ~100 events, C4: 4 events). Native SHAP TreeExplainer support. LOF and One-Class SVM both require tuning that is hard without ground truth labels. |
| Explainability | SHAP TreeExplainer | LIME requires class probability outputs; Isolation Forest outputs anomaly scores. TreeExplainer gives exact Shapley values with O(TLD²) complexity. |

---

## Repo Structure

```
.
├── bhs_accelerometer_analysis.ipynb   # Main Colab notebook — all 3 parts
├── sensor_visualization.py            # Standalone sensor orientation diagram
├── *.png                              # Output plots (saved from notebook)
└── .gitignore
```

**Not in repo (gitignored):**
- Raw `.gz` log files and generated `.parquet` cache
- Internal planning and session tracking docs

---

## Running the Notebook

Designed for **Google Colab with L4 GPU** (52 GB RAM). The ETL step requires:
- Raw `.gz` files mounted from Google Drive
- Polars ≥ 1.21, scipy, scikit-learn, shap

```python
# Install extras not in Colab base
!pip install polars pyarrow shap
```

The notebook is organized as three self-contained parts. Re-run Section 1 (ETL) once to generate the Parquet cache, then Sections 2 and 3 can be iterated independently.

---

## Results

| Section | Output |
|---|---|
| Data quality | Row counts, sampling rate, malformed rows per file |
| Time domain | Multi-resolution 3-axis plots with zoom windows |
| Frequency | Welch PSD (dominant peaks) + STFT spectrogram |
| Stationary detection | Adaptive rolling-std threshold; 10.6% of day stationary |
| Multi-day heatmap | Hourly energy across all 48 days (Polars lazy, 83 s) |
| Event detection | 148 transient events; top-10 characterised with timing, axes, frequency |
| Anomaly scoring | 8 flagged events with Isolation Forest scores + SHAP waterfall explanations |

---

## Author

Janam Patel
