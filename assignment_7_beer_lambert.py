"""
BT-101 Assignment 7: Beer-Lambert Law Calculator
A = epsilon * c * l, therefore c = A / (epsilon * l).
"""
def main():
    print("BEER-LAMBERT LAW CONCENTRATION CALCULATOR")
    try:
        absorbance = float(input("Enter absorbance (A): "))
        epsilon = float(input("Enter molar absorptivity, epsilon (L mol^-1 cm^-1): "))
        path_length = float(input("Enter path length (cm): "))
        if absorbance < 0 or epsilon <= 0 or path_length <= 0:
            raise ValueError("Absorbance cannot be negative; epsilon and path length must be positive.")
        concentration = absorbance / (epsilon * path_length)
        print(f"Concentration = {concentration:.6g} mol/L")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
