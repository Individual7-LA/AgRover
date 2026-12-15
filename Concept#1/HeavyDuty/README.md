# Concept 1: Heavy-Duty

[AgRover](../../README.md) / [Concept 1](../README.md) / Heavy-Duty

The full-size version, built for heavier farm work, with a sealed aluminum hull, four-wheel suspension, a 6-axis arm and outriggers.

![Concept 1: Heavy-Duty](Body/images/iso.png)

**About the picture:** The electronics in the 3D model are simple stand-ins, there to show what the robot looks like and where things go. That's why the battery is just a blue block. The real circuit board is in [PCB](PCB/README.md).

## Design Files
- [PCB](PCB/README.md): the custom controller board
- [Body](Body/README.md): the 3D model and the parts that need to be made
- [Parts](Parts/README.md): everything that gets bought, with prices
- [Node Box](../Node_Box/README.md): the waterproof box for the nodes that connect this rover to the server

## Specs
These are calculated. The rover hasn't been built or tested yet.

| | |
|---|---|
| Weight | about 129 kg empty |
| Speed | about 4.3 km/h |
| Claw lift | 15 kg |
| Cargo | 20 kg |
| Battery | 24 V 40 Ah, about 6 hours of light work per charge |

## Price Breakdown
Click a name to see every item and its price.

| | Price |
|---|---|
| **[PCB](PCB/README.md#price-breakdown)** | **~$900** |
| **[Body](Body/README.md#price-breakdown)** | **~$5,100** |
| **[Parts](Parts/README.md#price-breakdown)** | **~$6,740** |
| Drive | $1,518 |
| Arm | $1,615 |
| Claw | $175 |
| Outriggers | $300 |
| Power | $1,189 |
| Electronics | $285 |
| 15% of the whole rover for shipping, spares and surprises | ~$1,662 |
| **Import duties** | **~$2,700** |
| Custom PCB | ~$430 |
| Body | ~$2,270 |
| **Total** | **~$15,440** |

Import duties are a rough estimate, assuming the custom parts are made in China. Tariff rates change often.

## Wiring
![Wiring diagram](wiring.png)

## Still To Do
The rover and server software still need to be written.

## Other Versions
- [Concept 1: MVP](../MVP/README.md)
- [Concept 2: Heavy-Duty with onboard AI](../../Concept%232/HeavyDuty_Jetson/README.md)
