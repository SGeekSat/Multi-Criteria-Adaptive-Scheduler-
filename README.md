# Multi-Criteria Adaptive CPU Scheduling (MCAS)

An intelligent CPU scheduling framework that combines multi-criteria optimization, real-time entropy analysis, and Machine Learning to make CPU scheduling more adaptive and workload-aware.

## Overview

Traditional CPU scheduling algorithms often rely on fixed policies or predefined scheduling parameters. However, different workloads have different execution characteristics, making a single scheduling strategy less effective across all scenarios.

**MCAS (Multi-Criteria Adaptive CPU Scheduling)** explores an adaptive approach to CPU scheduling by evaluating multiple system parameters and dynamically adjusting scheduling decisions.

The framework integrates real-time entropy-based optimization with Machine Learning to analyze workload behaviour, predict queue conditions, and improve scheduling decisions.

QuantSch provides an interactive Streamlit dashboard to simulate workloads, compare scheduling algorithms, visualize system behaviour, and explore ML-driven scheduling intelligence.

## Key Features

### 1. Multi-Criteria Adaptive Scheduling
- Adaptive scheduling through multiple system parameters.
- Real-time entropy-based workload analysis.
- Dynamic adjustment of scheduling behaviour.
- Evaluation of scheduling trade-offs across different workload scenarios.

### 2. Comparative Scheduler Simulation

Compare MCAS against traditional scheduling approaches:

- **Round Robin (RR)**
- **Shortest Job First (SJF)**
- **Linux Completely Fair Scheduler (CFS)**
- **MCAS — Adaptive Scheduler**

Evaluate performance using metrics such as:
- Average waiting time
- Average turnaround time
- Average response time
- CPU utilization
- Throughput
- Jain's Fairness Index

### 3. Machine Learning Integration

MCAS incorporates two ML components to improve workload awareness and predictive scheduling.

**Random Forest Workload Classifier**

Identifies workload patterns using system signals such as:
- Shannon entropy
- Queue depth
- Burst time distribution
- Starvation pressure

The classifier identifies three workload regimes:
- `CPU_HEAVY`
- `IO_BURST`
- `CHAOTIC`

It also provides classification confidence and supports workload-specific scheduling profiles.

**LSTM Queue Predictor**

Uses recent entropy and queue-size observations to predict future queue depth.

- Uses the last 10 time steps as input.
- Predicts queue depth 5 time steps ahead.
- Supports predictive workload analysis and adaptive scheduling.

### 4. Explainable AI (XAI)

The dashboard includes an XAI decision trace to explore scheduling decisions and understand the factors influencing adaptive behaviour.

### 5. Real-Time Simulation Dashboard

The Streamlit interface provides:
- Real-time simulation visualization.
- Queue density and system entropy monitoring.
- Workload stress scenarios.
- Traffic spike injection.
- Thermal throttling simulation.
- Process queue management.

### 6. Statistical Benchmarking

Run multiple simulation trials and compare scheduler performance using statistical summaries and visualizations.

The dashboard includes comparative performance charts, fairness analysis, CPU utilization, and historical benchmark results.

### 7. Google Borg Trace Benchmarking

MCAS includes a real-world workload benchmarking module using Google Borg traces.

The module allows users to:
- Upload a Borg trace CSV.
- Configure the task sample limit.
- Set the Round Robin quantum.
- Execute comparative scheduling simulations.
- Analyze waiting time, turnaround time, response time, and throughput.
- Generate an AI-assisted performance review using the Groq API.

**Dataset note:** The original Borg trace dataset is not included in this repository because of its large file size. It must be obtained separately and uploaded through the application's benchmarking interface. Dataset use is subject to the original provider's terms and conditions.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend / Dashboard | Streamlit |
| Data Processing | Pandas, NumPy |
| Visualization | Plotly |
| Machine Learning | Scikit-learn |
| Deep Learning | PyTorch |
| AI Integration | Groq API |
| Scheduling Research | CPU Scheduling, Entropy-Based Optimization |

## Project Structure

```text
QuantSch/
│
├── app7.py
├── requirements.txt
├── README.md
│
├── core/
│   ├── storage_engine.py
│   ├── borg_adapter.py
│   ├── workload_classifier.py
│   └── lstm_predictor.py
│
├── schedulers/
│   └── quantum_adaptive.py
│
├── .streamlit/
│   └── secrets.toml
│
└── .gitignore
```

*Note: This is an illustrative structure. The actual repository may contain additional modules and files.*

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/SGeekSat/QuantSch.git
cd QuantSch
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Groq API key

The application uses Groq for AI-assisted benchmark analysis.

For local development, create:

```text
.streamlit/secrets.toml
```

Add:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

Never commit your API key or `secrets.toml` to GitHub.

### 5. Run the application

```bash
streamlit run app7.py
```

The application will open in your browser.

## Training the ML Models

The dashboard includes a dedicated ML training section.

Two models can be trained using simulation-generated data:

| Model | Purpose | Saved File |
|---|---|---|
| Random Forest | Workload classification | `workload_classifier_model.pkl` |
| LSTM | Queue-depth prediction | `lstm_predictor.pt` |

Recommended training configurations:
- Random Forest: 200 samples per workload class.
- LSTM: 150 training simulations.

Train the workload classifier first, followed by the LSTM predictor.

The generated model files are local runtime artifacts and are not required to be committed to the repository.

**Deployment note:** Streamlit Community Cloud uses an ephemeral runtime environment. If the application restarts or is redeployed, locally trained model files may need to be generated again.

## Google Borg Trace Dataset

The Borg benchmarking module expects a compatible CSV file.

To use it:

1. Obtain the Borg trace dataset separately.
2. Open the Google Borg Trace Ground-Truth Benchmark section.
3. Upload the CSV through the file uploader.
4. Configure the task sample limit and Round Robin quantum.
5. Run the comparative benchmark.

The repository intentionally excludes large trace files, including `borg_traces_data.csv` and `temp_borg_trace.csv`.

## Research Focus

MCAS explores the intersection of:

- Operating Systems and CPU Scheduling
- Multi-Criteria Decision Making
- Entropy-Based Dynamic Optimization
- Machine Learning for Workload Classification
- Predictive Queue Modelling
- Explainable AI
- Real-World Workload Benchmarking

The central research direction is to investigate how workload-aware, adaptive scheduling can improve system behaviour across multiple performance criteria rather than optimizing a single metric in isolation.

## Future Scope

Potential directions for further development include:

- More extensive real-world workload evaluation.
- Improved predictive scheduling strategies.
- Further optimization of scheduling parameters.
- Additional workload classification techniques.
- Broader evaluation across heterogeneous workload environments.

## Author

**Surat Satsangi**

Developed as part of postgraduate dissertation research in Computer Science / Engineering Systems.

## Acknowledgements

This project explores CPU scheduling concepts and incorporates Google Borg workload traces for benchmarking. Refer to the original dataset provider's documentation and licensing terms before using or redistributing the data.

---

**Making CPU Scheduling More Adaptive, Intelligent, and Workload-Aware.**

## License

This project is licensed under the [MIT License](LICENSE).

## Attribution

If you use, reference, or build upon this project, please provide appropriate credit by linking back to this repository.

**Author:** Surat Satsangi  
**Repository:** [QuantSch](https://github.com/SGeekSat/QuantSch)

A citation or acknowledgment is appreciated!

