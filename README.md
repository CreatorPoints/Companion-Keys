# Companion-Keys
This is my FIRST hardware project and it was a very fun to make all this!

---
# About the project
This is a 7 Keys + 1 Rotary encoder custom built macropad, that features per keys RGB backlighting, Fully customizable macro / keybind and even your own custom animationplaying on the OLED screen it has!

PCB made on KiCAD, Enclosure made on FreeCAD.

---
# Component breakdown
The following components were used (or will be):-
- Seeed XIAO RP2040 (x1)
- through-hole 1N4148 Diodes (x8)
- MX-Style switches (x7)
- 0.91 inch OLED display (x1)
- white blank DSA keycaps (x7)
- SK6812 MINI-E LEDs (x7)
- M3x16mm screws (x4)
- M3x5mx4mm heatset inserts (x4)

---
# BOM
| Id | Designator | Footprint | Quantity | Designation | Supplier and ref |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | D1, D2, D3, D4, D13, D14, D15 | SK6812MINI-E_fixed | 7 | SK6812MINI-E | Hack Club Care Package |
| 2 | D5, D6, D7, D8, D9, D10, D11, D12 | D_DO-35_SOD27_P7.62mm_Horizontal | 8 | 1N4148 | onsemi |
| 3 | SW1, SW2, SW3, SW4, SW5, SW6, SW7 | SW_Cherry_MX_1.00u_PCB | 7 | SW_Push | Cherry MX / Gateron |
| 4 | SW8 | RotaryEncoder_Alps_EC11E-Switch_Vertical_H20mm | 1 | RotaryEncoder_Switch | Alps EC11E |
| 5 | U1 | XIAO-Generic-Hybrid-14P-2.54-21X17.8MM | 1 | MOUDLE-SEEEDUINO-XIAO | Seeed Studio XIAO RP2040 |
| 6 | U2 | ER_OLEDM0.91_1x-I2C | 1 | ER_OLEDM0.91_1x-I2C | 0.91" 128x32 OLED Display |

---
# Screenshots 🎊:
![PCB Schematic](pictures/pcb-schematic.png)
![PCB](pictures/pcb.png)
![Enclosure](pictures/enc-top.png)
![Enclosure](pictures/enc1.png)
![Enclosure](pictures/enc2.png)
