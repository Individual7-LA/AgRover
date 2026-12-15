# Concept 2: MVP with onboard AI - PCB

[AgRover](../../../README.md) / [Concept 2](../../README.md) / [MVP with onboard AI](../README.md) / PCB

The controller board for this rover, designed in KiCad 10. 100 × 95 mm, 2 layers. 116 parts.

![PCB](pcb_angle.png)

## Price Breakdown
Prices with a **~** are estimates. The rest are PCBWay pre-quotes from December 2026, before import duties. The quote was for the Concept 1 MVP's board, which is nearly the same.

| Qty | Item | Price |
|---|---|---|
| 5 | Bare boards (the minimum order) | $5.00 |
| 1 | Assembly: soldering the parts on one board | $424.48 |
|  | Shipping | $28.95 |
|  | Parts on the board | ~$92 |

**Total: ~$550**

## What It Does
- An ESP32 runs the motors and safety while the Jetson runs the AI
- A 6-pin connector links the board to the Jetson
- Sends control signals to three Cytron MDD10A motor drivers, so no motor current goes through the board
- Reads the arm position sensors and wheel encoders
- Designed to cut motor power if the Jetson freezes, the cable comes loose or the E-stop is pressed

## Files
| File | What it is |
|---|---|
| [KiCad](KiCad) | The editable board project |
| [schematic.pdf](schematic.pdf) | The full schematic |
| [gerbers.zip](gerbers.zip) | What a PCB maker needs to make the board |
| [board_parts.csv](board_parts.csv) | Every part soldered to the board |
| [pick_and_place.csv](pick_and_place.csv) | Where each part goes, for assembly |

## Status
It passes KiCad's design checks, but it hasn't been made or tested yet.

## More Views
![Top view](pcb_top.png)

Next: [Body](../Body/README.md) · [Parts](../Parts/README.md)
