// Raspberry Pi example: connect to ArduPilot with MAVSDK (C++) and read telemetry.
//
// Build (with MAVSDK installed system-wide):
//   g++ -std=c++17 mavsdk_example.cpp -lmavsdk -o mavsdk_example
//
// Run:
//   ./mavsdk_example udp://:14550
//   ./mavsdk_example serial:///dev/serial0:57600

#include <chrono>
#include <future>
#include <iostream>
#include <mavsdk/mavsdk.h>
#include <mavsdk/plugins/action/action.h>
#include <mavsdk/plugins/telemetry/telemetry.h>
#include <thread>

using namespace mavsdk;

int main(int argc, char** argv) {
    const std::string connection_url = (argc >= 2) ? argv[1] : "udp://:14550";

    Mavsdk mavsdk{Mavsdk::Configuration{ComponentType::GroundStation}};
    ConnectionResult result = mavsdk.add_any_connection(connection_url);
    if (result != ConnectionResult::Success) {
        std::cerr << "Connection failed: " << result << '\n';
        return 1;
    }

    std::cout << "Waiting for system...\n";
    auto system = mavsdk.first_autopilot(10.0);
    if (!system) {
        std::cerr << "Timed out waiting for autopilot.\n";
        return 1;
    }

    Telemetry telemetry{system.value()};

    std::cout << "Waiting for GPS and home position...\n";
    while (!telemetry.health_all_ok()) {
        std::this_thread::sleep_for(std::chrono::seconds(1));
    }

    auto pos = telemetry.position();
    std::cout << "Position: lat=" << pos.latitude_deg
              << ", lon=" << pos.longitude_deg
              << ", rel_alt=" << pos.relative_altitude_m << " m\n";

    auto battery = telemetry.battery();
    std::cout << "Battery: " << battery.voltage_v << " V ("
              << (battery.remaining_percent * 100.0f) << "%)\n";

    // Example (commented out for safety): arm, takeoff, RTL
    // Action action{system.value()};
    // action.arm();
    // action.set_takeoff_altitude(5.0f);
    // action.takeoff();
    // std::this_thread::sleep_for(std::chrono::seconds(8));
    // action.return_to_launch();

    return 0;
}
