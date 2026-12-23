# Radio Receiver & Telemetry — F450 Quadrocopter

## Hardware

| Item | Model / Spec | Protocol | Notes |
| --- | --- | --- | --- |
| **RC Receiver** | TBD | TBD (ELRS / CRSF / SBUS / iBus) | Fill in after selecting RX |
| **Transmitter** | TBD | TBD | OpenTX / EdgeTX model backup optional |
| **Telemetry Radio** | TBD (optional) | MAVLink | e.g., 433 / 915 MHz SiK radio |

## Channel Mapping (Template)

| Channel | Function | Notes |
| :---: | --- | --- |
| CH1 | Roll | Verify direction in GCS |
| CH2 | Pitch | Verify direction in GCS |
| CH3 | Throttle | Verify direction in GCS |
| CH4 | Yaw | Verify direction in GCS |
| CH5 | Flight Modes | e.g., Stabilize / AltHold / Loiter / RTL |
| CH6–CH8 | Aux / Arm / AutoTune | TBD |

## Failsafe

- [ ] Document radio failsafe behavior (e.g., ArduCopter `FS_THR_ENABLE` → RTL or Land).
- [ ] Bench test failsafe **with propellers removed**.
