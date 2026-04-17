# Fusion-360-Body-to-STEP-exporter
Automatically exports all visible bodies as STEP files. Bypasses timeline history recompute.

## Description
This script provides an automated solution for Fusion 360 users who need to export multiple bodies as separate STEP files.

The provided Python script (`step_exporter.py`) automates the process of exporting all visible bodies in a Fusion 360 design as individual STEP files. 
When you run the script, it prompts the user to select a directory. Each visible body is then saved as a `.step` file in the chosen directory.

Key features:
- **Exports Visible Bodies:** Iterates through the root component and all subcomponents (occurrences) to find bodies that are currently set to visible.
- **Maintains Assembly Positions:** Copies bodies into global coordinates so the exported STEP files retain their exact positions from the overall assembly.
- **Smart Naming:** Names the exported files using the body name (for root bodies) or a combination of the component name and body name (e.g., `Bracket:1_Body1.step`) to cleanly identify parts.
- **Fast Export Without Recompute:** By making a temporary "Direct Design" document for each body and copying the geometry to it, the script exports the bodies instantly without triggering an expensive timeline history recompute.
- **User-Friendly:** Prompts the user for a destination folder and displays a progress bar that allows cancelling the operation midterm.

## Prerequisites
Autodesk Fusion 360 installed on your machine.

## How to Use
1. Open Fusion 360.
2. Navigate to **Design > Utilities > ADD-INS > Scripts and Add-ins**.
3. In the opened dialog box, go to the **My Scripts** tab.
4. Click the **+** (Create) button and choose **New Script**.
5. Select Python as the language and provide a name for the script.
6. Paste the provided script (`step_exporter.py`) into the editor and save.
7. **Make sure all the bodies you want to export are set to visible in the browser.**
8. Run the script by selecting it and clicking the **Run** button.
9. You'll be prompted to select a folder. Choose your desired directory.
10. The script will then export each visible body to the specified folder.

## Notes
- Ensure your design is saved before running the script.
- Always back up your work before using any scripts to prevent potential loss.
- Only bodies and occurrences that are set to visible will be exported.

## License
This project is licensed under the MIT License.
