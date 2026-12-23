# Wiring & Pinouts — F450 Quadrocopter

Keep editable diagram sources (`.drawio`, `.svg`, or KiCad) and clear pin-by-pin tables in this folder.

## FC ↔ 4-in-1 ESC (8-pin JST SH 1.0 mm)

Per [flightcontroller/README.md](../flightcontroller/README.md) and [ESC/README.md](../ESC/README.md), the **Omnibus F4 V3S Plus** (LANRC clone) and **Diatone Mamba F40** share an 8-pin JST SH 1.0 mm connector, except pins 7 and 8 needed to be swapped on the cable:

| Pin | FC Side (Omnibus F4 V3S Plus) | ESC Side (Mamba F40) | Note |
| :---: | --- | --- | --- |
| 1–6 | Power / GND / M1–M4 | Power / GND / M1–M4 | Verify order against [wiring_F4_ESC_Mamba_F40.jpg](../flightcontroller/wiring_F4_ESC_Mamba_F40.jpg) |
| 7 | `CUR` | `NC` | Swapped on the cable to match |
| 8 | `GND` | `CUR` | Swapped on the cable to match |

> **Safety Check:** Before connecting a LiPo for the first time, always verify continuity and polarity (VBAT/GND/CUR) with a multimeter and use a **smoke stopper**.

## UART & Bus Allocation (Template)

Fill in exact pad labels and ArduPilot `SERIALx_*` mappings once wired:

| FC Bus / Pad | Connected Device | Protocol / Baud | ArduPilot Parameter | Status |
| --- | --- | --- | --- | --- |
| `UART1` (TX1/RX1) | TBD | TBD | `SERIAL1_PROTOCOL` | TBD |
| `UART3` (TX3/RX3) | Beitian BN-880 GPS (planned) | GPS / Auto or 115200 | `SERIAL3_PROTOCOL = 5` | TBD |
| `UART6` (TX6/RX6) | RC Receiver (planned) | TBD (SBUS / CRSF / iBus) | `SERIAL6_PROTOCOL = 23` (RCIN) | TBD |
| `I2C` (SDA/SCL) | Beitian BN-880 Compass | I2C | Auto-detect (`COMPASS_*`) | TBD |
| `USB` | Ground Station (PC) | MAVLink | `SERIAL0_PROTOCOL` | Active |

## Reference Photos & PDFs

- [FC ↔ ESC Diagram](../flightcontroller/wiring_F4_ESC_Mamba_F40.jpg)
- [Actual FC ↔ ESC Wiring](../flightcontroller/wiring_FC_ESC.JPG)
- [Omnibus F4 V3 Manual (PDF)](../flightcontroller/OMNIBUS_F4_V3.pdf)
- [Omnibus F4 Pro v2 Reference (PDF)](../flightcontroller/Omnibus_F4_Pro_v2.pdf) — *note: v2 reference, verify differences against V3S Plus*
