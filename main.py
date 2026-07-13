"""American <-> European unit converter (temperature, distance, weight)."""

# Each entry: display name -> (system label, base-unit factor)
# Distance base unit: meters. Weight base unit: grams.
DISTANCE_UNITS = {
    "Miles": ("US", 1609.344),
    "Feet": ("US", 0.3048),
    "Inches": ("US", 0.0254),
    "Kilometers": ("EU", 1000.0),
    "Meters": ("EU", 1.0),
    "Centimeters": ("EU", 0.01),
}

WEIGHT_UNITS = {
    "Pounds": ("US", 453.59237),
    "Ounces": ("US", 28.349523125),
    "Kilograms": ("EU", 1000.0),
    "Grams": ("EU", 1.0),
}

# Temperature has no linear factor, just the two units for the menu.
TEMPERATURE_UNITS = {
    "Fahrenheit": ("US", None),
    "Celsius": ("EU", None),
}


def convert_temperature(value, from_unit, to_unit):
    if from_unit == to_unit:
        return value
    if from_unit == "Fahrenheit" and to_unit == "Celsius":
        return (value - 32) * 5 / 9
    if from_unit == "Celsius" and to_unit == "Fahrenheit":
        return value * 9 / 5 + 32
    raise ValueError(f"Unsupported temperature conversion: {from_unit} -> {to_unit}")


def convert_linear(value, from_unit, to_unit, units):
    _, from_factor = units[from_unit]
    _, to_factor = units[to_unit]
    base_value = value * from_factor
    return base_value / to_factor


def prompt_choice(prompt, options):
    """Show a numbered menu of options (plus a Back option) and return the chosen
    key, or None if the user chose to go back. Loops on bad input."""
    while True:
        print(prompt)
        print("  0) Back to Main Menu")
        for i, key in enumerate(options, start=1):
            system, _ = options[key]
            print(f"  {i}) {key} ({system})")
        choice = input("> ").strip()
        if choice == "0":
            return None
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return list(options.keys())[int(choice) - 1]
        print("Please enter a valid number from the list above.\n")


def prompt_float(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("Please enter a valid number (e.g. 98.6).\n")


def run_category(name, units, converter):
    print(f"\n--- {name} Conversion ---")
    from_unit = prompt_choice("Convert FROM which unit?", units)
    if from_unit is None:
        return

    # Only offer units from the *other* system: no US->US or EU->EU conversions.
    from_system, _ = units[from_unit]
    to_options = {key: val for key, val in units.items() if val[0] != from_system}

    if len(to_options) == 1:
        # Only one cross-system option exists, so skip asking and use it automatically.
        to_unit = next(iter(to_options))
        print(f"(Converting automatically to {to_unit})")
    else:
        to_unit = prompt_choice("Convert TO which unit?", to_options)
        if to_unit is None:
            return

    value = prompt_float(f"Enter the {from_unit} value to convert: ")

    if converter is convert_temperature:
        result = converter(value, from_unit, to_unit)
    else:
        result = converter(value, from_unit, to_unit, units)

    print(f"\nResult: {value:g} {from_unit} = {result:.2f} {to_unit}\n")


def print_welcome():
    print("=" * 60)
    print("  Welcome to the American <-> European Unit Converter")
    print("=" * 60)
    print(
        "This tool converts values between American (US) and\n"
        "European (EU) units, in either direction (US -> EU or\n"
        "EU -> US). At any unit selection, enter 0 to go back to\n"
        "the Main Menu.\n"
    )
    print("Available categories:")
    print("  1) Temperature  - Fahrenheit (US) <-> Celsius (EU)")
    print("  2) Distance     - Miles/Feet/Inches (US) <-> Kilometers/Meters/Centimeters (EU)")
    print("  3) Weight       - Pounds/Ounces (US) <-> Kilograms/Grams (EU)")
    print()


def main():
    print_welcome()

    main_menu = {
        "1": ("Temperature", TEMPERATURE_UNITS, convert_temperature),
        "2": ("Distance", DISTANCE_UNITS, convert_linear),
        "3": ("Weight", WEIGHT_UNITS, convert_linear),
    }

    while True:
        print("Main Menu: 1) Temperature  2) Distance  3) Weight")
        choice = input("> ").strip()

        if choice not in main_menu:
            print("Please enter 1, 2, or 3.\n")
            continue

        name, units, converter = main_menu[choice]
        run_category(name, units, converter)



if __name__ == "__main__":
    main()
