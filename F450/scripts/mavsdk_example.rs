// Raspberry Pi example: connect to ArduPilot from Rust using native `rust-mavlink`.
//
// Note: The official `mavlink/MAVSDK-Rust` repository is a proof-of-concept gRPC wrapper
// around `mavsdk_server`. For standalone Rust on a Raspberry Pi, the native `mavlink` crate
// is simpler and does not require running `mavsdk_server`.
//
// Cargo.toml dependency:
//   [dependencies]
//   mavlink = { version = "0.13", features = ["ardupilotmega", "direct-serial"] }
//
// Usage:
//   cargo run -- udpin:0.0.0.0:14550
//   cargo run -- serial:/dev/serial0:57600

use mavlink::ardupilotmega::MavMessage;
use std::env;

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let address = env::args()
        .nth(1)
        .unwrap_or_else(|| "udpin:0.0.0.0:14550".to_string());

    println!("Connecting to {address} ...");
    let vehicle = mavlink::connect::<MavMessage>(&address)?;

    println!("Waiting for MAVLink messages (press Ctrl+C to stop)...");
    for _ in 0..15 {
        let (header, msg) = vehicle.recv()?;
        match msg {
            MavMessage::HEARTBEAT(hb) => {
                println!(
                    "Heartbeat from sys={} comp={} mode={:?}",
                    header.system_id, header.component_id, hb.mavtype
                );
            }
            MavMessage::GLOBAL_POSITION_INT(pos) => {
                println!(
                    "Position: lat={:.6}, lon={:.6}, rel_alt={:.2} m",
                    pos.lat as f64 / 1e7,
                    pos.lon as f64 / 1e7,
                    pos.relative_alt as f64 / 1000.0
                );
            }
            MavMessage::SYS_STATUS(sys) => {
                println!(
                    "Battery: {:.2} V ({}%)",
                    sys.voltage_battery as f64 / 1000.0,
                    sys.battery_remaining
                );
            }
            _ => {}
        }
    }

    Ok(())
}
