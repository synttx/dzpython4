class Fraction:
    """Class representing a fraction and tracking the number of instances created."""
    _created_count = 0

    def __init__(self, numerator, denominator):
        self.numerator = numerator
        self.denominator = denominator
        Fraction._created_count += 1

    @staticmethod
    def get_object_count():
        """Returns the total number of Fraction objects created."""
        return Fraction._created_count


class TemperatureConverter:
    """Class for temperature conversion with tracking of total operations."""
    _calculations_count = 0

    @staticmethod
    def celsius_to_fahrenheit(celsius):
        """Converts Celsius to Fahrenheit."""
        TemperatureConverter._calculations_count += 1
        return (celsius * 9/5) + 32

    @staticmethod
    def fahrenheit_to_celsius(fahrenheit):
        """Converts Fahrenheit to Celsius."""
        TemperatureConverter._calculations_count += 1
        return (fahrenheit - 32) * 5/9

    @staticmethod
    def get_calculations_count():
        """Returns the total number of temperature calculations performed."""
        return TemperatureConverter._calculations_count


class UnitConverter:
    """Class for converting between metric and imperial systems (Length focused)."""

    # Conversion constants
    METERS_TO_FEET = 3.28084
    FEET_TO_METERS = 1 / 3.28084
    METERS_TO_INCHES = 39.3701
    INCHES_TO_METERS = 1 / 39.3701
    KM_TO_MILES = 0.621371
    MILES_TO_KM = 1.60934

    @staticmethod
    def meters_to_feet(meters):
        """Converts meters to feet."""
        return meters * UnitConverter.METERS_TO_FEET

    @staticmethod
    def feet_to_meters(feet):
        """Converts feet to meters."""
        return feet * UnitConverter.FEET_TO_METERS

    @staticmethod
    def meters_to_inches(meters):
        """Converts meters to inches."""
        return meters * UnitConverter.METERS_TO_INCHES

    @staticmethod
    def inches_to_meters(inches):
        """Converts inches to meters."""
        return inches * UnitConverter.INCHES_TO_METERS

    @staticmethod
    def kilometers_to_miles(km):
        """Converts kilometers to miles."""
        return km * UnitConverter.KM_TO_MILES

    @staticmethod
    def miles_to_kilometers(miles):
        """Converts miles to kilometers."""
        return miles * UnitConverter.MILES_TO_KM


def main():
    # --- Task 1 Demonstration ---
    print("--- Завдання 1: Клас Дріб ---")
    f1 = Fraction(1, 2)
    f2 = Fraction(3, 4)
    f3 = Fraction(5, 6)
    print(f"Створено об'єктів Fraction: {Fraction.get_object_count()}")
    print()

    # --- Task 2 Demonstration ---
    print("--- Завдання 2: Конвертація Температури ---")
    c = 25
    f = TemperatureConverter.celsius_to_fahrenheit(c)
    print(f"{c}°C = {f}°F")
    
    f_input = 100
    c_output = TemperatureConverter.fahrenheit_to_celsius(f_input)
    print(f"{f_input}°F = {c_output:.2f}°C")
    
    print(f"Загальна кількість підрахунків температури: {TemperatureConverter.get_calculations_count()}")
    print()

    # --- Task 3 Demonstration ---
    print("--- Завдання 3: Конвертація Систем Мір ---")
    m = 10
    print(f"{m} метрів = {UnitConverter.meters_to_feet(m):.2f} футів")
    print(f"{m} метрів = {UnitConverter.meters_to_inches(m):.2f} дюймів")
    
    km = 100
    print(f"{km} км = {UnitConverter.kilometers_to_miles(km):.2f} миль")
    
    miles = 50
    print(f"{miles} миль = {UnitConverter.miles_to_kilometers(miles):.2f} км")

if __name__ == "__main__":
    main()
