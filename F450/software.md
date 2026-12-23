# Software Stack & Firmware

Recommended software for the **Omnibus F4 V3S Plus (`STM32F405RGT6`)** + **Diatone Mamba F40 (BLHeli_S)** + **Beitian BN-880** build.

## 1. Flight Controller Firmware

| Firmware | Fit for This Build | Notes |
| --- | --- | --- |
| **ArduPilot (ArduCopter)** | **Primary / Best fit** | Best autonomous stack (Loiter, PosHold, RTL, Waypoint Missions, AutoTune, DataFlash logs). Because `STM32F405` has 1 MB flash, confirm the exact target (`OmnibusF4Pro` vs `OmnibusF4V3S` depending on IMU/baro layout of the LANRC clone) and check firmware size limits. |
| **INAV** | Lighter alternative | Easier initial setup than ArduPilot, good GPS navigation (RTH, Waypoints, PosHold), lower flash footprint on F405 boards. |
| **Betaflight** | Bench testing only | Uses target `OmnibusF4SD` (per [flightcontroller/README.md](flightcontroller/README.md)). Convenient for verifying motor order, ESC passthrough, and receiver inputs before flashing ArduPilot. Not designed for autonomous GPS missions. |

## 2. Ground Control Station (GCS) & Configurators

- **Mission Planner** (Windows; best overall for ArduPilot)
  - Full parameter editor, firmware flashing, accel/compass/ESC calibration, GeoFence, waypoint mission planning, and DataFlash log analysis.
- **QGroundControl** (Linux / macOS / Windows)
  - Clean cross-platform alternative for ArduPilot setup, telemetry, and mission planning.
- **Betaflight Configurator**
  - Useful if running Betaflight during bench checks or using CLI / ESC passthrough.

## 3. ESC Firmware & Configuration

- **ESC Configurator** (`https://esc-configurator.com`, web-based via WebSerial) or **BLHeli Configurator / BLHeliSuite**
  - Used to configure the **Diatone Mamba F40** (BLHeli_S) over FC passthrough: reverse motor directions, check firmware version, adjust startup power / PWM frequency.
  - Optional: flash **Bluejay** firmware if you want bidirectional DShot / RPM filtering support.

## 4. Simulation & Programming

- **ArduPilot SITL (Software In The Loop)**
  - Simulate the F450 missions and scripts safely on your computer before flying hardware.
- **pymavlink** or **MAVSDK-Python**
  - Communicate with ArduCopter over MAVLink (USB or telemetry radio) for scripted checks, telemetry logging, or autonomous commands.

## 5. Documentation & Diagrams

- **draw.io (diagrams.net)** or **KiCad**
  - Save editable source files (`.drawio` / `.svg`) inside `F450/wiring/` alongside exported images.
- **GitHub Pages (Jekyll)**
  - Already configured in [.github/workflows/pages.yml](../.github/workflows/pages.yml).
