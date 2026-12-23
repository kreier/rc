# Configuration Backups — F450 Quadrocopter

Store versioned backups of flight controller and ESC configurations in this folder.

## Suggested File Naming

- **ArduPilot parameters:** `arducopter_f450_YYYY-MM-DD.param`  
  Export via Mission Planner (*Config → Full Parameter List → Save to File*) or QGroundControl.
- **Betaflight CLI dump (if used for bench testing):** `betaflight_diff_all_YYYY-MM-DD.txt`  
  Export via CLI command `diff all`.
- **ESC settings:** `esc_mamba_f40_YYYY-MM-DD.md` or screenshot  
  Capture motor direction, firmware version (BLHeli_S / Bluejay), startup power, and PWM frequency.

## Key ArduPilot Parameters to Document

| Parameter | Value | Reason |
| --- | --- | --- |
| `FRAME_CLASS` | `1` (Quad) | F450 quadcopter frame |
| `FRAME_TYPE` | `1` (X) | Standard Quad X layout |
| `MOT_PWM_TYPE` | TBD | e.g., DShot600 (`6`) if supported on your target/ESC |
| `COMPASS_ORIENT` | TBD | Must match BN-880 physical orientation |
| `BATT_VOLT_MULT` | TBD | Calibrated voltage scale |
| `BATT_AMP_PERVLT` | TBD | Calibrated current scale |
