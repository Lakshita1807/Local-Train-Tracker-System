# 🚆 Mumbai Local Train Tracker

**Explore simulated Mumbai local train movements through a desktop interface.**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![Tkinter](https://img.shields.io/badge/UI-Tkinter-0A192F) ![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)

A learning project built to demonstrate how railway status information can be queried and displayed from structured data. The application uses a local synthetic CSV to look up a train by number, then displays its next station and estimated travel details.

> **Demo only:** there is no live railway feed. All sample times and statuses are fictional; do not use them to plan actual travel.

> **Availability:** this is a desktop application, not a hosted website. Follow the local setup to run it on your computer.

## ✨ Features

| Feature | Description |
| --- | --- |
| Train lookup | Search the local dataset using a train number. |
| Station details | Current station, next station and distance to the next station. |
| Simulated schedule | Estimated arrival at CSMT, delay, and travel time to the next station. |
| Status | Train status and timestamp as recorded in the dataset. |
| Desktop UI | A dark-themed Tkinter interface with input and lookup-error handling. |

## 🔄 How it works

```mermaid
flowchart LR
    A[Local CSV] --> B[Validate and load with Pandas]
    C[Train number input] --> D[Exact dataset lookup]
    B --> D
    D --> E[Tkinter status display]
```

## 🚀 Run locally

Install Python 3.10+ and Git. Tkinter is included with most official Python installations; Linux distributions may require the `python3-tk` OS package.

```bash
git clone https://github.com/Lakshita1807/Local-Train-Tracker-System.git
cd Local-Train-Tracker-System
python -m venv .venv
```

Activate the virtual environment:

- Windows (PowerShell): `.\.venv\Scripts\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

```bash
python -m pip install -r requirements.txt
python "train miniproject.py"
```

Try train number `DEMO001` or `DEMO002` using the bundled fictional dataset.

## 📦 Dataset format

The app reads `train_data.csv` from the script's directory. A minimal synthetic sample is provided. To try your own dataset, use the following CSV header:

```csv
Train_Number,Train_Name,Current_Station,Next_Station,Distance_Between_Stations_km,Time_To_Reach_Next_min,Delay_Minutes,Expected_Arrival_CSMT,Status,Last_Updated
```

Store train numbers as text (leading zeros are preserved). Use trusted, small, non-sensitive data.

## 🧪 Run the tests

`python -m unittest discover -v`

## 🛠️ Tech stack

| Technology | Role |
| --- | --- |
| Python | Application logic and data model |
| Tkinter / ttk | Native desktop UI |
| Pandas | CSV parsing and exact train-number lookup |

## 🔐 Security and limitations

- The app runs locally and needs no account, network connection or API key.
- Only use trusted CSV files. File size, required columns and identifier integrity are checked before loading; malformed or missing data is reported.
- Keep private datasets, credentials and environment files outside Git. The bundled CSV contains only fictional demo rows.
- Real-time rail data integration, schedule validation and route search remain possible future enhancements.

For reporting concerns, see the [security policy](SECURITY.md).

## Author

**Lakshita Jain** · [GitHub profile](https://github.com/Lakshita1807)
