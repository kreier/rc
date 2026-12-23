# Bill of Materials — F450 Quadrocopter

Known parts from the repository are filled in below. Replace `TBD` entries as you finalize or measure your build.

## Core Electronics & Propulsion

| Component | Model / Spec | Qty | Weight (g) | Notes / Link |
| --- | --- | :---: | :---: | --- |
| **Frame** | F450 Quadrocopter | 1 | TBD | Standard 450 mm class X-frame |
| **Flight Controller** | Omnibus F4 V3S Plus (LANRC clone, `STM32F405RGT6`) | 1 | TBD | See [flightcontroller/README.md](flightcontroller/README.md) |
| **4-in-1 ESC** | Diatone Mamba F40 40A DShot600 | 1 | TBD | 8-pin JST SH 1.0 mm; see [ESC/README.md](ESC/README.md) |
| **Motors** | 2216 1100 kV brushless | 4 | TBD | See [motors/README.md](motors/README.md) |
| **Propellers** | TBD (e.g., 9×4.5 or 10×4.5) | 4 (+ spares) | TBD | Verify clearance & current draw with battery |
| **GPS / Compass** | Beitian BN-880 (UART + I2C) | 1 | TBD | See [gps/README.md](gps/README.md) |
| **RC Receiver** | TBD (e.g., ELRS / SBUS / iBus) | 1 | TBD | See [radio/README.md](radio/README.md) |
| **Telemetry Radio** | TBD (optional, e.g., 433/915 MHz SiK) | 0–1 | TBD | Useful for Mission Planner / QGC live link |
| **Battery** | TBD (3S or 4S LiPo, capacity/C-rating) | 1 | TBD | See [power/README.md](power/README.md) |
| **Power Connector** | XT60 (TBD) | 1 | TBD | Check gauge against peak amp draw |
| **Capacitor** | Low-ESR electrolytic (recommended on ESC battery pads) | 1 | TBD | Reduces voltage spikes for Mamba F40 |
| **Buzzer / LED** | TBD | 0–1 | TBD | Helpful for arming status & recovery |

## Weight & Performance Summary

| Metric | Value |
| --- | --- |
| Dry Weight (without battery) | TBD g |
| Battery Weight | TBD g |
| **All-Up Weight (AUW)** | **TBD g** |
| Estimated Hover Current | TBD A |
| Estimated Flight Time | TBD min |
