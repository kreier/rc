# Autonomous Missions — F450 Quadrocopter

Store exported waypoint missions (`.waypoints` from Mission Planner or `.plan` from QGroundControl) in this folder.

## Running Predetermined Paths Without Lua Scripting

On **ArduPilot**, you do **not** need Lua scripting to fly predetermined routes. Missions are stored directly in the flight controller's onboard memory and executed autonomously in **`AUTO`** mode (even if the RC or telemetry link is lost).

| Format | Used By | Structure |
| --- | --- | --- |
| **`.waypoints`** | Mission Planner, ArduPilot | Plain-text tab-separated (`QGC WPL 110`) |
| **`.plan`** | QGroundControl | JSON (bundles mission + GeoFence + rally points) |

Common MAVLink mission commands include: `TAKEOFF`, `WAYPOINT`, `SPLINE_WAYPOINT`, `LOITER_TIME`, `DO_CHANGE_SPEED`, `DO_SET_SERVO`, `DO_JUMP` (simple loops), `RETURN_TO_LAUNCH`, and `LAND`.

For dynamic logic, conditionals, or custom sensors that a static mission cannot express, run an offboard program on a laptop or Raspberry Pi talking MAVLink — see [F450/scripts/README.md](../scripts/README.md).

## Example Mission

See [example_mission.waypoints](example_mission.waypoints) — a minimal `QGC WPL 110` sample (takeoff to 10 m → waypoint with 5 s hold → RTL).

```text
QGC WPL 110
0	1	0	16	0	0	0	0	13.756331	100.501762	0.0	1
1	0	3	22	0	0	0	0	0	0	10.0	1
2	0	3	16	5	0	0	0	13.756500	100.501900	10.0	1
3	0	3	20	0	0	0	0	0	0	0.0	1
```

> **Note:** Replace the example coordinates with your own flying field before uploading, and remove any comments (Mission Planner expects strict tab-separated columns).

## Best Practices

- Test every new mission in **ArduPilot SITL** first before uploading to the F450.
- Include clear notes on location, cruise altitude, RTL altitude, and GeoFence limits.
- Keep take-off/landing areas clear and verify Home altitude matches ground level.
