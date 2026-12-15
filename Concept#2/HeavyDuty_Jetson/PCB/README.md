# Concept 2: Heavy-Duty with onboard AI - PCB

[AgRover](../../../README.md) / [Concept 2](../../README.md) / [Heavy-Duty with onboard AI](../README.md) / PCB

The controller board for this rover, designed in KiCad 10. 180 × 105 mm, 4 layers. 266 parts.

![PCB](pcb_angle.png)

## Price Breakdown
This board hasn't been quoted yet. The ~$900 is one estimate for the bare boards, parts, assembly and shipping together, scaled up from the MVP board's price.

**Total: ~$900**

## What It Does
- An ESP32-S3 runs the motors and safety while the Jetson runs the AI
- A 6-pin connector links the board to the Jetson
- Controls the drive, arm and outriggers through separate Cytron motor drivers, so no motor current goes through the board
- Designed to cut motor power and clamp the spring brakes if the Jetson stops responding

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
