# F450 Quadrocopter

Documentation hub for the DIY F450 quadrocopter build targeting autonomous flight with **ArduPilot**.

## Current Build Snapshot

| Item | Component / Status |
| --- | --- |
| **Frame** | F450 Quadrocopter |
| **Flight Controller** | Omnibus F4 V3S Plus (LANRC clone, `STM32F405RGT6`) |
| **4-in-1 ESC** | Diatone Mamba F40 40A DShot600 |
| **Motors** | 2216 1100 kV (×4) |
| **GPS / Compass** | Beitian BN-880 |
| **Primary Firmware** | ArduPilot (ArduCopter) — planned |
| **Status** | Build & documentation in progress |

## Documentation Index

### Hardware & Build
- [Bill of Materials (BOM)](BOM.md)
- [Wiring & Pinout Tables](wiring/README.md)
- [Flight Controller (`Omnibus F4 V3S Plus`)](flightcontroller/README.md)
- [ESC (`Mamba F40`)](ESC/README.md)
- [Motors & Propellers](motors/README.md)
- [GPS / Compass (`Beitian BN-880`)](gps/README.md)
- [Radio Receiver & Telemetry](radio/README.md)
- [Power & Battery](power/README.md)

### Software, Config & Operations
- [Software Stack & Firmware](software.md)
- [Configuration Backups](config/README.md)
- [Pre-Flight & Maiden Checklists](checklists/preflight.md)
- [Build & Flight Logs](logs/README.md)
- [Autonomous Missions](missions/README.md)
- [Scripts & Automation](scripts/README.md)

## Notes on GitHub Pages

This repository deploys via GitHub Pages (Jekyll) using [.github/workflows/pages.yml](../.github/workflows/pages.yml). Keep Markdown links relative so they work both on GitHub and on the published site.
