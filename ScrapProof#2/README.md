# ScrapProof #2

[AgRover](../README.md) / ScrapProof #2

My second robot, built almost entirely from scrap and parts left over from [ScrapProof #1](../ScrapProof%231/README.md).

![ScrapProof #2 rover](<../Screenshot 2026-12-13 161417.png>)

## Goals
I didn't have money for new parts, so the goal was to get a rover driving on what I already had. I also took out the Raspberry Pi, which had been destroyed in ScrapProof #1, to move toward a simpler design.

## Parts
- Arduino Uno, 2× L298N drivers, and TalentCell battery (reused from ScrapProof #1) - Free
- 4 motors salvaged from old printers - Free
- 6 mayonnaise jar lids (wheels) - Free
- Resin-printed couplers, melted onto the lids - ~$5 (resin)
- Bottom of a milk crate (chassis) - Free
- Cut-off end of an old TV power cord (wiring) - Free
- Plastic bags (underside protection) - Free
- Soldering iron - $13 (later broke)

**Total: $18**

## How It Works
The TalentCell battery powers two L298N motor drivers, one for each side of the rover. The Arduino Uno tells the drivers which way to turn the motors and how fast.

![ScrapProof #2 wiring diagram](../scrapproof2-wiring.png)

The pin numbers in the diagram are examples, not the ones from the original build.

## What Went Wrong?
It drove for a while before the motors overloaded. They came out of old printers, so I didn't know their voltage rating. Most of the build time also went into melting plastic instead of writing software.

## What I Learned
The problem wasn't skill or resourcefulness. Salvaged parts with unknown specs can't replace rated components, a properly fabricated body, and a real PCB.

It also led to the next design: an ESP32 sends video and position data to a home server, and the server sends back the next action. That became [Concept 1](../Concept%231/README.md).

[Back to AgRover](../README.md)
