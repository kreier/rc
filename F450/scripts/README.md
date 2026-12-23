# Scripts & Automation — F450 Quadrocopter

Store helper scripts and companion-computer programs for MAVLink communication, telemetry checks, or log analysis here.

## Connecting a Raspberry Pi to the Flight Controller

On **ArduPilot**, configure the chosen serial port as MAVLink (`SERIALx_PROTOCOL = 2`, e.g., `SERIALx_BAUD = 57` for 57600 or `921` for 921600):

| Connection Type | Typical Address |
| --- | --- |
| **Pi UART (GPIO TX/RX)** | `/dev/serial0` or `/dev/ttyAMA0` (cross TX ↔ RX, share GND; disable serial console in `raspi-config`) |
| **USB Cable** | `/dev/ttyACM0` |
| **ArduPilot SITL (local testing)** | `udp:127.0.0.1:14550` / `udp://:14550` |

> **Omnibus F4 V3S Plus note:** Check which UARTs remain free after wiring the BN-880 GPS and RC receiver before planning a wired companion computer.

## Raspberry Pi Code Examples

| File | Stack | Support Status |
| --- | --- | --- |
| [pymavlink_example.py](pymavlink_example.py) | Python + `pymavlink` | Official, lightweight — great starting point on Pi |
| [mavsdk_example.py](mavsdk_example.py) | Python + `MAVSDK-Python` | Official high-level async API |
| [mavsdk_example.cpp](mavsdk_example.cpp) | C++ + `MAVSDK` | Official core library (best performance) |
| [mavsdk_example.rs](mavsdk_example.rs) | Rust + `mavlink` (`rust-mavlink`) | Native Rust MAVLink (`MAVSDK-Rust` is a PoC gRPC wrapper) |
| [mavsdk_example.js](mavsdk_example.js) | JavaScript / Node.js + `node-mavlink` | No official MAVSDK npm package (`MAVSDK-JavaScript` is archived) |

> **Note on Rust & JS:** `mavlink/MAVSDK-Rust` is categorized as a community proof-of-concept gRPC wrapper, and `mavlink/MAVSDK-JavaScript` is archived. For production Rust or Node.js on a Raspberry Pi, native MAVLink crates/packages (`rust-mavlink`, `node-mavlink`) are usually simpler and more reliable; if you need the full high-level MAVSDK API, use **Python** or **C++**.

## Safety Note

- Always test autonomous scripts against **ArduPilot SITL** before running them against real hardware.
- Keep a physical RC transmitter ready to override into **Stabilize** or **Loiter** at any time.
- The example scripts default to **read-only telemetry** (heartbeat / position / battery) with arm/takeoff steps omitted or commented out for safety.
