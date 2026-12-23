# Power & Battery — F450 Quadrocopter

## Specifications

| Item | Value |
| --- | --- |
| **Battery** | TBD (3S or 4S LiPo, capacity, C-rating) |
| **Main Connector** | XT60 (TBD) |
| **ESC Rating** | Diatone Mamba F40 — 40A continuous (4-in-1) |
| **Capacitor** | Low-ESR electrolytic on ESC battery pads (TBD µF / V) |

## Voltage & Current Sensor Calibration (ArduPilot)

| Parameter | Value | Notes |
| --- | --- | --- |
| `BATT_MONITOR` | TBD | Analog voltage/current on Omnibus F4 V3S Plus |
| `BATT_VOLT_MULT` | TBD | Calibrate against multimeter reading |
| `BATT_AMP_PERVLT` | TBD | Calibrate after hover test using charged mAh |
| `BATT_LOW_VOLT` | TBD | Set per cell count (e.g., ~3.5 V/cell under load) |
| `BATT_CRT_VOLT` | TBD | Critical failsafe voltage (e.g., ~3.3 V/cell) |

## Notes

- Verify FC ↔ ESC pin 7/8 swap (`CUR`/`GND` vs `NC`/`CUR`) before connecting power.
- Store LiPo batteries at storage voltage (~3.8 V/cell).
