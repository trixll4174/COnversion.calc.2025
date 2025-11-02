# generates headings (eg: ---- Heading ----)
def statement_generator(statement, decoration):
    print(f"\n{decoration * 5} {statement} {decoration * 5}")


# displays instructions
def instructions():
    statement_generator("Instructions", "-")

    print('''To use this program:
    xxx to break
    Enter what unit type you want (mass, distance, and time)
    Enter amount, then:
    Enter unit you started with, then:
    Enter the unit you want to convert to
    You can use either full names or shortened versions (e.g., km, g, s)
    Repeat ;)\n''')


# asks users for unit type (time, distance, mass, xxx)
def get_unit_type():
    while True:
        response = input("Choose the unit type (time, distance, mass): ").lower()
        if response == "xxx":
            print("\nThank you for using the Ultimate Conversion Calculator.\n")
            return response
        elif response in ['time', 'distance', 'mass']:
            return response
        else:
            print("\nPlease enter a valid unit type (time, distance, mass)\n")


# Function to check if the user input is a valid positive number (no try used)
def float_check(question):
    while True:
        response = input(question)

        # Check if input is a number using replace and isdigit
        if response.replace(".", "", 1).isdigit():
            number = float(response)
            if number <= 0:
                print("\nPlease enter a number greater than 0.\n")
                continue
            return number
        else:
            print("\nPlease enter a valid number.\n")


# Dictionaries for full unit names and their conversion factors
# Added metric tonne to mass units

time_units = {
    'seconds': 1,
    'minutes': 60,
    'hours': 3600,
    'days': 86400,
    'weeks': 604800,
    'months': 2592000,
    'years': 31536000
}

time_aliases = {
    's': 'seconds',
    'sec': 'seconds',
    'secs': 'seconds',
    'm': 'minutes',
    'min': 'minutes',
    'mins': 'minutes',
    'h': 'hours',
    'hr': 'hours',
    'hrs': 'hours',
    'd': 'days',
    'w': 'weeks',
    'wk': 'weeks',
    'wks': 'weeks',
    'mo': 'months',
    'mth': 'months',
    'mths': 'months',
    'y': 'years',
    'yr': 'years',
    'yrs': 'years'
}

distance_units = {
    'meters': 1,
    'kilometers': 1000,
    'millimeters': 0.001,
    'centimeters': 0.01
}

distance_aliases = {
    'm': 'meters',
    'meter': 'meters',
    'km': 'kilometers',
    'kilometer': 'kilometers',
    'mm': 'millimeters',
    'millimeter': 'millimeters',
    'cm': 'centimeters',
    'centimeter': 'centimeters'
}

mass_units = {
    'grams': 1,
    'kilograms': 1000,
    'tonnes': 1000000
}

mass_aliases = {
    'g': 'grams',
    'gram': 'grams',
    'kg': 'kilograms',
    'kilogram': 'kilograms',
    't': 'tonnes',
    'tonne': 'tonnes'
}


# Normalize unit input (short -> full name)
def normalize_unit(unit, unit_type):
    unit = unit.lower().strip()
    if unit_type == 'time':
        if unit in time_units:
            return unit
        return time_aliases.get(unit, None)
    elif unit_type == 'distance':
        if unit in distance_units:
            return unit
        return distance_aliases.get(unit, None)
    elif unit_type == 'mass':
        if unit in mass_units:
            return unit
        return mass_aliases.get(unit, None)
    return None


# Conversion calculation function
def convert_units(amount, from_unit, to_unit, conversion_dict):
    base_value = amount * conversion_dict[from_unit]
    converted_value = base_value / conversion_dict[to_unit]
    return converted_value


# Function to display valid units for a specific conversion type
def show_valid_units(unit_type):
    if unit_type == 'time':
        valid_units = ['seconds', 'minutes', 'hours', 'days', 'weeks', 'months', 'years']
    elif unit_type == 'distance':
        valid_units = ['meters', 'kilometers', 'millimeters', 'centimeters']
    elif unit_type == 'mass':
        valid_units = ['grams', 'kilograms', 'tonnes']

    print(f"\nEnter a valid unit from the following options: {', '.join(valid_units)}\n")


# Main routine goes here
def main():
    statement_generator("------ The Ultimate Conversion Calculator ------", "-")

    want_instructions = input("Press <enter> to read the instructions or any key to continue ")

    if want_instructions == "":
        instructions()

    while True:
        unit_type = get_unit_type()
        if unit_type == "xxx":
            break

        amount = float_check("Enter the amount: ")

        while True:
            from_unit = input("Enter the unit you started with: ")
            from_unit_norm = normalize_unit(from_unit, unit_type)

            if from_unit_norm is None:
                print(f"\nInvalid unit '{from_unit}'. ", end="")
                show_valid_units(unit_type)
                continue
            break

        while True:
            to_unit = input("Enter the unit you want to convert to: ")
            to_unit_norm = normalize_unit(to_unit, unit_type)

            if to_unit_norm is None:
                print(f"\nInvalid unit '{to_unit}'. ", end="")
                show_valid_units(unit_type)
                continue
            break

        result = convert_units(amount, from_unit_norm, to_unit_norm, globals()[f"{unit_type}_units"])
        print(f"\n{amount} {from_unit_norm} = {result:.10f} {to_unit_norm}\n")


if __name__ == "__main__":
    main()
