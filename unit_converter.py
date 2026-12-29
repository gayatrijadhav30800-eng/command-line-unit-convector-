
def km_to_miles(km):
    return km * 0.621371


def miles_to_km(miles):
    return miles / 0.621371


def kg_to_pounds(kg):
    return kg * 2.20462


def pounds_to_kg(pounds):
    return pounds / 2.20462


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


def get_number():
    while True:
        try:
            value = input("Enter value: ").strip()

            if not value:
                print("Input cannot be empty. Try again.")
                continue

            return float(value)

        except ValueError:
            print("Invalid input! Please enter a number.")


def main():
    while True:
        print("\n===== UNIT CONVERTER =====")
        print("1. Kilometres to Miles")
        print("2. Miles to Kilometres")
        print("3. Kilograms to Pounds")
        print("4. Pounds to Kilograms")
        print("5. Celsius to Fahrenheit")
        print("6. Fahrenheit to Celsius")
        print("7. Exit")

        choice = input("Choose an option (1-7): ").strip()

        if choice == "7":
            print("Thank you for using Unit Converter!")
            break

        conversions = {
            "1": ("Kilometres to Miles", km_to_miles),
            "2": ("Miles to Kilometres", miles_to_km),
            "3": ("Kilograms to Pounds", kg_to_pounds),
            "4": ("Pounds to Kilograms", pounds_to_kg),
            "5": ("Celsius to Fahrenheit", celsius_to_fahrenheit),
            "6": ("Fahrenheit to Celsius", fahrenheit_to_celsius)
        }

        if choice not in conversions:
            print("Invalid choice! Please select 1 to 7.")
            continue

        name, function = conversions[choice]

        number = get_number()
        result = function(number)

        print(f"{name}: {result:.2f}")


if __name__ == "__main__":
    main()
