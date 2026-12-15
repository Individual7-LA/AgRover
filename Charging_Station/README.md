# Solar Charging Station

[AgRover](../README.md) / Charging Station

A solar station the rover backs into to charge itself. It has its own battery, so it can also charge the rover at night. This version is sized for the [Concept 1 MVP](../Concept%231/MVP/README.md).

![MVP rover parked in the charging station](images/iso.png)

It's designed but hasn't been built or tested yet. The electronics in the 3D model are simple stand-ins that show where things go.

## How a Charge Works
1. The rover backs in, and steel guides line up its wheels.
2. Metal pads on its bumper press on the station's spring-loaded contacts.
3. The station checks that it's really a rover, then turns the power on.
4. The charger stops when the battery is full, too hot or below freezing.

## The Charging Port
![Station contacts, rubber stops and hood](images/dock.png)
![Contacts pressing on the rover's pads, with the covers hidden](images/docked.png)

- **On the rover:** a thick plastic block with two flat metal pads bolts onto the back bumper. It has no moving parts.
- **On the station:** four copper contacts on springs. They slide about 5 mm as the rover backs in, which helps scrape off dirt.
- **Rubber stops** take the bump, so the contacts don't have to
- **A hood and a brush** keep rain and dirt off

![Charge port that bolts onto the rover](images/rover_port.png)

## Electronics
![Charging station wiring](wiring.png)

The rover's battery should be charged at 2 to 4 A, so the station is limited to 3.8 A.

| | Estimate |
|---|---|
| Full charge | about 5.2 hours |
| Charges per day | about 1.2 on average, 1.6 in summer, 0.65 in winter |
| Charges stored for cloudy days | about 2 |

These are calculated, not measured. The math is in [charging_math.py](charging_math.py), and the numbers at the top can be changed.

**Safety:**
- The contacts only carry a tiny test signal (about 1 mA) until a rover is parked and answers by radio
- The rover's own pads have no power while it drives
- Both batteries and the charging contacts have fuses, and a red button shuts off charging

## Price Breakdown
| Part | Price |
|---|---|
| 200 W, 24 V solar panel, about 1491 × 681 mm | ~$170 |
| Victron SmartSolar 75/15 solar charger | ~$85 |
| 24 V 50 Ah LiFePO4 station battery | ~$300 |
| Rover charger, 29.2 V, limited to 3.8 A | ~$35 |
| ESP32, LoRa radio and 5 V regulator | ~$30 |
| 2 relays, current sensor and resistors | ~$25 |
| Fuses, panel switch and red shutoff button | ~$50 |
| Wire and conduit | ~$50 |
| Electronics box and battery box | ~$80 |
| 41 mm galvanized strut channel, about 22 m | ~$280 |
| Brackets, corner plates and bolts | ~$120 |
| 2 bent steel wheel runways | ~$150 |
| Metal roof and back wall | ~$100 |
| 4 screw-in ground anchors | ~$60 |
| Dock: housing, hood, contacts, springs, brush and rubber stops | ~$120 |
| Rover charge port: plastic block, metal pads, fuse and ideal diode | ~$60 |

**Total: ~$1,715**

These are all estimates, not quotes. They don't include shipping or import duties, and the station isn't included in the rover prices.

## Files
| File | What it is |
|---|---|
| [charging_station.step](charging_station.step) | The whole station as a 3D model |
| [charging_station_with_rover.step](charging_station_with_rover.step) | The station with the MVP parked inside |
| [rover_charge_port.step](rover_charge_port.step) | The part that bolts onto the rover's bumper |

## Still To Do
- Write the docking and charging software
- Pick the exact rover charger and station battery
- Add the charging wires and a battery temperature sensor inside the rover
- Build the charging port first and test it with mud on it
- Check the frame and ground anchors for strong wind before using it outside
- Design a version for the Heavy-Duty rover

![Back of the station](images/back.png)
