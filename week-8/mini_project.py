import csv

clean_rows = []
skipped_rows = []
rows_attempted = 0

try:
    with open("../week-8/data/messy_data.csv", "r") as file:
        reader = csv.DictReader(file)
        for row_num, row in enumerate(reader, start=1):
            rows_attempted += 1

            if None in row:
                skipped_rows.append(f"Row {row_num}: extra column detected — skipped")
                continue

            try:
                name = row["name"]
                category = row["category"]
                if not name or not category or row["amount"] is None:
                    raise ValueError("missing required field")

                amount = float(row["amount"])
                clean_rows.append({
                    "name": name,
                    "category": category,
                    "amount": amount
                })
            except ValueError as e:
                skipped_rows.append(f"Row {row_num}: ValueError — {e}")
            except KeyError as e:
                skipped_rows.append(f"Row {row_num}: KeyError — missing column {e}")

except FileNotFoundError:
    print('Error: "messy_data.csv" was not found. Please check the file path and try again.')
else:
    print("=== CSV Report ===")
    print(f"Rows attempted:  {rows_attempted}")
    print(f"Rows parsed:     {len(clean_rows)}")
    print(f"Rows skipped:    {len(skipped_rows)}")

    print("\nSkipped rows:")
    for item in skipped_rows:
        print(f"  {item}")

    print("\nClean data:")
    for item in clean_rows:
        print(f"  {item['name']} | {item['category']} | ${item['amount']:.2f}")