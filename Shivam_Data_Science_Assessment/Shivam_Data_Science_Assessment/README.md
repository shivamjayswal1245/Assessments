# Shivam Jayswal – Data Science Assessment M1-A1

## Folder guide
- `assessment/` – complete worked-answer document.
- `scripts/` – Section B programs and Section C capstone.
- `data/` – sample delivery-time CSV and starter JSON order store.
- `reports/` – generated analytics report location.
- `section_d/` – AI weather API starter, plus files for your own independent correction and test note.

## Requirements
- Python 3
- `requests` for Task 4 and Section D: `python -m pip install requests`

## Run from this folder
```bash
python scripts/task1_delivery_bill.py
python scripts/task2_cart_total.py
python scripts/task3_delivery_analyzer.py
python scripts/task4_restaurant_weather.py
python scripts/freshcart_manager.py
```

Task 3 reads `data/delivery_times.csv` and creates `reports/delivery_summary.json`.
The capstone reads and writes `data/orders.json`.

## Weather API key
Create a WeatherAPI account and obtain your own API key. Set it as the environment variable `WEATHERAPI_KEY`.
Windows PowerShell (current terminal only):
```powershell
$env:WEATHERAPI_KEY="YOUR_KEY"
python scripts/task4_restaurant_weather.py
```
Section D:
```powershell
$env:WEATHERAPI_KEY="YOUR_KEY"
python section_d/weather_to_csv.py
```
Never put a real API key in a source file or commit it to Git.

## Git start
```bash
git init
git add README.md assessment scripts data reports section_d
git commit -m "Set up FreshCart assessment project"
```

## Before submitting
The assessment says the work must be your own. Review the explanations and make sure you can explain the code. Run each program and take your own screenshots. For Section D, the assessment specifically requires independent testing without AI: identify a real issue, edit `section_d/weather_to_csv_corrected.py` yourself, rerun it, and complete `section_d/YOUR_TEST_NOTES.txt`. Do not claim that the blank corrected file is complete.
