# Concept 1: MVP

[AgRover](../../README.md) / [Concept 1](../README.md) / MVP

A small, affordable farm rover. It patrols with a camera, picks up debris with a 3-finger claw, and sends video to a home server that runs the AI.

![Concept 1: MVP](Body/images/iso.png)

**About the picture:** The electronics in the 3D model are simple stand-ins, there to show what the robot looks like and where things go. That's why the battery is just a blue block. The real circuit board is in [PCB](PCB/README.md).

## Design Files
- [PCB](PCB/README.md): the custom controller board
- [Body](Body/README.md): the 3D model and the parts that need to be made
- [Parts](Parts/README.md): everything that gets bought, with prices
- [Node Box](../Node_Box/README.md): the waterproof box for the nodes that connect this rover to the server
- [Solar Charging Station](../../Charging_Station/README.md): where the rover charges itself

## Specs
These are calculated. The rover hasn't been built or tested yet.

| | |
|---|---|
| Weight | about 29 kg |
| Speed | about 1.5 km/h |
| Arm lift | about 9 kg at 40 cm, 4 kg at 80 cm |
| Cargo | about 10 kg on the deck |
| Battery | 24 V 20 Ah, about 4–5 hours per charge |

## Price Breakdown
Click a name to see every item and its price.

| | Price |
|---|---|
| **[PCB](PCB/README.md#price-breakdown)** | **~$535** |
| **[Body](Body/README.md#price-breakdown)** | **~$1,633** |
| **[Parts](Parts/README.md#price-breakdown)** | **~$1,716** |
| Drive | $275 |
| Frame | $80 |
| Power | $536 |
| Electronics | $159 |
| Arm | $374 |
| Claw | $50 |
| Camera | $18 |
| 15% for shipping and spares | ~$224 |
| **Import duties** | **~$1,000** |
| Custom PCB | ~$250 |
| Body parts | ~$650 |
| Motors shipped from overseas | ~$75 |
| Delivery company fees | ~$25 |
| **Total** | **~$4,880** |

Import duties are a rough estimate, assuming the custom parts are made in China. Tariff rates change often.

## Wiring
![Wiring diagram](wiring.png)

## Still To Do
The rover and server software still need to be written.

## Other Versions
- [Concept 1: Heavy-Duty](../HeavyDuty/README.md)
- [Concept 2: MVP with onboard AI](../../Concept%232/MVP_Jetson/README.md)
