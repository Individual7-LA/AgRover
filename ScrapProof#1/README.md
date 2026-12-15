# ScrapProof #1

## Preface
Development of this robot started in late December 2025 and lasted most of the school year. I gave weekly progress reports to my school's head of school, who offered in May 2026 to sponsor the project for grants, but I had already signed up for another school program the following year.
 
This is documented in retrospect from those reports, so some technical details may be missing.

## Goals
To prove the concept was possible, the robot had to do a few things on its own:
 
- Drive under load without stalling
- See its surroundings through a camera
- Keep stable power to the motors and electronics
- Detect plants and steer toward them
- Grab plants with its claw
- Run fully offline, with no internet connection
 
It completed every goal except stable power, which turned out to be the most important one. As the battery got low, the motors stopped, the motors made faint noises, and the Raspberry Pi stopped working.
 
These are the parts I used:
- Elegoo Mars 4 resin printer - $200 (at the time)
- Arduino Uno R3 (Elegoo) - Free (given by a teacher)
- Raspberry Pi 4 Model B - $35
- Adventure Force 1:14 RC Ram truck - $24
- L298N motor drivers - $13
- microSD card - $27
- 7.4 V Li-ion battery - Free (came with the truck)
- Servo - Free (came with the truck)
- TalentCell 12 V battery - $24
- Raspberry Pi 5MP camera module (OV5647) and ribbon cable - $10
- SG90 micro servo - Free (came in a starter kit)
- Resin-printed gear claw - Free (designed and printed myself)
- Buck Converter - $3.50

**Total: $336.50** ($136.50 parts-only)
 
![ScrapProof #1 parts](<Screenshot 2026-12-14 141624-1.png>)
![ScrapProof #1 build](1000002742.jpg)

## How It Works
The robot looked for parts of the screen that had both green and a leaf. It checked where that green was along the x-axis and turned until it was near the center. Once the leaf was close enough to take up most of the camera view, it closed the claw. It's not the most advanced setup, but it shows the beginning of what's possible.

![alt text](../scrapproof1-wiring.png)
![alt text](1000002905.jpg)
![alt text](<Screenshot 2026-12-14 144304.png>)
![alt text](1000005395.jpg)


## Software
The Raspberry Pi handled the heavy AI work. It used a green color mask along with an AI image recognizer, and it only acted on areas where both detected green and a leaf.
 
Unfortunately, when the Raspberry Pi was overloaded, all of its files became unrecoverable, so I can't provide the original Python code.

## Documents From Reports
These reports were written for a non-technical reader, so they lack detail on things like the AI and the wiring shown in the chart above.
 
- [Report #1](<Report 1.pdf>)
- [Report #2](<Report 2.pdf>)
- Report #3 (irrelevant for github)
- [Report #4](<Report 4.pdf>)
- [Final Report](<Final Report.pdf>)
- [Project Summary Spring 2026](Project_Summary_and_Introduction.pdf)



## What Went Wrong?
Overall, the parts demanded more than the 11 V battery could handle. The two servos and two motors together drew more current than the battery could fully supply, and as it drained, the voltage sagged. The smaller battery ran the logic for the Arduino and Pi, but neither battery had enough protection or current capacity. With a better battery and a safer power distribution system, all the parts could have survived undamaged.
 
To clarify, the robot started out running entirely on the 7.4 V battery, but that caused a lot of stalling, so the 11 V battery was added for the motors and the servos. Even that couldn't make up for the problem.

[Back to AgRover](../README.md)
