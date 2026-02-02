# Function definitions should ideally be at the top
def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


# --- Main Part of the Script ---
try:
    # 1. Ask for Celsius and convert to Fahrenheit
    # Using float() allows for decimals like 22.5
    c_input = float(input("Enter temperature in Celsius: "))
    f_result = celsius_to_fahrenheit(c_input)

    # FIXED: Changed ":.2 int" to ":.2f"
    print(f"{c_input}°C is equal to {f_result:.2f}°F")

    # 2. Ask for Fahrenheit and convert to Celsius
    f_input = float(input("\nEnter temperature in Fahrenheit: "))
    c_result = fahrenheit_to_celsius(f_input)

    print(f"{f_input}°F is equal to {c_result:.2f}°C")

except ValueError:
    print("Error: Please enter a valid numeric value.")