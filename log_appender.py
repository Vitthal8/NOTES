# log_appender.py
import datetime # To get current timestamp

def log_message(message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"Processed: {timestamp} - {message}\n"
    # Open in 'a' (append) mode. Cursor starts at the end.
    log_file = open("application.log", "a")
    log_file.write(log_entry)
    log_file.close()
    print(f"Logged: {log_entry.strip()}")

print("--- Starting Application Logging ---")
log_message("Application started successfully.")
log_message("User 'Alice' logged in.")
log_message("Processing data...")
log_message("Application shutting down.")
print("--- Logging Finished ---")

