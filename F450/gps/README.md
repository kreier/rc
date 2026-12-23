# GPS & Compass — Beitian BN-880

## Specifications

| Item | Value |
| --- | --- |
| **Module** | Beitian BN-880 |
| **Interfaces** | UART (GPS TX/RX) + I2C (Compass SDA/SCL) |
| **Supply Voltage** | 5 V |
| **Mounting** | TBD (elevated mast away from PDB/ESC recommended) |

## Wiring Reminder

| BN-880 Pin | FC Pad | Notes |
| --- | --- | --- |
| `VCC` | `5V` | Regulated 5 V pad |
| `GND` | `GND` | Ground |
| `TX` | `RX` (assigned UART) | Cross TX ↔ RX |
| `RX` | `TX` (assigned UART) | Cross RX ↔ TX |
| `SDA` | `SDA` (I2C) | Compass data |
| `SCL` | `SCL` (I2C) | Compass clock |

## ArduPilot Checklist

- [ ] Set `SERIALx_PROTOCOL = 5` (GPS) on the chosen UART.
- [ ] Verify `COMPASS_ORIENT` matches physical mounting direction.
- [ ] Run compass calibration outdoors away from metal and power lines.
- [ ] Confirm 3D fix and healthy HDOP before testing Loiter / PosHold / RTL.
