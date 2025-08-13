# Requires PowerShell
# One-click runner for the climate risk pipeline

$ErrorActionPreference = "Stop"

# Activate venv
if (-Not (Test-Path ".\.venv\Scripts\python.exe")) {
	python -m venv .venv
}
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\pip.exe install -r requirements.txt

# Run pipeline (CSV + figures)
.\.venv\Scripts\python.exe src\run_pipeline.py

# Execute notebook and export HTML
.\.venv\Scripts\python.exe -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=1200 --output notebooks\Climate_Transition_Risk_ICAAP_executed.ipynb notebooks\Climate_Transition_Risk_ICAAP.ipynb
.\.venv\Scripts\python.exe -m jupyter nbconvert --to html notebooks\Climate_Transition_Risk_ICAAP_executed.ipynb --output notebooks\Climate_Transition_Risk_ICAAP_executed.html

Write-Host "Done. Outputs in data\outputs, figures in reports\figures, HTML notebook in notebooks\." 