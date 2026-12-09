import csv, json, math

def mean(values):
    return sum(values) / len(values) if values else 0

def median(values):
    ordered = sorted(values)
    n = len(ordered)
    if n == 0: return 0
    mid = n // 2
    return ordered[mid] if n % 2 else (ordered[mid-1] + ordered[mid]) / 2

def variance(values):
    if not values: return 0
    avg = mean(values)
    return sum((x - avg) ** 2 for x in values) / len(values)

times, skipped = [], 0
try:
    with open("data/delivery_times.csv", newline="", encoding="utf-8") as source:
        for row_no, row in enumerate(csv.DictReader(source), start=2):
            try:
                value = float(row["delivery_minutes"])
                if value < 0: raise ValueError
                times.append(value)
            except (ValueError, TypeError, KeyError):
                skipped += 1
                print("Skipped invalid row:", row_no)
except FileNotFoundError:
    print("Missing data/delivery_times.csv")

if times:
    var = variance(times)
    result = {
        "valid_record_count": len(times),
        "skipped_invalid_rows": skipped,
        "mean_minutes": round(mean(times), 2),
        "median_minutes": round(median(times), 2),
        "variance_minutes_squared": round(var, 2),
        "standard_deviation_minutes": round(math.sqrt(var), 2)
    }
    print(result)
    with open("reports/delivery_summary.json", "w", encoding="utf-8") as target:
        json.dump(result, target, indent=4)
else:
    print("No valid delivery times found.")
