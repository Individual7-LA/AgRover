# AgRover charging station: all the electrical and docking math. Change a number at the top and run it again.
import math
# rover battery (Bioenno BLF-2420A)
V, AH, VCHG, IMAX = 25.6, 20, 29.2, 4.0
I = 3.8                       # charger current limit, just under the battery's 4 A
# station
PANEL, VMP, VOC, ISC = 200, 36.3, 43.5, 5.93      # Rich Solar 200 W 24 V
MPPT_V, MPPT_A = 75, 15                           # Victron SmartSolar 75/15
SB_AH, SB_USE = 50, 0.85                          # station battery and how much of it gets used
SUN = {"winter": 2.5, "average": 4.5, "summer": 6.0}   # full-sun hours a day (assumed)
E_PV, E_SB, E_DC, E_WIRE = 0.75, 0.95, 0.92, 0.98      # assumed: heat+dirt+MPPT, battery, charger, wires
IDLE = 0.6                                             # W, station electronics all day (assumed)
print("ROVER BATTERY"); wh = V*AH; need = 0.9*wh/0.97
print(f"  holds {wh:.0f} Wh; 10% to full takes {need:.0f} Wh; {0.9*AH/I:.1f} h at {I} A + ~0.5 h to top off = ~{0.9*AH/I+0.5:.1f} h")
print(f"  direct from panel would be about {PANEL/27:.1f} A, over the {IMAX} A limit")
print("SOLAR")
for k, h in SUN.items():
    d = (PANEL*h*E_PV - IDLE*24)*E_SB*E_DC*E_WIRE
    print(f"  {k}: panel {PANEL*h*E_PV:.0f} Wh, reaches rover {d:.0f} Wh = {d/need:.2f} charges a day")
r = SB_AH*V*SB_USE*E_DC*E_WIRE; print(f"  station battery {SB_AH*V:.0f} Wh, delivers {r:.0f} Wh = {r/need:.1f} charges with no sun")
print("PANEL TO SOLAR CHARGER")
print(f"  Voc at -30 C: {VOC*(1+0.0029*55):.1f} V (limit {MPPT_V}); Isc {ISC} A (limit {MPPT_A})")
print(f"  Voc at 65 C cell: {VOC*(1-0.0029*40):.1f} V, start needs 28.8+5 = 33.8; Vmp hot {VMP*(1-0.0036*40):.1f} V, running needs 28.8+1 = 29.8")
print(f"  max charge into station battery {PANEL/25.6:.1f} A = {PANEL/25.6/SB_AH:.2f} C; fuse 1.25x = {1.25*PANEL/25.6:.1f} -> 15 A")
pin = VCHG*I/E_DC; print("ROVER CHARGER"); print(f"  out {VCHG*I:.0f} W, in {pin:.0f} W = {pin/22:.1f} A at 22 V; fuse 1.25x = {1.25*pin/22:.1f} -> 10 A; heat {pin-VCHG*I:.0f} W")
print(f"  output fuse 1.25x = {1.25*I:.1f} -> 7.5 A")
R14 = 0.00828; print("VOLTAGE DROP"); 
wire, shoe, fuse, diode = 2*2.5*R14, 2*(0.010/2), 0.015, 0.010
tot = wire+shoe+fuse+diode
for n, x in (("14 AWG wire, 2.5 m each way", wire), ("contacts, 2 shoes each side, 10 mOhm each", shoe), ("fuses", fuse), ("ideal diode", diode)): print(f"  {n}: {x*1000:.0f} mOhm, {x*I*1000:.0f} mV")
print(f"  total {tot*I:.2f} V ({100*tot*I/VCHG:.1f}%); battery sees {VCHG-tot*I:.2f} V at full current and {VCHG:.1f} V as current drops to 0")
print(f"  heat at each shoe {(I/2)**2*0.010*1000:.0f} mW; if one shoe fails {I**2*0.010*1000:.0f} mW; regular diode would waste {0.5*I:.1f} W")
print("ROVER CHECK (22k from station battery, 100k/10k divider to ESP32, 4.7k in rover)")
par = lambda a, b: a*b/(a+b)
for vb in (22, 26, 29):
    f = lambda rr: vb*par(rr, 110e3)/(par(rr, 110e3)+22e3)
    print(f"  battery {vb} V: empty {f(1e12)/11:.2f} V, rover {f(4700)/11:.2f} V, 10k mud {f(10e3)/11:.2f} V, short 0.00 V at the ESP32")
print(f"  while charging {VCHG/11:.2f} V; current into a short {29/22e3*1000:.1f} mA; ID resistor heat {VCHG**2/4700:.2f} W -> use 1 W part")
print("DOCKING"); F = 4*10; print(f"  4 shoes x 10 N = {F} N; rover grip on wet steel at 0.25: {0.25*29*9.81:.0f} N")
v = 1.5/3.6
for vv, m in ((0.1, 29), (v, 29), (v, 39)): ke = 0.5*m*vv**2; print(f"  hit at {vv:.2f} m/s with {m} kg: {ke:.2f} J, about {ke/2/0.010:.0f} N per rubber stop squashing 10 mm")
t = math.tan(math.radians(20)); print(f"  shoe wipes {15*t:.1f} mm over 15 mm of travel; side room: pad half {80} - shoe edge {52} = +/-{28} mm, guides allow +/-{351-336} mm; up/down +/-{15-15*t:.0f} mm")
q = 0.613*40**2; Aw = 1.428*1.52; up = q*1.2*Aw
print("WIND"); print(f"  90 mph: {q:.0f} Pa x 1.2 x {Aw:.2f} m2 = {up/1000:.1f} kN lift; per anchor x2 safety, ignoring weight: {2*up/4/1000:.1f} kN")
