# Concept 1: MVP - PCB

[AgRover](../../../README.md) / [Concept 1](../../README.md) / [MVP](../README.md) / PCB

The controller board for this rover, designed in KiCad 10. 100 × 95 mm, 2 layers. About 108 parts.

![PCB](pcb_angle.png)

## Price Breakdown
Prices with a **~** are estimates. The rest are PCBWay pre-quotes from December 2026, before import duties.

| Qty | Item | Price |
|---|---|---|
| 5 | Bare boards (the minimum order) | $5.00 |
| 1 | Assembly: soldering the parts on one board | $424.48 |
|  | Shipping | $28.95 |
|  | Parts on the board | ~$77 |

**Total: ~$535**

## What It Does
- A Seeed XIAO ESP32S3 Sense runs the rover and its camera
- Sends control signals to three Cytron MDD10A motor drivers, so no motor current goes through the board
- Makes its own 5 V for the servos and ESP32
- Reads the arm position sensors and wheel encoders
- A watchdog cuts motor power if the code stops running, and the E-stop cuts it directly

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
