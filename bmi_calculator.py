# bmi_calculator.py

def calculate_bmi(weight: float, height: float) -> float:
    """Calculate BMI using weight (kg) / height (m^2)."""
    return weight / (height ** 2)


def bmi_category(bmi: float) -> str:
    """Return BMI category based on WHO standards."""
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"


def main():
    print("=== BMI Calculator ===")
    try:
        weight = float(input("Enter your weight in kg: "))
        height = float(input("Enter your height in meters: "))

        bmi = calculate_bmi(weight, height)
        category = bmi_category(bmi)

        print(f"\nYour BMI is: {bmi:.2f}")
        print(f"Category: {category}")
    except ValueError:
        print("⚠️ Invalid input! Please enter numeric values.")


if __name__ == "__main__":
    main()
