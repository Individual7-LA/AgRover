# Concept 2: Heavy-Duty with onboard AI - Parts

[AgRover](../../../README.md) / [Concept 2](../../README.md) / [Heavy-Duty with onboard AI](../README.md) / Parts

Everything that gets bought for one rover. Prices are from December 2026. A **~** means it's an estimate; the rest came from store listings. The same list is in [parts_list.csv](parts_list.csv).

## Price Breakdown
### Drive: $1,518
| Qty | Part | Price |
|---|---|---|
| 4 | Wheel gearmotor: 24 V brushed planetary, 150 W, 70-80 rpm loaded, ≥25 N·m cont / 50 N·m peak, encoder, IP65 | ~$680 |
| 4 | Spring-applied brake: 24 V fail-safe brake, ≥30 N·m at wheel (or motor with built-in brake) | ~$180 |
| 4 | Tyre + rim: 13x5.00-6 ag/lug tread on 6 in aluminium rim | ~$220 |
| 4 | Coil-over shock: ~200 mm eye-to-eye, 30 N/mm spring, adjustable preload + rebound, piggyback | ~$280 |
| 2 | Motor driver (drive): Cytron MDDS30 (2 ch x 30 A) | $158 |

### Arm: $1,615
| Qty | Part | Price |
|---|---|---|
| 1 | J1 base slewing ring: ~230 mm 4-point-contact slewing ring bearing with gear | ~$130 |
| 1 | J1 slew gearmotor: 24 V worm gearmotor + pinion, self-locking | ~$80 |
| 1 | J2 shoulder slew drive: 3 in class enclosed worm slew drive + 24 V motor, ≥254 N·m rated, self-locking, IP65 | ~$480 |
| 1 | J3 elbow slew drive: same part as J2 | ~$480 |
| 1 | J4 wrist actuator: Progressive Automations PA-14P 150 lb, 4 in stroke, pot feedback (priced from the 12 V version; needs the 24 V one) | $153 |
| 1 | J5 wrist roll: 24 V worm gearmotor ≥20 N·m, encoder or pot, sealed | ~$95 |
| 4 | Arm motor drivers: Cytron MDD10A (2 ch x 10 A): 3 for the arm, 1 for the outriggers | $87 |
| 1 | Bearings, bushes, pins: 17-4PH shoulder shaft d25, elbow pin d20, bronze bushes, sealed bearings, circlips | ~$110 |

### Claw: $175
| Qty | Part | Price |
|---|---|---|
| 1 | Claw gearmotor: Pololu 37D 24 V 70:1 with encoder (31 kg*cm stall, 10 kg*cm continuous) | ~$50 |
| 1 | Lead screw: TR12x3 left/right-hand screw + 2 bronze nuts | ~$35 |
| 1 | Finger swivel servo: DS5160 60 kg*cm IP67 (on servo header S3) | ~$35 |
| 1 | Series spring + whiffletree hardware: 40 N/mm die spring, pins, bearings | ~$30 |
| 1 | Grip pads: Cast urethane / printed TPU ribbed pads (7) | ~$25 |

### Outriggers: $300
| Qty | Part | Price |
|---|---|---|
| 2 | Outrigger actuator: 24 V 1500 N self-locking linear actuator, ~250 mm stroke, IP65, pot feedback | ~$300 |

### Power: $1,189
| Qty | Part | Price |
|---|---|---|
| 1 | Battery: 8S LiFePO4 40 Ah (25.6 V, 1 kWh), BMS ≥60 A, IP67 case (priced from the Bioenno BLF-2440A) | $740 |
| 1 | Charger: 29.2 V 10 A LiFePO4 charger | ~$70 |
| 1 | Contactor + tool relay: 24 V 100 A main contactor, 40 A tool relay | ~$134 |
| 1 | Fusing, busbar, shunt, SB50, charge port: ATO fuse block, Anderson SB50 pair, IP67 charge port | ~$85 |
| 1 | Wiring + IP67 glands + connectors: silicone wire, Deutsch DT connectors, M20 glands, conduit | ~$160 |

### Electronics: $220
| Qty | Part | Price |
|---|---|---|
| 1 | GNSS module + puck: u-blox class GNSS + puck | ~$30 |
| 2 | Pan/tilt servos: DS5160 IP67 x2 (headers S1, S2) | ~$70 |
| 1 | E-STOP, beacon, lights: IP65 mushroom E-stop, 3-colour beacon, LED light bar + 2 headlights + tail lights | ~$120 |

### AI computer: $609
| Qty | Part | Price |
|---|---|---|
| 1 | NVIDIA Jetson Orin Nano Super Developer Kit: 8 GB, incl. Wi-Fi/BT card; vision + phone link | ~$399 |
| 1 | NVMe SSD: 256 GB M.2 2280 | ~$50 |
| 1 | CSI camera: IMX477 12 MP for Jetson + M12 lens + 500 mm CSI extension (in the sealed camera pod) | ~$70 |
| 1 | Jetson power supply: 24 -> 19 V 5 A buck-boost DC-DC, potted; fuse-block slot F4 (5 A) | ~$33 |
| 1 | Jetson antennas: 2x dual-band 2.4/5 GHz N-type antennas + 2x U.FL -> N-type bulkhead pigtails | ~$45 |
| 1 | Jetson link + mounting: JST-GH 6-pin cable, M2.5 standoffs, thermal pad to tray | ~$12 |

### Total
- Parts: ~$5,626
- 15% of the whole rover for shipping, spares and surprises: ~$1,744

**Total: ~$7,370**

Next: [PCB](../PCB/README.md) · [Body](../Body/README.md)
