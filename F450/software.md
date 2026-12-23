# Software Stack & Firmware

Recommended software for the **Omnibus F4 V3S Plus (`STM32F405RGT6`)** + **Diatone Mamba F40 (BLHeli_S)** + **Beitian BN-880** build.

## 1. Flight Controller Firmware (Status as of Late 2026)

| Firmware | Fit for This Build | Notes |
| --- | --- | --- |
| **ArduPilot (ArduCopter 4.5 / 4.6)** | **Primary / Best fit** | Best autonomous stack (Loiter, PosHold, RTL, Waypoint Missions, AutoTune, DataFlash logs). Because `STM32F405` has **1 MB flash**, standard `omnibusf4pro` binaries now strip secondary features (e.g., no Lua scripting, trimmed optional drivers). Use the **ArduPilot Custom Firmware Build Server** (`https://custom.ardupilot.org`) if you need to select specific features to fit. Keep logging overhead modest and double-check DShot/timer settings when upgrading from older configs. |
| **INAV (8 / 9)** | Strong lighter alternative | `OMNIBUSF4V3` (`STM32F405`) remains supported (unlike smaller F411 boards, which were dropped in INAV 8). Adds Geozones, flexible motor/servo allocation, GPS auto-presets, auto-backup/migration in Configurator 9.x, and drag-and-drop `.kml`/`.geojson`/`.gpx` mission files. The **BN-880 (M8)** is still supported (INAV 9 expects 10 Hz GPS updates). Use **Full Chip Erase** when jumping major versions and avoid pasting old `diff all` dumps directly. |
| **Betaflight (2026.x)** | Bench testing only | Uses target `OMNIBUSF4SD` (per [flightcontroller/README.md](flightcontroller/README.md)). Modern 2026.6 / 2026.12 releases use cloud builds to fit 1 MB flash, with a rebuilt Configurator UI, in-app Blackbox viewer, per-feature serial ports, and improved GPS Rescue. Still mainly useful for initial motor/ESC/RX verification before flashing ArduPilot or INAV. |

> **Upgrade path note:** If you later want Lua scripting, heavier telemetry, or more peripherals under ArduPilot, migrating to an **STM32F7 / H7** flight controller (2 MB flash) removes the 1 MB F405 ceiling.

## 2. Ground Control Station (GCS) & Configurators

- **Mission Planner** (Windows; best overall for ArduPilot)
  - Full parameter editor, firmware flashing, accel/compass/ESC calibration, GeoFence, waypoint mission planning, and DataFlash log analysis.
- **QGroundControl** (Linux / macOS / Windows)
  - Clean cross-platform alternative for ArduPilot setup, telemetry, and mission planning.
- **INAV Configurator 9.x** / **Betaflight Configurator**
  - Use the matching configurator for INAV or Betaflight checks, cloud builds, CLI access, and ESC passthrough.

## 3. ESC Firmware & Configuration

- **ESC Configurator** (`https://esc-configurator.com`, web-based via WebSerial in Chrome/Edge)
  - Standard tool for the **Diatone Mamba F40** (BLHeli_S) over FC passthrough: reverse motor directions, check firmware version, adjust startup power, and set PWM frequency (24/48/96 kHz).
- **Bluejay (v0.21+)**
  - Recommended open-source replacement firmware for BLHeli_S ESCs; adds **bidirectional DShot / RPM filtering** and improved motor stall protection. Avoid older `0.20.0` releases due to stall-detection bugs.

## 4. RC Link Note

- If you have not finalized an RC receiver yet, **ExpressLRS (ELRS)** is the standard open-source choice: low latency, long range, inexpensive, and works natively with ArduPilot, INAV, and Betaflight over CRSF on a single UART.

## 5. Simulation & Programming

- **ArduPilot SITL (Software In The Loop)**
  - Simulate the F450 missions and scripts safely on your computer before flying hardware.
- **pymavlink** or **MAVSDK-Python**
  - Communicate with ArduCopter over MAVLink (USB or telemetry radio) for scripted checks, telemetry logging, or autonomous commands.

## 6. Documentation & Diagrams

- **draw.io (diagrams.net)** or **KiCad**
  - Save editable source files (`.drawio` / `.svg`) inside `F450/wiring/` alongside exported images.
- **GitHub Pages (Jekyll)**
  - Already configured in [.github/workflows/pages.yml](../.github/workflows/pages.yml).
