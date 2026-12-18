"""
BT-101 Assignment 6: Wavelength to Frequency and Wavenumber
Input wavelength is in micrometres (micrometers).
"""
C = 299_792_458  # speed of light in m/s

def main():
    print("WAVELENGTH CONVERSION")
    try:
        wavelength_um = float(input("Enter wavelength (micrometres): "))
        if wavelength_um <= 0:
            raise ValueError("Wavelength must be greater than zero.")
        wavelength_m = wavelength_um * 1e-6
        frequency_hz = C / wavelength_m
        wavenumber_cm = 1 / (wavelength_um * 1e-4)
        print(f"Frequency = {frequency_hz:.6e} Hz")
        print(f"Wavenumber = {wavenumber_cm:.2f} cm^-1")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
