#!/usr/bin/env python3
"""Raspberry Pi example: connect to ArduPilot with MAVSDK-Python and read telemetry.

Install:
    pip install mavsdk

Connection strings:
    - ArduPilot SITL:      udp://:14550
    - Raspberry Pi UART:   serial:///dev/serial0:57600
    - USB cable:           serial:///dev/ttyACM0:115200
"""

import asyncio
from mavsdk import System

CONNECTION_STRING = "udp://:14550"


async def main() -> None:
    drone = System()
    print(f"Connecting to {CONNECTION_STRING} ...")
    await drone.connect(system_address=CONNECTION_STRING)

    print("Waiting for drone to connect...")
    async for state in drone.core.connection_state():
        if state.is_connected:
            print("Drone connected!")
            break

    print("Waiting for GPS and home position...")
    async for health in drone.telemetry.health():
        if health.is_global_position_ok and health.is_home_position_ok:
            print("Global position & home estimate OK.")
            break

    # Print one position and battery reading (read-only for safety)
    async for pos in drone.telemetry.position():
        print(
            f"Position: lat={pos.latitude_deg:.6f}, "
            f"lon={pos.longitude_deg:.6f}, "
            f"rel_alt={pos.relative_altitude_m:.2f} m"
        )
        break

    async for battery in drone.telemetry.battery():
        print(f"Battery: {battery.voltage_v:.2f} V ({battery.remaining_percent * 100:.0f}%)")
        break

    # Example (commented out for safety): arm, takeoff, wait, RTL
    # await drone.action.arm()
    # await drone.action.set_takeoff_altitude(5.0)
    # await drone.action.takeoff()
    # await asyncio.sleep(8)
    # await drone.action.return_to_launch()


if __name__ == "__main__":
    asyncio.run(main())
