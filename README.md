# Vote Tally

A small desktop voting tally app built with Python and PyQt6.

## Features

- Choose between two candidates from a desktop window
- See each candidate's count and the total
- Save the tally locally in a CSV file
- Reject invalid candidate selections

## Requirements

- Python
- PyQt6 (installed with requirements.txt)

## Run

    python -m venv .venv
    .venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    python main.py

On macOS or Linux, activate the environment with source .venv/bin/activate instead.

The app creates votes.csv beside the Python files after the first vote. That runtime file is ignored by Git so local tallies are not uploaded.

## Scope

This is a small local demo. It does not identify voters or protect a tally from tampering, and it is not designed for conducting real elections or other high-stakes voting.

## License

No license has been selected for this project.

