# Concept 1: Heavy-Duty - PCB

[AgRover](../../../README.md) / [Concept 1](../../README.md) / [Heavy-Duty](../README.md) / PCB

The controller board for this rover, designed in KiCad 10. 180 × 105 mm, 4 layers. 285 parts.

![PCB](pcb_angle.png)

## Price Breakdown
This board hasn't been quoted yet. The ~$900 is one estimate for the bare boards, parts, assembly and shipping together, scaled up from the MVP board's price.

**Total: ~$900**

## What It Does
- An ESP32-S3 with an OV2640 camera runs the rover
- Controls the drive, arm and outriggers through separate Cytron motor drivers, so no motor current goes through the board
- Has a socket for a LoRa radio
- Reads the wheel encoders and arm position sensors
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
![Bottom view](pcb_bottom.png)

Next: [Body](../Body/README.md) · [Parts](../Parts/README.md)
