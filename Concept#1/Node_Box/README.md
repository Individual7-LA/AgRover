# Concept 1: Node Box

[AgRover](../../README.md) / [Concept 1](../README.md) / Node Box

A waterproof box that holds one ESP32 node. It straps to a fence post out on the farm, runs on AA batteries with a small solar panel, and passes video and information between the rover and the home server. It works with both Concept 1 rovers.

![Node box](images/iso.png)

It's designed but hasn't been built or tested yet. The electronics in the 3D model are simple stand-ins that show where things go.

## Inside
![Inside the node box](images/inside.png)

- **Top:** the ESP32 board, the LoRa radio, the solar charging parts and the power protection, on a tray that unscrews
- **Bottom:** two packs of 8 AA batteries that slide out
- **Shelf between them:** if a battery leaks, it stays below the electronics

## Keeping Water Out
- A silicone seal runs all the way around the lid, and the screws sit outside it, so they don't make holes into the box
- The only holes into the box are on the bottom, where rain can't sit: two for antennas, one for the solar cable and one for a vent
- The vent lets air pressure even out without letting water in
- The edge of the lid hangs over the seam so rain drips off
- The post mount is part of the box, so nothing is drilled through the back

## How It Works
1. The node sleeps while its LoRa radio listens.
2. If it hears a short signal like "stop", it wakes up, repeats it and goes back to sleep.
3. If the rover has pictures or video to send, the node turns on Wi-Fi, takes the whole batch, passes it to the next node and goes back to sleep.
4. The rover keeps its own copy until the server says it arrived.

Video isn't live, so it can arrive a few minutes late. LoRa is only for short signals because it's too slow for video.

## Batteries and Solar
The solar panel charges **pack 1 only**, and pack 1 has to be rechargeable (NiMH) AAs. Pack 2 is optional.

> **Warning:** Regular AAs can leak or burst if they're charged. Keep the solar switch off unless pack 1 is rechargeable.

| Setup | Lasts about |
|---|---|
| Solar with 8 rechargeable AAs | Keeps itself charged in a sunny spot, about a month with no sun |
| 16 regular AAs, passing along pictures and video | 2 to 3 months |
| 16 regular AAs, only repeating signals | up to a year |
| 16 regular AAs, always on | 3 days |

These are estimates and haven't been measured. In the shade, use regular AAs and leave the panel off.

## Protection
![Battery and protection wiring](wiring.png)

- **Voltage sag:** capacitors cover Wi-Fi's short bursts of power, and the regulator holds a steady 5 V as the batteries run down
- **Corruption:** the node will watch its battery and go to sleep at about 8 V, before the power gets unstable. It also won't save files while it's running, so losing power shouldn't ruin them like it did to the Raspberry Pi in [ScrapProof #1](../../ScrapProof%231/README.md)
- **Corrosion:** a clear protective coating on the boards, a moisture-absorbing pack, and stainless steel screws
- **Backwards batteries and shorts:** each pack has its own diode and a fuse that resets itself

Take both battery packs out before plugging in USB.

## Parts
| Qty | Part | Price |
|---|---|---|
| 1 | XIAO ESP32S3 board | ~$9 |
| 1 | Pololu D24V10F5 5 V regulator | $12.95 |
| 2 | Holder for 8 AA batteries, 107.5 × 31 × 28 mm | ~$8 |
| 8 | Rechargeable NiMH AA batteries | ~$18 |
| 1 | LoRa radio board (SX1262) that plugs onto the XIAO | ~$10 |
| 2 | Outdoor antenna with cable, one Wi-Fi and one LoRa | ~$12 |
| 1 | 2 W, 18 V solar panel, about 140 × 120 mm | ~$8 |
| 1 | Solar charge limiter set to 11.4 V, with a diode | ~$5 |
| 1 | Solar switch | ~$1 |
| 2 | 1N5819 diode | ~$1 |
| 2 | Resettable fuse, 0.75 A | ~$1 |
| 1 set | Capacitors (1000 µF 25 V, 470 µF 10 V, 100 nF) and resistors (470 kΩ, 100 kΩ) | ~$3 |
| 1 | M12 waterproof vent | ~$4 |
| 1 | M12 waterproof cable gland | ~$2 |
| 8 | M4 stainless thumb screws and brass inserts | ~$8 |
| 4 | M3 screws and brass inserts | ~$2 |
| 1 | 3 mm silicone cord, about 60 cm | ~$3 |
| 3 | Stainless band clamps, up to 14 mm wide | ~$7 |
| 1 | Protective coating and moisture pack | ~$4 |

**Total: ~$120 per node with solar, plus the printed parts**

Without solar, using 16 regular AAs, it's about $96.

A **~** means it's an estimate. The printed parts haven't been quoted yet, and nodes aren't included in the rover prices.

## Files
| File | What it is |
|---|---|
| [full_node_box.step](full_node_box.step) | The whole box as a 3D model |
| [parts_to_print](parts_to_print) | The base, lid, electronics tray and solar panel bracket, 1 of each |

The box is about 167 × 207 mm on the front and 81 mm deep, not counting the screws, antennas and solar panel. Print it in ASA or PA12 nylon and paint nylon white, so the sun doesn't damage or overheat it.

## Putting It Up
- Fits round posts about 25 to 45 mm across
- Point the solar panel south, out of the shade
- Mount it as high as you can with the antennas pointing down, in view of the next node
- [Concept 1 MVP](../MVP/README.md): its board doesn't have LoRa, so the rover needs a LoRa radio added
- [Concept 1 Heavy-Duty](../HeavyDuty/README.md): its board has a LoRa socket, but its radio has to be matched to the ones in the nodes

## Still To Do
- Write the node software
- Print one and test it with a hose before trusting it outside
- Pick the exact solar panel and charge limiter
- Measure the real battery life, solar charging, and Wi-Fi and LoRa range

## More Views
![Back of the box on a post](images/back.png)
![Bottom of the box](images/bottom.png)
