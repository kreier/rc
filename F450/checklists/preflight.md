# Checklists — F450 Quadrocopter

## 1. Bench Check (Props OFF)

- [ ] Visual inspection of all solder joints, heat shrink, and zip ties.
- [ ] Continuity check across battery pads (no short circuit).
- [ ] Verify FC ↔ ESC 8-pin JST SH cable (pins 7 & 8 swapped for `CUR`/`GND` vs `NC`/`CUR`).
- [ ] First power-up through a **smoke stopper**.
- [ ] Accel and compass calibration completed; HUD horizon & heading match reality.
- [ ] RC receiver bound, stick directions verified, flight mode switch mapped.
- [ ] Motor order (1–4) and spin direction match ArduCopter Quad X diagram.
- [ ] Radio failsafe tested (transmitter off triggers expected failsafe mode).
- [ ] GPS 3D fix verified outdoors with reasonable HDOP.

## 2. Pre-Flight Check (Every Session)

- [ ] Battery charged and securely strapped; balance lead tucked away.
- [ ] Propellers undamaged, tight, and mounted on the correct rotation direction.
- [ ] Frame arms, motor mounts, and FC stack firmly secured (no loose screws).
- [ ] Check compass/gyro health & battery voltage in GCS before arming.
- [ ] Verify Home position & GPS lock before autonomous/Loiter/RTL modes.
- [ ] Area clear of people, obstacles, and overhead lines.

## 3. Maiden Flight & Tuning

- [ ] Short hover test in **Stabilize** (check trim, vibrations, motor heat).
- [ ] Verify **AltHold** holds altitude smoothly.
- [ ] Test **Loiter** / **PosHold** (GPS + compass hold position without toilet-bowling).
- [ ] Test **RTL** from a short distance at safe altitude.
- [ ] Run **AutoTune** in calm wind (roll, pitch, yaw) and save updated `.param` backup in [config/](../config/README.md).
- [ ] Log battery voltage, hover current, and flight time in [logs/](../logs/README.md).
