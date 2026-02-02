

INPUT_FILE = "numbers.txt"
OUTPUT_FILE = "results.txt"

total_sum = 0.0
count = 0

print(f"---Processing numbers from {INPUT_FILE} ---")
try:
    with open(INPUT_FILE, "r") as file:
        for line in file:
            clean_line = line.strip()
            if not clean_line:
                continue
            try:
                number = float(clean_line)
                total_sum += number
                count += 1
            except ValueError:
                print(f"Warning: Skipping invalid data '{clean_line}'")
    if count > 0:
        average = total_sum / count
    else:
        raise ZeroDivisionError("No valid numbers found to calculate an average.")
    with open(OUTPUT_FILE, "w") as file:
        file.write(f"Total sum: {total_sum}\n")
        file.write(f"Average: {average}\n")
    print(f"Success! Results written to {OUTPUT_FILE}")
    print(f"Processed {count} valid numbers.")

except FileNotFoundError:
    print(f"Warning: File '{INPUT_FILE}' not found.")
except ZeroDivisionError as e:
    print(f"Error '{e}'.")
except Exception as e:
    print(f"An unexpected error occurred:{e}.")