# BT-101 Engineering Chemistry — Programming Assignments 1–8

Language: **Python 3**  
Faculty: Dr. Swati Dubey  
Submission date shown on the assignment sheets: **17 December 2026**

## Files
1. `assignment_1_water_hardness.py` — EDTA hardness and temporary/permanent hardness percentages.
2. `assignment_2_lime_soda.py` — theoretical lime-soda requirements and menu of softening methods.
3. `assignment_3_lubricants.py` — viscosity ratio, VI, flash/fire, cloud/pour points and comparison.
4. `assignment_4_polymers.py` — polymer type, monomers, properties, applications and biodegradable examples.
5. `assignment_5_electronic_configuration.py` — electronic configuration, period, block and first-20 database.
6. `assignment_6_wavelength.py` — frequency and wavenumber from wavelength in micrometres.
7. `assignment_7_beer_lambert.py` — concentration using Beer-Lambert law.
8. `assignment_8_ir_groups.py` — probable functional group from IR peak position.

## Run on Windows 11
1. Install Python 3 from https://www.python.org/downloads/ and select **Add Python to PATH** during setup.
2. Open the folder in File Explorer.
3. Click the address bar, type `cmd`, and press Enter.
4. Run any program, for example:

   `py assignment_1_water_hardness.py`

Repeat with the required filename for the other assignments.

## Creating Windows executable (.exe)
Install PyInstaller in Command Prompt:

`py -m pip install pyinstaller`

Then, from this folder, run (one command per program):

`py -m PyInstaller --onefile assignment_1_water_hardness.py`

The executable will be created inside the `dist` folder. Repeat for each assignment. Build the `.exe` on Windows for Windows.

## Important calculation notes
- Assignment 1 uses the exact hardness formula printed in the assignment sheet.
- Assignment 2 asks for calcium and magnesium salt quantities but does not specify the salt forms. This implementation asks for calcium/magnesium temporary and permanent hardness as mg/L expressed as CaCO3, and calculates theoretical pure lime and soda requirements using standard stoichiometric factors. It excludes purity correction and excess dose.
- Assignment 3 requires ASTM reference values L and H for the selected viscosity at 100 °C. Enter the correct L and H values from the applicable ASTM D2270 table. The program cannot select those table values automatically.
- Assignment 5 uses Aufbau filling order and includes selected common exceptions. The first-20 database is the specific additional task in the assignment.
- Assignment 8 includes the ranges printed in the assignment plus a few common approximate ranges. An IR peak alone does not always identify a unique functional group.

Check calculations and sample inputs with your class notes before submission.
