# Concept 2: MVP with onboard AI

[AgRover](../../README.md) / [Concept 2](../README.md) / MVP with onboard AI

The small rover with its own AI computer, an NVIDIA Jetson Orin Nano Super. It doesn't need a home server. The farmer's phone connects straight to it over Bluetooth and the rover's own Wi-Fi hotspot.

![Concept 2: MVP with onboard AI](Body/images/iso.png)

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
| Camera | 12 MP, on a pan/tilt mount |
| Cargo | about 10 kg on the deck |
| Battery | 24 V 20 Ah, about 10–15% less runtime than the Concept 1 MVP |

## Price Breakdown
Click a name to see every item and its price.

| | Price |
|---|---|
| **[PCB](PCB/README.md#price-breakdown)** | **~$550** |
| **[Body](Body/README.md#price-breakdown)** | **~$1,633** |
| **[Parts](Parts/README.md#price-breakdown)** | **~$2,410** |
| Drive | $275 |
| Frame | $80 |
| Power | $536 |
| Electronics | $145 |
| Arm | $374 |
| Claw | $50 |
| Camera | $18 |
| AI computer | $617 |
| 15% for shipping and spares | ~$314 |
| **Import duties** | **~$1,000** |
| Custom PCB | ~$250 |
| Body parts | ~$650 |
| Motors shipped from overseas | ~$75 |
| Delivery company fees | ~$25 |
| **Total** | **~$5,590** |

Import duties are a rough estimate, assuming the custom parts are made in China. Tariff rates change often.

## Wiring
![Wiring diagram](wiring.png)

## Still To Do
The phone app and rover software still need to be written.

## Other Versions
- [Concept 2: Heavy-Duty with onboard AI](../HeavyDuty_Jetson/README.md)
- [Concept 1: MVP](../../Concept%231/MVP/README.md)
