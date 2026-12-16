# AgRover

Welcome to the AgRover Project. ([WebSite](https://individual7-la.github.io/AgRover/))

## The Problem
2026 has been a hard year for American farmers, and it has shown how fragile the agriculture industry really is.

- **Profits are falling.** USDA forecasts net farm income at $143.6 billion for 2026, down 11.8% from 2025. ([DTN](https://www.dtnpf.com/agriculture/web/ag/crops/article/2026/12/02/net-farm-income-projected-fall-15))
- **Costs hit a record.** Production expenses are forecast at a record $497.9 billion, up 5.6%. ([DTN](https://www.dtnpf.com/agriculture/web/ag/crops/article/2026/12/02/net-farm-income-projected-fall-15))
- **Fertilizer and fuel led the increase.** Fertilizer costs rose 16.3% and fuel and oil spending rose 37.5%, outpacing stronger crop sales and government payments. ([RFD-TV](https://www.rfdtv.com/higher-costs-push-farm-income-lower-despite-gains))
- **Borrowing is expensive.** Farm operating loans averaged about 7.1–7.5% this year. ([farmdoc daily](https://farmdocdaily.illinois.edu/2026/06/agricultural-credit-conditions-in-illinois-first-quarter-2026.html), [Kansas City Fed](https://www.kansascityfed.org/agriculture/ag-credit-survey/signs-of-easing-pressure-on-farm-finances/))
- **Supply shocks made it worse.** The Strait of Hormuz, which carries about a fifth of the world's oil and a third of global fertilizer trade, was disrupted for much of the year. ([FCC](https://www.fcc-fac.ca/en/knowledge/economics/strait-of-hormuz-supply-chain-strain))

And this isn't a one-year problem:

- **Farms are disappearing.** The U.S. lost 15,000 farms in 2025 and more than 150,000 since 2018. Small farms took most of the losses; only farms selling over $1 million a year grew in number. ([DTN](https://www.dtnpf.com/agriculture/web/ag/news/article/2026/02/17/us-agriculture-loses-15-000-farms))
- **More farmers are filing for bankruptcy.** Chapter 12 farm bankruptcies rose 46% in 2025, and 2026 filings are running about 19% higher still. ([Farms.com](https://www.farms.com/ag-industry-news/rising-chapter-12-farm-bankruptcies-across-u-s-563.aspx), [University of Arkansas](https://www.uaex.uada.edu/media-resources/news/2026/october/10-22-2026-ark-nalc-q3-bankruptcies.aspx))
- **Farm labor is uncertain.** Most of the roughly 1 million hired farmworkers in the U.S. are noncitizen immigrants, and stepped-up immigration enforcement has made that workforce harder to count on. ([Star Tribune](https://www.startribune.com/minnesota-farm-worker-labor-shortage-immigration-undocumented-foreign-agriculture-temporary-visa/601575517), [CS Monitor](https://www.csmonitor.com/Business/2025/1015/immigration-enforcement-agriculture-farms))
- **Farmers are getting older.** The average U.S. farmer is 58, and 38% are 65 or older. ([USDA Census of Agriculture](https://www.nass.usda.gov/Publications/Highlights/2024/Census22_HL_FarmProducers_FINAL.pdf))

Fewer farms, older farmers, less reliable labor, and higher costs. Policy won't fix this fast enough. So I'm building a robot that helps farmers stay profitable: one that turns farm debris into compost so they can buy less fertilizer, and that runs on a battery instead of diesel.

I started AgRover in 2025 after seeing how physically demanding farm work is on my father's farm in Mississippi. When fuel and fertilizer prices spiked in 2026, the problem became urgent.

I built my first two prototypes, ScrapProof #1 and #2, with very little equipment or money, and was just a beginner when i started, So if you can't decide whether this is an engineering project or a high schooler's engineering journal, that's because it's both.

## Mission

**Near term:** a rover that patrols fence lines, collects sticks and leaves for compost, and maps the farm, starting with small farms like my family's.

**Long term:** a company that helps farmers stay profitable without overworking themselves, overpaying for fertilizer, or wearing out their bodies. The overarching goal being affordable food security that can work anywhere in the world.

## System Design

AgRover Concept1 has three parts that make it Ideal for open-source developers and moving to fields outside of farming:

- **Rover:** an ESP32-based robot that streams video and position data to the server and carries out the actions it receives.
- **Node system:** ESP32-based nodes that take in video and information from the rover and send it to the server, and allows the server to send instructions back to the rover, if there are enough nodes on the full property. [See the node box](Concept%231/Node_Box/README.md).
- **Server:** an open-source home server that runs the AI and decides each rover's next action. It can be run on a normal laptop although slowly and the AI can be trained and programmed to do things outside its general tasks, like collecting trash.

By default, this rover handles surveillance and debris collection. Heavier tasks like plowing are a long-term goal. But after making this design, I realize this is something that might be too difficult to setup and understand for the average farmer, since they are 58 years old on average. So I decided to make a second concept thats only for people who need farming help.

AgRover Concept2 has two parts that make it more company-oriented, easier for rural farmers to understand, and more reliable:

- **Rover:** a robot with its own AI computer (an NVIDIA Jetson Orin Nano Super) built in, so it doesn't need a server, nodes or an internet connection to think. A separate ESP32 board handles the motors and safety, and stops the rover if the AI computer ever freezes.
- **Phone App:** the farmer's own phone connects straight to the rover through an app. Bluetooth sends messages and commands, and the rover makes its own Wi-Fi hotspot so the phone can receive video and logs from the rover when it's nearby the home for charging, even without internet.

Both of these are prototyped with a 3d model of the body made on Fushion360 and PCB made on KiCAD, each have a MVP and a Heavy-Duty Design in their folders.

## Prototypes

### ScrapProof #1
- Elegoo Mars 4 resin printer - $200 (at the time)
- Arduino Uno R3 (Elegoo) - Free (given by a teacher)
- Raspberry Pi 4 Model B - $35
- Adventure Force 1:14 RC Ram truck - $24
- L298N motor drivers - $13
- microSD card - $27
- 7.4 V Li-ion battery - Free (came with the truck)
- TalentCell 12 V battery - $24
- Servo - Free (came with the truck)
- Raspberry Pi 5MP camera module (OV5647) and ribbon cable - $10
- SG90 micro servo - Free (came in a starter kit)
- Resin-printed gear claw - Free (designed and printed myself)
- Buck Converter - $3.50

**Total: $336.50** ($136.50 parts-only)

![ScrapProof #1 rover](1000002905.jpg)
![Raspberry Pi setup](PiPicture.png)
![ScrapProof #1 wiring diagram](scrapproof1-wiring.png)

My first robot, built right after Christmas. I gave weekly progress reports to my school's current headmaster, and the rover learned to approach a leaf and close its claw on it. Over time, low-quality parts and voltage sag destroyed the Raspberry Pi and damaged the TalentCell battery.

[Read more about ScrapProof #1](ScrapProof%231/README.md)

### ScrapProof #2
- Arduino Uno, 2× L298N drivers, and TalentCell battery (reused from ScrapProof #1) - Free
- 4 motors salvaged from old printers - Free
- 6 mayonnaise jar lids (wheels) - Free
- Resin-printed couplers, melted onto the lids - ~$5 (resin)
- Bottom of a milk crate (chassis) - Free
- Cut-off end of an old TV power cord (wiring) - Free
- Plastic bags (underside protection) - Free
- Soldering iron - $13 (later broke)

**Total: $18**

![ScrapProof #2 rover](<Screenshot 2026-12-13 161417.png>)
![ScrapProof #2 wiring diagram](scrapproof2-wiring.png)

Without money for new parts, I removed the Raspberry Pi from the design and planned a simpler architecture for future ESP32-based rovers: the ESP32 sends video and position data to a home server, and the server sends back the next action after AI processing.

Most of this build went into melting plastic rather than writing software. In testing, it drove for a while before the motors overloaded, because I didn't know their voltage rating. That convinced me the problem wasn't skill or resourcefulness. Salvaged parts with unknown specs can't replace rated components, a properly fabricated body, and a real PCB, and that's what the next designs are built around.

[Read more about ScrapProof #2](ScrapProof%232/README.md)

## Designs

Each concept has two versions: an affordable MVP and a Heavy-Duty rover. All four are designed, but none has been built yet.

| | [Concept 1](Concept%231/README.md) (home server) | [Concept 2](Concept%232/README.md) (onboard AI + phone app) |
|---|---|---|
| **MVP** | [~$4,880](Concept%231/MVP/README.md#price-breakdown) | [~$5,590](Concept%232/MVP_Jetson/README.md#price-breakdown) |
| **Heavy-Duty** | [~$15,440](Concept%231/HeavyDuty/README.md#price-breakdown) | [~$16,070](Concept%232/HeavyDuty_Jetson/README.md#price-breakdown) |

Estimated prices for one rover, including import duties.

**About the pictures:** The electronics in the 3D models are simple stand-ins, there to show what the robot looks like and where things go. That's why the battery is just a blue block. The real circuit boards are in each rover's PCB folder.

### Concept 1: MVP (PCBWay Quotes + Store Prices)
- [PCB](Concept%231/MVP/PCB/README.md#price-breakdown): ~$535
- [Body](Concept%231/MVP/Body/README.md#price-breakdown): ~$1,633 (quoted on an earlier body design)
- [Parts](Concept%231/MVP/Parts/README.md#price-breakdown): ~$1,716 (includes 15% for shipping and spares)
- Import duties: ~$1,000

**Total: ~$4,880 after estimated import duties**

[See all the design files](Concept%231/MVP/README.md)

![MVP wiring and pin map](wiring_mvp_pins.png)
![MVP rover design](mvp_v2_iso.png)
![MVP controller PCB](mvp_pcb.png)

After ScrapProof #2, I designed a rover around real, rated parts, with the voltage math and safety worked out so the hardware won't fail the way my earlier builds did. It runs on 24 V, weighs about 29 kg, and drives at about 1.5 km/h (calculated estimates). Its arm is calculated to lift about 9 kg close in (40 cm) and about 4 kg at 80 cm. It carries about 10 kg on its deck and should run 4–5 hours per charge. Instead of loose drivers, it uses a custom controller PCB with its own 5 V regulator, a watchdog that cuts motor power if the code stops running, and an E-stop.

### Concept 1: Heavy-Duty (Estimated Prices)
- [PCB](Concept%231/HeavyDuty/PCB/README.md#price-breakdown): ~$900
- [Body](Concept%231/HeavyDuty/Body/README.md#price-breakdown): ~$5,100
- [Parts](Concept%231/HeavyDuty/Parts/README.md#price-breakdown): ~$6,740 (includes 15% for shipping and spares)
- Import duties: ~$2,700

**Total: ~$15,440 after estimated import duties**

[See all the design files](Concept%231/HeavyDuty/README.md)

![Heavy-duty wiring diagram](heavy_duty_wiring.png)
![Heavy-duty chassis render](chassis_v5c_iso.png)
![Heavy-duty controller PCB (Rev C)](agrover_rev_C_routed_angle.png)

The full version, built for heavier farm work. It carries 20 kg of cargo and lifts 15 kg with its claw. It has a sealed aluminum hull, four-wheel suspension, a 6-axis arm, and outriggers for heavy lifts. It weighs about 129 kg empty, drives at about 4.3 km/h, and runs around 6 hours of light work per charge. This is the long-term goal, not the next build.

### Concept 2: MVP with onboard AI (PCBWay Quotes + Store Prices)
- [PCB](Concept%232/MVP_Jetson/PCB/README.md#price-breakdown): ~$550
- [Body](Concept%232/MVP_Jetson/Body/README.md#price-breakdown): ~$1,633 (quoted on an earlier body design)
- [Parts](Concept%232/MVP_Jetson/Parts/README.md#price-breakdown): ~$2,410 (includes 15% for shipping and spares)
- Import duties: ~$1,000

**Total: ~$5,590 after estimated import duties**

[See all the design files](Concept%232/MVP_Jetson/README.md)

![AI MVP wiring and pin map](mvp_ai_wiring.png)
![AI MVP rover design](mvp_ai_iso.png)
![AI MVP controller PCB](mvp_ai_pcb.png)

The same rover as the Concept 1 MVP, but it thinks for itself. An NVIDIA Jetson Orin Nano Super runs the camera AI on the rover, so there's no home server or node system to set up. The farmer's phone connects over Bluetooth for commands and over the rover's own Wi-Fi hotspot for video.

The phone app and rover software still need to be written.

### Concept 2: Heavy-Duty with onboard AI (Estimated Prices)
- [PCB](Concept%232/HeavyDuty_Jetson/PCB/README.md#price-breakdown): ~$900
- [Body](Concept%232/HeavyDuty_Jetson/Body/README.md#price-breakdown): ~$5,100
- [Parts](Concept%232/HeavyDuty_Jetson/Parts/README.md#price-breakdown): ~$7,370 (includes 15% for shipping and spares)
- Import duties: ~$2,700

**Total: ~$16,070 after estimated import duties**

[See all the design files](Concept%232/HeavyDuty_Jetson/README.md)

![Heavy-duty AI wiring diagram](heavy_duty_ai_wiring.png)
![Heavy-duty AI rover design](heavy_duty_ai_iso.png)
![Heavy-duty AI controller PCB](heavy_duty_ai_pcb.png)

The Concept 1 Heavy-Duty rover with the same onboard AI and phone connection. It keeps the sealed hull, suspension, 6-axis arm, and outriggers, and is designed for the same 20 kg of cargo and 15 kg lift.

The phone app and rover software still need to be written.

### Solar Charging Station (Estimated Prices)
**Total: [~$1,715](Charging_Station/README.md#price-breakdown)** (not included in the rover prices)

[See all the design files](Charging_Station/README.md)

![MVP rover parked in the solar charging station](Charging_Station/images/iso.png)

A station the MVP rover backs into to charge itself from a 200 W solar panel. It has its own battery, so it can also charge at night. It's designed but hasn't been built yet.

## Funding

AgRover has produced two working prototypes on $351 of personal funds and $30 in Hack Club grants. Both proved the core loop: a camera finds a target, the rover drives to it, and a claw grabs it. Both also failed for the same reason: salvaged, toy-grade parts. Funding replaces those parts with engineered ones.

### Concept 1 MVP: ~$4,880 ([price breakdown](Concept%231/MVP/README.md#price-breakdown))
**What it does:** Patrols a farm and collects debris for compost. Its ESP32-S3 streams video and position data to a home server, which runs the AI and sends back each next action. A watchdog and E-stop cut motor power if anything fails.

**What funding changes:** This is the first AgRover that can work outdoors instead of on a porch. It lets me test the full rover-to-server system on my family's farm, measure real runtime and reliability, and collect the field data needed for the heavy-duty version.

### Concept 1 Heavy-Duty: ~$15,440 ([price breakdown](Concept%231/HeavyDuty/README.md#price-breakdown))
**What it does:** Handles heavier hauling and lifting in rougher terrain, with a sealed hull to protect its electronics and a LoRa radio for communication beyond Wi-Fi range.

**What funding changes:** This is the version designed for daily farm use, and the step from prototype to a product that can be piloted on other farms.

### Concept 2 MVP: ~$5,590 ([price breakdown](Concept%232/MVP_Jetson/README.md#price-breakdown))
**What it does:** The same patrol and debris work as the Concept 1 MVP, with the AI running on the rover itself. The farmer uses a phone app to send it commands and get video and logs.

**What funding changes:** It lets me test whether a farmer can use AgRover without setting up a server, nodes, or internet, for about $710 more than the Concept 1 MVP.

### Concept 2 Heavy-Duty: ~$16,070 ([price breakdown](Concept%232/HeavyDuty_Jetson/README.md#price-breakdown)) 
**What it does:** The Heavy-Duty rover's hauling and lifting, with onboard AI and the phone app.

**What funding changes:** This is the version closest to a product a company could sell to farmers.

## Contact
jacksoncole4476@gmail.com

## Collaboration
I'm not collaborating with anyone on this project right now.

## AI Disclosure
The designs were developed with AI assistance, combined with my own work in KiCad and Fusion 360, my electrical engineering knowledge, and lessons from my earlier prototypes.