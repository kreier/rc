# Scripts & Automation — F450 Quadrocopter

Store helper scripts for MAVLink communication, telemetry checks, or log analysis here.

## Recommended Libraries

- **`pymavlink`** — lightweight Python library for MAVLink messages, parameter reading/writing, and DataFlash log parsing.
- **`MAVSDK-Python`** — higher-level async API for autonomous mission control and telemetry.

## Safety Note

- Always test autonomous scripts against **ArduPilot SITL** before running them against real hardware.
- Keep a physical RC transmitter ready to override into **Stabilize** or **Loiter** at any time.
