Smart Shaft Design & Failure Checker is a Python-based mechanical engineering project designed to analyze shaft safety under torsional loading. The program calculates shear stress, determines the Factor of Safety (FoS), and evaluates whether the shaft design is safe or unsafe based on allowable shear stress. It also generates a stress vs shaft diameter graph using Matplotlib for better design visualization and analysis.

Steps how to use the program:
1. Install Required Libraries
  Make sure Python is installed, then install the required libraries:
  pip install numpy matplotlib
2. Run the Program
  Open the Python file in VS Code, PyCharm, or terminal and run:
  python shaft_analysis.py
3. Enter Required Inputs
  The program will ask for:
  Applied Torque (N-mm) → Enter the torque acting on the shaft
  Shaft Diameter (mm) → Enter shaft diameter
  Allowable Shear Stress (MPa) → Enter material allowable stress
4. View Results
  The program will display:
  Calculated Shear Stress
  Factor of Safety (FoS)
  Safety Status (SAFE / UNSAFE)
5. Analyze the Graph
  A graph showing Shear Stress vs Shaft Diameter will appear to help visualize how stress changes with shaft size.

.......Example Input.........
Enter applied torque (N-mm): 50000
Enter shaft diameter (mm): 25
Enter allowable shear stress (MPa): 80
.......Example Output........
Shear Stress = 16.30 MPa
Factor of Safety = 4.91
STATUS: Shaft design is SAFE
