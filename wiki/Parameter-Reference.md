# Parameter Quick-Reference

Every CAN-FiX parameter (protocol version **0.7**), grouped by CAN identifier range.  This page is generated from [`src/canfix.json`](https://github.com/billmallard/canfix-spec/blob/master/src/canfix.json), which is built from the master spreadsheet `src/CAN-FIX.ods` -- so it always matches the specification.

For the full normative definitions (data encodings, frame formats, meta data and bit fields) see the [complete specification](https://billmallard.github.io/canfix-spec/), in particular the [Parameters chapter](https://billmallard.github.io/canfix-spec/parameters.html).

**Reading this table**

- **ID** -- the 11-bit CAN frame identifier. A range (e.g. `256-257`) means the parameter occupies several consecutive IDs for multiple instances.
- **Type** -- the [data type](https://billmallard.github.io/canfix-spec/datatypes.html) of the value (see also [Data Types](Data-Types)).
- **Units / Range / Mult** -- engineering units, min/max, and the multiplier (the value each least-significant bit represents).
- **Notes** -- the index dimension (for indexed parameters), the data format, and any per-parameter remarks.

## High Priority Pilot Control Inputs (256-319)

| ID | Parameter | Type | Units | Range | Mult | Notes |
|---|---|---|---|---|---|---|
| 256-257 | Flap Control Switches | BYTE |  |  |  | Discrete Bits; b0 = Up; b1 = Down; b2 - b7 Can be used for predefined notches |
| 258-259 | Trim Switches | WORD |  |  |  | Discrete Bits; b0 = Pitch Up; b1 = Pitch Down; b2 = Pitch Center; b3 = Roll Left; b4 = Roll Right; b5 = Roll Center; b6 = Yaw Left; b7 = Yaw Right; b8 = Yaw Center; b9 = Collective Up; b10 = Collective Dn; b11 = AT Pedals Left; b12 = AT Pedals Right; b13 = AT Pedals Center |
| 260-261 | Electrical Bus Control Switches | BYTE |  |  |  | Discrete Bits |
| 262-263 | Lighting Control Switches | BYTE |  |  |  | Discrete Bits |
| 264-265 | Fuel Pump System Switches | BYTE |  |  |  | Discrete Bits |
| 266-267 | Fuel Valve System Switches | BYTE |  |  |  | Discrete Bits |
| 268-269 | Auto Pilot Commands | WORD |  |  |  | Discrete Bits; b0 = Engage; b1 = Disconnect; b2 = VS Mode; b3 = Alt Hold Mode; b4 = Alt Select Mode; b5 = Heading Increment; b6 = Heading Decrement; b7 = Flight Director; b8 = Yaw Damper; b9 = Level; b10 = Heading Mode; b11 = Track Mode; b12 = Nav Mode; b13 = Approach Mode; b14 = Airspeed Mode; b15 = VNAV Mode; One frame is one button press: set exactly one bit; pressing the same button again is a new frame; A press is a request, not a mode change: the autopilot decides, and answers on 1240; b2, b3 and b7 - b15 name a button; pressing it while its mode is on cancels that mode; The autopilot button is b0 while 1240 index 0 b0 is clear and b1 while it is set; b1 while 1240 index 255 b0 is set acknowledges the disconnect alert; A second control head sends on 269; Divergence from upstream: b7 - b15 and these rules are new; b0 - b6 are unchanged |
| 270-271 | VHF Control Commands | BYTE |  |  |  | Indexed by Radio; Discrete Bits; b0 = PTT; b1 = Flip; b2 = Next Saved Freq; b3 = Prev Saved Freq |
| 272-273 | VOR/LOC Control Commands | BYTE |  |  |  | Indexed by Radio; Discrete Bits; b1 = Flip; b2 = Next Saved Freq; b3 = Prev Saved Freq |
| 274-275 | Transponder Commands | BYTE |  |  |  | Discrete Bits; b0 = IDENT; b1 = ALT; b2 = STBY; b3 = VFR; b4 = OFF; b5 = Squat; b6 = ON; b7 = GND; One frame is one button press: set exactly one of b0 - b4, b6 and b7; pressing the same button again is a new frame; A press is a request, not a mode change: the transponder decides, and answers on 1236 and 1237; b1, b2, b4, b6 and b7 each select a mode and never toggle one: ALT while in ALT stays in ALT; ON replies without altitude (Mode A); GND is the transponder's ground mode; b0 starts an IDENT period; a second press is a second period, and the transponder decides whether it restarts the first; b3 sets the VFR code configured in the transponder itself; b5 is not a button press and keeps its upstream meaning; A code is asked for on 308; a flight ID is set with Parameter Set Commands on 1238; A second control head sends on 275; Divergence from upstream: b6, b7 and these rules are new; b0 - b5 are unchanged |
| 276-277 | Starter / Magneto Commands | BYTE |  |  |  | Discrete Bits |
| 278-279 | Landing Gear Control Position | BYTE |  |  |  | Discrete Bits; 0=Down; 1=Up; b0=Nose; b1=Left; b2=Right |
| 280-281 | Keypad Input | CHAR[2] |  |  |  | Key, Function Key |
| 282-283 | Encoder Input (High Priority) | INT[2],BYTE |  |  |  | Indexed by Unit; Steps Moved; X,Y and Switch Positions; Less than 0 = CCW, Greater than 0 = CW |
| 284-291 | Generic Switches (High Priority) | BYTE[5] |  |  |  | Indexed by Unit; Discrete Bits; User Defined For Multiplexing Switches |
| 292 | Pitch Control Position | INT | % | -100 to 100 | 0.01 | Greater Than 0 = Nose Up |
| 293 | Roll Control Position | INT | % | -100 to 100 | 0.01 | Greater Than 0 = Right |
| 294 | Yaw Control Position | INT | % | -100 to 100 | 0.01 | Greater Than 0 = Right |
| 295 | Collective Control Position | INT | % | -100 to 100 | 0.01 | Greater Than 0 = Up |
| 296 | Anti-Torque Pedals Position | INT | % | -100 to 100 | 0.01 | Greater Than 0 = Right |
| 297 | Flap Control Position | INT | % | -100 to 100 | 0.01 | Greater Than 0 = Down |
| 298 | Left Brake Control Position | UINT | % | 0 to 100 | 0.01 |  |
| 299 | Right Brake Control Position | UINT | % | 0 to 100 | 0.01 |  |
| 300-301 | Engine Throttle Control Position | UINT | % | 0 to 100 | 0.01 |  |
| 302-303 | Engine Prop Control Position | UINT | % | 0 to 100 | 0.01 |  |
| 304-305 | Engine Mixture Control Position | UINT | % | 0 to 100 | 0.01 |  |
| 306-307 | Generic Analog Control (High Priority) | UINT | % | 0 to 100 | 0.01 | Indexed by Unit; User Defined |
| 308-309 | Transponder Code Request | USHORT[4] |  |  |  | Sent by a control head: asks the transponder to set this code; Byte order and digit range as 1236: 1200 is 1, 2, 0, 0; One frame is one request: asking for the code already set sets it again; A request is never the code: the transponder answers on 1236; The transponder refuses a request with a digit above 7 and never clamps one; No special code is refused: 7500, 7600 and 7700 are asked for like any other code; A second control head sends on 309; Divergence from upstream: new parameter |

## High Priority Measured Positions (320-383)

| ID | Parameter | Type | Units | Range | Mult | Notes |
|---|---|---|---|---|---|---|
| 320 | Elevator Position | INT | ° | -90 to 90 | 0.01 | Greater Than 0 = Nose Up |
| 321 | Aileron Position | INT | ° | -90 to 90 | 0.01 | Greater Than 0 = Right |
| 322 | Rudder Position | INT | ° | -90 to 90 | 0.01 | Greater Than 0 = Right |
| 323 | Collective Position | INT | ° | -90 to 90 | 0.01 | Greater Than 0 = Up |
| 324 | Tail Rotor Angle | INT | ° | -90 to 90 | 0.01 | Greater Than 0 = Right |
| 325 | Flap Position | INT | ° | -90 to 90 | 0.01 | Greater Than 0 = Down |
| 326-328 | Landing Gear Position Switches | BYTE |  |  |  | Discrete Bits; b0=Nose Up; b1=Nose Down; b2=Left Up; b3=Left Down; b4=Right Up; b5=Right Down |

## High Priority Flight Data (384-447)

| ID | Parameter | Type | Units | Range | Mult | Notes |
|---|---|---|---|---|---|---|
| 384 | Pitch Angle | INT | ° | -90 to 90 | 0.01 | Greater Than 0 = Nose Up |
| 385 | Roll Angle | INT | ° | -180 to 180 | 0.01 | Greater Than 0 = Right |
| 386 | Angle of Attack | INT | ° | -90 to 90 | 0.01 |  |
| 387 | Indicated Airspeed | UINT | knots | 0 to 999.9 | 0.1 |  |
| 388 | Indicated Altitude | DINT | ft | -1000 to 60,000 |  |  |
| 389 | Heading | UINT | ° | 0 to 359.9 | 0.1 | Magnetic Heading |
| 390 | Vertical Speed | INT | ft/min | -30,000 to 30,000 |  |  |
| 391 | TE Variometer Vertical Speed | INT | knots | -300 to 300 | 0.01 |  |
| 392 | Radar Altitude | UINT | ft | 0 to 60,000 |  |  |
| 393 | Yaw Angle | INT | ° | -180 to 180 | 0.01 |  |
| 394 | Normal Acceleration | INT | g | -30 to 30 | 0.001 |  |
| 395 | Lateral Acceleration | INT | g | -30 to 30 | 0.001 |  |
| 396 | Longitudinal Acceleration | INT | g | -30 to 30 | 0.001 |  |
| 397 | True Airspeed | UINT | knots | 0 to 999.9 | 0.1 |  |
| 398 | Calibrated Airspeed | UINT | knots | 0 to 999.9 | 0.1 |  |
| 399 | Mach Number | UINT | Mach | 0 to 100 | 0.01 |  |
| 400 | Altimeter Setting | UINT | inHg | 0 to 35 | 0.001 |  |
| 401 | Pressure Altitude | DINT | ft | -1,000 to 60,000 |  |  |
| 402 | Flight Director Pitch Command | INT | ° | -90 to 90 | 0.01 | Commanded pitch attitude: absolute, not an error, same sense and scale as 384; Greater Than 0 = Nose Up; Sent by the autopilot while the flight director is on (1240 index 0 b1), at least every 0.5 s; A receiver treats 402 or 403 not heard for 1 s as no flight director command; Divergence from upstream: new parameter |
| 403 | Flight Director Roll Command | INT | ° | -180 to 180 | 0.01 | Commanded roll attitude: absolute, not an error, same sense and scale as 385; Greater Than 0 = Right; Sent by the autopilot while the flight director is on (1240 index 0 b1), at least every 0.5 s; A receiver treats 402 or 403 not heard for 1 s as no flight director command; Divergence from upstream: new parameter |

## High Priority Navigation Data (448-511)

| ID | Parameter | Type | Units | Range | Mult | Notes |
|---|---|---|---|---|---|---|
| 448 | VOR/LOC Deviation | UINT | ° | 0 to 359.9 | 0.1 | Deprecated: use 482, VOR/LOC Deviation (Normalized); Unsigned, so it cannot carry a deviation left of course |
| 449 | Glideslope Deviation | INT | ° | -45 to 45 | 0.01 | Deprecated: use 483, Glideslope Deviation (Normalized); A display cannot turn degrees into needle deflection without the facility's full-scale angle |
| 450 | OBI Flags | WORD |  |  |  | b0 = To/From (To = 1); b1:b2 = Input (00=NAV1, 01=NAV2, 10=GPS1, 11=GPS2); b3 = GS; b4 = LOC/NAV |
| 451 | Aircraft Position Latitude | FLOAT | ° | -90 to 90 |  |  |
| 452 | Aircraft Position Longitude | FLOAT | ° | -180 to 180 |  |  |
| 453 | Groundspeed | UINT | knots | 0 to 2000 | 0.1 |  |
| 454 | True Ground Track | UINT | ° | 0 to 359.9 | 0.1 |  |
| 455 | Magnetic Ground Track | UINT | ° | 0 to 359.9 | 0.1 |  |
| 456 | Cross Track Error | INT | nm |  | 0.01 |  |
| 457 | Selected Course | UINT | ° | 0 to 359.9 | 0.1 |  |
| 458 | Selected Glidepath Angle | UINT | ° | 0 to 90 | 0.1 |  |
| 459 | Selected Vertical Speed | INT | ft/min | -30,000 to 30,000 |  |  |
| 460 | Selected Airspeed | UINT | knots | 0 to 999.9 | 0.1 |  |
| 461 | Selected Altitude | DINT | ft | -1000 to 60,000 |  |  |
| 462 | RAIM Status | USHORT |  |  |  | 0 if Good; Otherwise the ID of the most likely failed satellite |
| 463 | RAIM Horizontal Error | UINT | ft |  |  |  |
| 464 | RAIM Vertical Error | UINT | ft |  |  |  |
| 465 | ADS-B ES Airborne Position Latitude | FLOAT | ° | -90 to 90 |  | Indexed by Aircraft |
| 466 | ADS-B ES Airborne Position Longitude | FLOAT | ° | -180 to 180 |  | Indexed by Aircraft |
| 467 | ADS-B ES Airborne Position Altitude | DINT | ft | -1000 to 60,000 |  | Indexed by Aircraft |
| 468 | ADS-B ES Surface Position Latitude | FLOAT | ° | -90 to 90 |  | Indexed by Aircraft |
| 469 | ADS-B ES Surface Position Longitude | FLOAT | ° | -180 to 180 |  | Indexed by Aircraft |
| 470 | ADS-B ES Surface Position Altitude | DINT | ft | -1000 to 60,000 |  | Indexed by Aircraft |
| 471 | ADS-B ES Status |  |  |  |  | Indexed by Aircraft |
| 472 | ADS-B ES Identification |  |  |  |  | Indexed by Aircraft |
| 473 | ADS-B ES Type |  |  |  |  | Indexed by Aircraft |
| 474 | ADS-B ES Airborne Velocity | UINT | knots | 0 to 2000 | 0.1 | Indexed by Aircraft |
| 475 | ADS-B ES Airborne Bearing | UINT | ° | 0 to 359.9 | 0.1 | Indexed by Aircraft |
| 476 | ADS-B ES Airborne Rate of Climb | INT | ft/min | -30,000 to 30,000 |  | Indexed by Aircraft |
| 477 | ADS-B ES Emergency Priority Status |  |  |  |  | Indexed by Aircraft; Event Driven Information |
| 478 | ADS-B ES Current Trajectory Change Point |  |  |  |  | Indexed by Aircraft; Event Driven Information |
| 479 | ADS-B ES Next Trajectory Change Point |  |  |  |  | Indexed by Aircraft; Event Driven Information |
| 480 | ADS-B ES Operation Coord. Message |  |  |  |  | Indexed by Aircraft; Event Driven Information |
| 481 | ADS-B ES Operational Status |  |  |  |  | Indexed by Aircraft; Event Driven Information |
| 482 | VOR/LOC Deviation (Normalized) | INT | %FS | -100 to 100 | 0.1 | Indexed by Receiver (0 = NAV1, 1 = NAV2); Needle deflection as a percentage of full scale; +/-100 = full-scale deflection; Positive = needle right of center (course lies to the right, fly right); The receiver applies its own VOR or LOC sensitivity; Replaces 448, which is unsigned and in degrees |
| 483 | Glideslope Deviation (Normalized) | INT | %FS | -100 to 100 | 0.1 | Indexed by Receiver (0 = NAV1, 1 = NAV2); Needle deflection as a percentage of full scale; +/-100 = full-scale deflection; Positive = needle above center (aircraft below the glideslope, fly up); Replaces 449, which is in degrees |
| 484 | Selected Heading | UINT | ° | 0 to 359.9 | 0.1 | The heading bug: the target heading for Heading mode (1240 index 1 mode 2); Magnetic, the same reference as 389 Heading; Sent by the one node that holds the setting; other nodes change it with a Parameter Set Command; Divergence from upstream: new parameter |

## High Priority Engine / Aircraft System Data (512-639)

| ID | Parameter | Type | Units | Range | Mult | Notes |
|---|---|---|---|---|---|---|
| 512-513 | N1 or Engine RPM | UINT | RPM |  |  | N1 for Turbines |
| 514-515 | N2, Prop RPM or Rotor RPM | UINT | RPM |  |  | N2 for Turbines |
| 516-517 | Torque | INT |  |  |  |  |
| 518-519 | Turbine Inlet Temperature | UINT | °C |  | 0.1 |  |
| 520-521 | Inter-turbine Temperature | UINT | °C |  | 0.1 |  |
| 522-523 | Turbine Outlet Temperature | UINT | °C |  | 0.1 |  |
| 524-525 | Fuel Pressure Switch | SHORT |  |  |  | 0 = Normal; -1 = Low; 1 = High |
| 526-527 | Oil Pressure Switch | SHORT |  |  |  | 0 = Normal; -1 = Low; 1 = High |
| 528-529 | Oil Temperature Switch | SHORT |  |  |  | 0 = Normal; -1 = Low; 1 = High |
| 530-531 | Coolant Temperature Switch | SHORT |  |  |  | 0 = Normal; -1 = Low; 1 = High |
| 532-533 | Fuel Quantity Switch | SHORT |  |  |  | 0 = Normal; -1 = Low; 1 = High |
| 534-535 | Oil Quantity Switch | SHORT |  |  |  | 0 = Normal; -1 = Low; 1 = High |
| 536-537 | Coolant Quantity Switch | SHORT |  |  |  | 0 = Normal; -1 = Low; 1 = High |
| 538-539 | Fuel Flow | UINT | gal/hr |  | 0.01 |  |
| 540-541 | Fuel Pressure | UINT | psi |  | 0.01 |  |
| 542-543 | Manifold Pressure | UINT | inHg |  | 0.01 |  |
| 544-545 | Oil Pressure | UINT | psi |  | 0.01 |  |
| 546-547 | Oil Temperature | UINT | °C |  | 0.1 |  |
| 548-549 | Coolant Temperature | UINT | °C |  | 0.1 |  |
| 550-553 | Fuel Quantity | UINT | gal |  | 0.01 | Indexed by Aux Tank; Tank n, counting from 1, is sent on identifier 550 + ((n-1) mod 4) with index floor((n-1)/4); Tanks 1-4 are identifiers 550-553 at index 0, tanks 5-8 are 550-553 at index 1, and so on to 1024 tanks; Tanks that share an identifier (for example 1 and 5) must be sent by the same node; Divergence from upstream: the tank numbering rule is defined by this fork (ORG-011) |
| 554-555 | Fuel Pump Pressure | UINT | psi |  | 0.01 |  |
| 556-557 | Oil Quantity | UINT | gal |  | 0.01 |  |
| 558-559 | Coolant Quantity | UINT | gal |  | 0.01 |  |
| 560-561 | Electric Propulsion Motor Current | UINT | A |  |  |  |
| 562-563 | Main Propulsion Bus Voltage | UINT | V |  | 0.1 |  |
| 564-565 | Main Battery Current | INT | A |  |  |  |
| 566-567 | Main Battery Temperature | UINT | °C |  | 0.1 |  |
| 568-569 | Main Battery Charge | UINT | % | 0 to 100 | 0.1 |  |
| 570-571 | Hybrid System Status | WORD |  |  |  |  |
| 572-573 | Upper Deck Pressure | UINT | inHg |  | 0.01 |  |

## High Priority Auxiliary Data (640-767)

| ID | Parameter | Type | Units | Range | Mult | Notes |
|---|---|---|---|---|---|---|
| 640 | Cabin Pressure | UINT | inHg | 0 to 35 | 0.001 |  |
| 641 | Cabin Altitude | INT | ft | -1,000 to 30,000 |  |  |

## Normal Priority Pilot Control Inputs (768-895)

| ID | Parameter | Type | Units | Range | Mult | Notes |
|---|---|---|---|---|---|---|
| 768-775 | Encoder Input | INT[2],BYTE |  |  |  | Indexed by Unit; Steps Moved; X,Y and Switch Positions; Less than 0 = CCW, Greater than 0 = CW |
| 776-783 | Generic Switches | BYTE[5] |  |  |  | Indexed by Unit; Discrete Bits; User Defined For Multiplexing Switches |
| 784 | Speedbrake Control Position | UINT | % | 0 to 100 | 0.01 |  |
| 785 | Cowl Flaps Control Position | UINT | % | 0 to 100 | 0.01 |  |
| 786 | Pitch Trim Control Position | INT | % | -100 to 100 | 0.01 |  |
| 787 | Roll Trim Control Position | INT | % | -100 to 100 | 0.01 |  |
| 788 | Yaw Trim Control Position | INT | % | -100 to 100 | 0.01 |  |
| 789 | Collective Trim Control Position | INT | % | -100 to 100 | 0.01 |  |
| 790 | Anti-Torque Pedals Trim Position | INT | % | -100 to 100 | 0.01 |  |
| 791-798 | Generic Analog Control | UINT | % | 0 to 100 | 0.01 | Indexed by Unit; User Defined |

## Normal Priority Measured Positions (896-1023)

| ID | Parameter | Type | Units | Range | Mult | Notes |
|---|---|---|---|---|---|---|
| 896 | Speedbrake Position | INT | ° | -90 to 90 | 0.01 | Less than 0 = Down; Greater than 0 = Up |
| 897 | Cowl Flaps Position | UINT | % | 0 to 100 | 0.01 | 100% = Open |
| 898 | Pitch Trim Position | INT | ° | -90 to 90 | 0.01 | Less than 0 = Down; Greater than 0 = Up |
| 899 | Roll Trim Position | INT | ° | -90 to 90 | 0.01 | Less than 0 = Left; Greater than 0 = Right |
| 900 | Yaw Trim Position | INT | ° | -90 to 90 | 0.01 | Less than 0 = Left; Greater than 0 = Right |
| 901 | Pitch Trim Motor Speed | INT | % | -100 to 100 | 0.01 | Less than 0 = Down; Greater than 0 = Up |
| 902 | Roll Trim Motor Speed | INT | % | -100 to 100 | 0.01 | Less than 0 = Left; Greater than 0 = Right |
| 903 | Yaw Trim Motor Speed | INT | % | -100 to 100 | 0.01 | Less than 0 = Left; Greater than 0 = Right |
| 904 | Collective Trim Motor Speed | INT | % | -100 to 100 | 0.01 | Less than 0 = Down; Greater than 0 = Up |
| 905 | Anti-Torque Pedals Trim Motor Speed | INT | % | -100 to 100 | 0.01 | Less than 0 = Left; Greater than 0 = Right |
| 906 | Light Status | BYTE |  |  |  | Discrete Bits |
| 907-910 | Fuel Pump Status | BYTE |  |  |  | Discrete Bits |
| 911 | Fuel Valve Status | BYTE |  |  |  | Discrete Bits |
| 912-919 | Generic Analog Measurement | UINT | % | 0 to 100 | 0.01 | Indexed by Unit; User Defined |

## Normal Priority Flight Data (1024-1151)

| ID | Parameter | Type | Units | Range | Mult | Notes |
|---|---|---|---|---|---|---|
| 1024 | Pitch Rate | INT | °/sec | -3000 to 3000 | 0.1 | Less than 0 = Down; Greater than 0 = Up |
| 1025 | Roll Rate | INT | °/sec | -3000 to 3000 | 0.1 | Less than 0 = Left; Greater than 0 = Right |
| 1026 | Yaw Rate | INT | °/sec | -3000 to 3000 | 0.1 | Less than 0 = Left; Greater than 0 = Right |
| 1027 | Turn Rate | INT | °/sec | -3000 to 3000 | 0.1 | Less than 0 = Left; Greater than 0 = Right |
| 1028 | Static Pressure | UINT | inHg |  | 0.001 |  |
| 1029 | Pitot Pressure | UINT | inHg |  | 0.001 |  |
| 1030 | Total Air Temperature | INT | °C | -300 to 300 | 0.01 |  |
| 1031 | Static Air Temperature | INT | °C | -300 to 300 | 0.01 |  |
| 1032 | Density Altitude | DINT | ft | -1,000 to 60,000 |  |  |
| 1033 | True Altitude | DINT | ft | -1,000 to 60,000 |  |  |
| 1034 | GPS Altitude | DINT | ft | -1,000 to 60,000 |  |  |
| 1035 | Wind Speed | UINT | knots | 0 to 2000 | 0.1 |  |
| 1036 | Wind Direction | UINT | ° | 0 to 360 | 0.01 | Magnetic |

## Normal Priority Navigation Data (1152-1279)

| ID | Parameter | Type | Units | Range | Mult | Notes |
|---|---|---|---|---|---|---|
| 1152 | Next Waypoint Identifier | CHAR[5] |  |  |  |  |
| 1153 | Next Waypoint Latitude | FLOAT | ° | -90 to 90 |  |  |
| 1154 | Next Waypoint Longitude | FLOAT | ° | -180 to 180 |  |  |
| 1155 | Next Waypoint Altitude | DINT | ft | -1000 to 60,000 |  |  |
| 1156 | Next Waypoint ETA | USHORT[3] | UTC |  |  | Hour, Min, Sec |
| 1157 | Next Waypoint ETE | USHORT[3] |  |  |  | Hour, Min, Sec |
| 1158 | Waypoint Identifier | CHAR[5] |  |  |  | Indexed by Waypoint |
| 1159 | Waypoint Latitude | FLOAT | ° | -90 to 90 |  | Indexed by Waypoint |
| 1160 | Waypoint Longitude | FLOAT | ° | -180 to 180 |  | Indexed by Waypoint |
| 1161 | Waypoint Altitude | DINT | ft | -1000 to 60,000 |  | Indexed by Waypoint |
| 1162 | Waypoint ETA | USHORT[3] | UTC |  |  | Indexed by Waypoint; Hour, Min, Sec |
| 1163 | Waypoint ETE | USHORT[3] |  |  |  | Indexed by Waypoint; Hour, Min, Sec |
| 1164 | Waypoint, Distance To | UINT | nm |  |  | Indexed by Waypoint |
| 1165 | Waypoint Minimum Altitude | DINT | ft | -1000 to 60,000 |  | Indexed by Waypoint |
| 1166 | Waypoint Minimum Flight Level | UINT |  |  |  | Indexed by Waypoint |
| 1167 | Waypoint Minimum Radar Level | UINT |  |  |  | Indexed by Waypoint |
| 1168 | Waypoint Maximum Altitude | DINT | ft | -1000 to 60,000 |  | Indexed by Waypoint |
| 1169 | Waypoint Maximum Flight Level | UINT |  |  |  | Indexed by Waypoint |
| 1170 | Waypoint Maximum Radar Level | UINT |  |  |  | Indexed by Waypoint |
| 1171 | Waypoint Planned Altitude | DINT | ft | -1000 to 60,000 |  | Indexed by Waypoint |
| 1172 | Waypoint Reserved |  |  |  |  | Indexed by Waypoint |
| 1173 | Destination Identifier | CHAR[5] |  |  |  |  |
| 1174 | Destination Latitude | FLOAT | ° | -90 to 90 |  |  |
| 1175 | Destination Longitude | FLOAT | ° | -180 to 180 |  |  |
| 1176 | Destination Altitude | DINT | ft | -1000 to 60,000 |  |  |
| 1177 | Destination ETA | USHORT[3] | UTC |  |  | Hour, Min, Sec |
| 1178 | Destination ETE | USHORT[3] |  |  |  | Hour, Min, Sec |
| 1179 | Track Error Angle |  | ° |  |  |  |
| 1180-1215 | Reserved |  |  |  |  |  |
| 1216-1219 | VHF Com Frequency | UINT | MHz |  | 0.01 | Indexed by 0=Current, 1=Standby, >1 = Memory Locations |
| 1220-1223 | VOR/ILS Frequency | UINT | ° | 0 to 359 |  | Indexed by 0=Current, 1=Standby, >1 = Memory Locations |
| 1224-1227 | VOR/ILS Identifier | CHAR[5] |  |  |  |  |
| 1228-1231 | Actual VOR Radial | UINT | ° | 0 to 359.9 | 0.1 |  |
| 1232-1235 | Selected VOR Radial | UINT | ° | 0 to 359.9 | 0.1 |  |
| 1236 | Transponder Code | USHORT[4] |  |  |  | Sent by the transponder: the code it is set to, never a request (requests are on 308); Byte 0 = thousands digit, byte 1 = hundreds, byte 2 = tens, byte 3 = units: 1200 is 1, 2, 0, 0; Each digit is 0 - 7; a receiver treats a frame with a digit above 7 as no valid code; Sent at least once a second, changed or not; A receiver treats 1236 not heard for 2 s as no transponder data, never as the last value; Divergence from upstream: upstream gives no digit order, range or sending rules |
| 1237 | Transponder Status | BYTE |  |  |  | Sent by the transponder only; a control head never sends it; b0 - b2 = mode: 0 = OFF, 1 = STBY, 2 = ON, 3 = ALT, 4 = GND, 5 = TEST; Mode numbers never change meaning; 6 and 7 are unused, and a new mode takes the next unused number; ON replies without altitude (Mode A); GND is the ground mode, whether asked for or chosen by the transponder itself; b3 = Replying; b4 = IDENT period running; b5 = ADS-B Out transmitting; b6 = Transponder fault: every value on 1236 - 1239 is then failed, and the transponder sets the Failure bit on each; b7 = ADS-B Out fault: b5 is then not valid; Sent at least once a second, changed or not; A receiver treats 1237 not heard for 2 s as no transponder data, never as the last value; Divergence from upstream: new parameter |
| 1238 | Transponder Flight ID | CHAR[4] |  |  |  | Indexed by 0=Characters 1 - 4, 1=Characters 5 - 8; The flight ID (aircraft identification) the transponder is transmitting, up to 8 characters; Upper-case letters A - Z and digits 0 - 9, left-aligned, padded with spaces (0x20); all spaces is no flight ID; Sent by the transponder, index 0 then index 1 back to back, at least once a second; A receiver takes a new flight ID only from an index 1 that follows an index 0, never half of one; A receiver treats 1238 not heard for 2 s as no transponder data, never as the last value; A control head changes it with two Parameter Set Commands to the transponder, index 0 then index 1; the transponder sets the flight ID when index 1 arrives; Divergence from upstream: new parameter |
| 1239 | Transponder Reported Altitude | DINT | ft | -1,000 to 126,700 |  | The pressure altitude the transponder is transmitting, in its 100 ft steps; Not 401 Pressure Altitude, the air data value it was encoded from; a receiver never shows one in place of the other; Sent by a transponder that exposes it, at least once a second; one that does not sends nothing on 1239; A receiver treats 1239 not heard for 2 s as no reported altitude, never as the last value; Divergence from upstream: new parameter |
| 1240 | Auto Pilot / FD Mode | WORD |  |  |  | Indexed by 0=AP Mode, 1=Horizontal Mode, 2=Vertical Mode, 255=Status; Sent by the autopilot only; a control head never sends it; Index 0 (AP Mode): b0 = Autopilot engaged; b1 = Flight director on; b2 = Yaw damper engaged; Index 1 (Horizontal Mode): b0 - b7 = active lateral mode number; b8 - b15 = armed lateral modes; Lateral modes: 0 = none, 1 = ROL, 2 = HDG, 3 = TRK, 4 = GPS, 5 = VOR, 6 = LOC, 7 = BC, 8 = LVL; Index 2 (Vertical Mode): b0 - b7 = active vertical mode number; b8 - b15 = armed vertical modes; Vertical modes: 0 = none, 1 = PIT, 2 = ALT, 3 = VS, 4 = IAS, 5 = VNAV, 6 = GS, 7 = GP, 8 = LVL; Armed modes: bit 7 + n is set while mode n is armed (b8 = mode 1 ... b15 = mode 8); Armed modes carry no order; a receiver lists them in mode-number order; Active mode is 0 while neither the autopilot nor the flight director is on; Index 255 (Status): b0 = Disconnect alert; b1 - b15 reserved, sent as 0; The disconnect alert is set on every autopilot disconnect and held until acknowledged with 268 b1; Every index is sent at least once a second, changed or not; A receiver treats an index not heard for 2 s as no autopilot data, never as the last value; Mode numbers never change meaning; a new mode takes the next unused number; Divergence from upstream: upstream defines the indexes but no values |

## Normal Priority Engine / Aircraft System Data (1280-1407)

| ID | Parameter | Type | Units | Range | Mult | Notes |
|---|---|---|---|---|---|---|
| 1280-1281 | Cylinder Head Temperature | UINT | °C |  | 0.1 | Indexed by Cylinder |
| 1282-1283 | Exhaust Gas Temperature | UINT | °C |  | 0.1 | Indexed by Cylinder |
| 1284-1285 | Cylinder Head Temp. Rate of Change | UINT | °C/Min |  | 0.1 | Indexed by Cylinder |
| 1286-1287 | Cylinder Head Temp. Deviation | UINT | °C |  | 0.1 |  |
| 1288-1289 | Exhaust Gas Temp.  Rate of Change | UINT | °C/Min |  | 0.1 | Indexed by Cylinder |
| 1290-1291 | Exhaust Gas Temp. Deviation | UINT | °C |  | 0.1 |  |
| 1292-1293 | Carburetor Temperature | UINT | °C |  | 0.1 |  |
| 1294-1297 | Electrical Bus Voltage | UINT | V |  | 0.1 |  |
| 1298-1301 | Electrical Bus Current | UINT | A |  | 0.1 |  |
| 1302-1305 | Generator / Alternator Voltage | UINT | V |  | 0.1 |  |
| 1306-1309 | Generator / Alternator Current | UINT | A |  | 0.1 |  |
| 1310-1311 | Engine Power | UINT | % |  | 0.1 |  |
| 1312-1313 | Total Engine Time | UINT | Hours |  | 0.1 | Indexed by Flight; Index 0 = Total, 1 = last flight, reverse chronological order from there |
| 1314-1315 | Total Engine Time (Tach) | UINT | Hours |  | 0.1 | Indexed by Flight; Index 0 = Total, 1 = last flight, reverse chronological order from there |
| 1316-1317 | Gearbox Speed | UINT | RPM |  |  |  |
| 1318-1319 | Gearbox Oil Pressure Switch | BYTE |  |  |  | 0 = Normal; -1 = Low; 1 = High |
| 1320-1321 | Gearbox Oil Temperature Switch | BYTE |  |  |  | 0 = Normal; -1 = Low; 1 = High |
| 1322-1323 | Gearbox Oil Quantity Switch | BYTE |  |  |  | 0 = Normal; -1 = Low; 1 = High |
| 1324-1325 | Hydraulic Pressure Switch | BYTE |  |  |  | 0 = Normal; -1 = Low; 1 = High |
| 1326-1327 | Hydraulic Temperature Switch | BYTE |  |  |  | 0 = Normal; -1 = Low; 1 = High |
| 1328-1329 | Hydraulic Fluid Quantity Switch | BYTE |  |  |  | 0 = Normal; -1 = Low; 1 = High |
| 1330-1331 | Gearbox Oil Pressure | UINT | psi |  | 0.01 |  |
| 1332-1333 | Gearbox Oil Temperature | UINT | °C |  | 0.1 |  |
| 1334-1335 | Gearbox Oil Quantity | UINT | % | 0 to 100 | 0.01 |  |
| 1336-1337 | Hydraulic Pressure | UINT | psi |  | 0.01 |  |
| 1338-1339 | Hydraulic Temperature | UINT | °C |  | 0.1 |  |
| 1340-1341 | Hydraulic Fluid Quantity | UINT | % | 0 to 100 | 0.01 |  |
| 1342-1345 | Tire Pressure | UINT | psi |  | 0.01 |  |
| 1346-1349 | Strut Pressure | UINT | psi |  | 0.01 |  |
| 1350 | Flight Time | UINT | Hours |  | 0.1 | Indexed by Flight; Index 0 = last flight, reverse chronological order from there |

## Normal Priority Auxiliary Data (1408-1535)

| ID | Parameter | Type | Units | Range | Mult | Notes |
|---|---|---|---|---|---|---|
| 1408 | Time | USHORT[3],UINT | UTC |  |  | Hour, Min, Sec, mSec |
| 1409 | Date | UINT,USHORT[2] |  |  |  | Year, Month, Day |
| 1410 | Time Zone | SHORT | Hours | -12 to 12 | 0.1 |  |
| 1411 | Cabin Temperature | UINT | °C |  | 0.1 |  |
| 1412 | Panel Dimmer Level | USHORT | % | 0 to 100 |  |  |
| 1413 | Longitudinal Center of Gravity | UINT | %MAC | 0 to 100 | 0.1 |  |
| 1414 | Lateral Center of Gravity | INT | % | -100 to 100 | 0.1 |  |
| 1415 | Aircraft Identifier | CHAR[5] |  |  |  |  |
| 1416 | Aircraft Type | CHAR[5] |  |  |  |  |

---

_239 parameters across 12 groups. Generated by `tools/gen_param_reference.py` from `src/canfix.json` (version 0.7). Do not edit by hand -- edit the master spreadsheet and regenerate._
