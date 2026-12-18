"""
BT-101 Assignment 3: Lubricant Property Calculator
VI is calculated from user-supplied ASTM reference values L and H.
For a formal ASTM D2270 result, obtain L and H from the appropriate
standard table for the oil's kinematic viscosity at 100 C.
"""

def calculate_vi(v40, v100, l_value, h_value):
    # ASTM D2270 equation for VI <= 100; higher VI uses the U/H equation.
    if min(v40, v100, l_value, h_value) <= 0:
        raise ValueError("All viscosity and reference values must be positive.")
    if v40 <= h_value:
        return 100.0
    if v40 <= l_value:
        return ((l_value - v40) / (l_value - h_value)) * 100
    # For VI > 100, ASTM uses N = (log H - log U)/log Y, then VI=(10^N-1)/0.00715+100.
    import math
    y = v100
    n = (math.log10(h_value) - math.log10(v40)) / math.log10(y)
    return ((10 ** n - 1) / 0.00715) + 100

def read_oil(label):
    print(f"\nEnter details for {label}")
    v40 = float(input("Kinematic viscosity at 40 C (mm2/s): "))
    v100 = float(input("Kinematic viscosity at 100 C (mm2/s): "))
    flash = float(input("Flash point (C): "))
    fire = float(input("Fire point (C): "))
    cloud = float(input("Cloud point (C): "))
    pour = float(input("Pour point (C): "))
    l_value = float(input("ASTM reference L value for this v100: "))
    h_value = float(input("ASTM reference H value for this v100: "))
    if min(v40, v100, l_value, h_value) <= 0:
        raise ValueError("Viscosities and ASTM reference values must be positive.")
    vi = calculate_vi(v40, v100, l_value, h_value)
    print(f"Viscosity ratio (v40/v100) = {v40 / v100:.3f}")
    print(f"Viscosity Index (VI) = {vi:.2f}")
    print("Fire point is higher than flash point." if fire > flash
          else "Check values: fire point is not higher than flash point.")
    print(f"Cloud point = {cloud:.2f} C; Pour point = {pour:.2f} C")
    return vi

def main():
    print("LUBRICANT PROPERTY CALCULATOR")
    try:
        vi1 = read_oil("Lubricant 1")
        choice = input("\nCompare with a second lubricant? (y/n): ").strip().lower()
        if choice == "y":
            vi2 = read_oil("Lubricant 2")
            if vi1 > vi2:
                print("\nLubricant 1 has the higher viscosity index.")
            elif vi2 > vi1:
                print("\nLubricant 2 has the higher viscosity index.")
            else:
                print("\nBoth lubricants have the same viscosity index.")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
