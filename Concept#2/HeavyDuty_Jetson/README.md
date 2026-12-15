# Concept 2: Heavy-Duty with onboard AI

[AgRover](../../README.md) / [Concept 2](../README.md) / Heavy-Duty with onboard AI

The full-size rover with its own AI computer, an NVIDIA Jetson Orin Nano Super, inside the sealed hull. It thinks for itself, so it doesn't need a home server. The farmer's phone app sends it commands over Bluetooth and gets video and logs over the rover's own Wi-Fi hotspot when it's nearby.

![Concept 2: Heavy-Duty with onboard AI](Body/images/iso.png)

**About the picture:** The electronics in the 3D model are simple stand-ins, there to show what the robot looks like and where things go. That's why the battery is just a blue block. The real circuit board is in [PCB](PCB/README.md).

## Design Files
- [PCB](PCB/README.md): the custom controller board
- [Body](Body/README.md): the 3D model and the parts that need to be made
- [Parts](Parts/README.md): everything that gets bought, with prices

## Specs
These are calculated. The rover hasn't been built or tested yet.

| | |
|---|---|
| AI computer | NVIDIA Jetson Orin Nano Super, 8 GB |
| Camera | 12 MP, in a sealed pod |
| Claw lift | 15 kg |
| Cargo | 20 kg |
| Battery | 24 V 40 Ah |

## Price Breakdown
Click a name to see every item and its price.

| | Price |
|---|---|
| **[PCB](PCB/README.md#price-breakdown)** | **~$900** |
| **[Body](Body/README.md#price-breakdown)** | **~$5,100** |
| **[Parts](Parts/README.md#price-breakdown)** | **~$7,370** |
| Drive | $1,518 |
| Arm | $1,615 |
| Claw | $175 |
| Outriggers | $300 |
| Power | $1,189 |
| Electronics | $220 |
| AI computer | $609 |
| 15% of the whole rover for shipping, spares and surprises | ~$1,744 |
| **Import duties** | **~$2,700** |
| Custom PCB | ~$430 |
| Body | ~$2,270 |
| **Total** | **~$16,070** |

Import duties are a rough estimate, assuming the custom parts are made in China. Tariff rates change often.

## Wiring
![Wiring diagram](wiring.png)

## Still To Do
The phone app and rover software still need to be written.

## Other Versions
- [Concept 2: MVP with onboard AI](../MVP_Jetson/README.md)
- [Concept 1: Heavy-Duty](../../Concept%231/HeavyDuty/README.md)
