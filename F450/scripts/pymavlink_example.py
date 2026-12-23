#!/usr/bin/env python3
"""Raspberry Pi example: connect to ArduPilot with pymavlink and read telemetry.

Install:
    pip install pymavlink

Usage:
    # SITL (default):
    python3 pymavlink_example.py

    # Raspberry Pi UART:
    python3 pymavlink_example.py --connect serial:///dev/serial0:57600
    # (or pass /dev/serial0 with baud=57600)
"""

import argparse
from pymavlink import mavutil


def main() -> None:
    parser = argparse.ArgumentParser(description="F450 pymavlink telemetry example")
    parser.add_argument(
        "--connect",
        default="udp:127.0.0.1:14550",
        help="MAVLink connection string (e.g. /dev/serial0, /dev/ttyACM0, udp:127.0.0.1:14550)",
    )
    parser.add_argument("--baud", type=int, default=57600, help="Serial baud rate")
    args = parser.parse_args()

    print(f"Connecting to {args.connect} ...")
    master = mavutil.mavlink_connection(args.connect, baud=args.baud)

    print("Waiting for heartbeat...")
    master.wait_heartbeat()
    print(
        f"Heartbeat received (system {master.target_system}, component {master.target_component})"
    )

    # Read a few telemetry messages (read-only for safety)
    for _ in range(10):
        msg = master.recv_match(
            type=["ATTITUDE", "GLOBAL_POSITION_INT", "SYS_STATUS"],
            blocking=True,
            timeout=5,
        )
        if msg is None:
            print("Timed out waiting for telemetry.")
            break

        msg_type = msg.get_type()
        if msg_type == "GLOBAL_POSITION_INT":
            lat = msg.lat / 1e7
            lon = msg.lon / 1e7
            rel_alt = msg.relative_alt / 1000.0
            print(f"Position: lat={lat:.6f}, lon={lon:.6f}, rel_alt={rel_alt:.2f} m")
        elif msg_type == "SYS_STATUS":
            voltage = msg.voltage_battery / 1000.0
            print(f"Battery: {voltage:.2f} V ({msg.battery_remaining}%)")
        elif msg_type == "ATTITUDE":
            print(
                f"Attitude (rad): roll={msg.roll:.2f}, pitch={msg.pitch:.2f}, yaw={msg.yaw:.2f}"
            )

    # Example (commented out for safety): switch to GUIDED and arm
    # master.set_mode("GUIDED")
    # master.arducopter_arm()
    # master.motors_armed_wait()
    # master.mav.command_long_send(
    #     master.target_system,
    #     master.target_component,
    #     mavutil.mavlink.MAV_CMD_NAV_TAKEOFF,
    #     0, 0, 0, 0, 0, 0, 0, 5.0,  # target altitude 5 m
    # )


if __name__ == "__main__":
    main()
