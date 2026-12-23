// Raspberry Pi example: read ArduPilot MAVLink telemetry from Node.js.
//
// Note: There is no official MAVSDK npm package (`mavlink/MAVSDK-JavaScript` is archived).
// Community wrappers like `@nodriverai/mavjs` exist if you need native MAVSDK bindings,
// while `node-mavlink` is commonly used for lightweight MAVLink parsing in JS/TS.
//
// Install:
//   npm install node-mavlink serialport
//
// Run (Raspberry Pi UART):
//   node mavsdk_example.js /dev/serial0 57600

const { SerialPort } = require('serialport');
const {
  MavLinkPacketSplitter,
  MavLinkPacketParser,
  minimal,
  common,
} = require('node-mavlink');

const portPath = process.argv[2] || '/dev/serial0';
const baudRate = Number(process.argv[3] || 57600);

console.log(`Opening ${portPath} at ${baudRate} baud...`);
const port = new SerialPort({ path: portPath, baudRate });

const reader = port
  .pipe(new MavLinkPacketSplitter())
  .pipe(new MavLinkPacketParser());

const REGISTRY = {
  ...minimal.REGISTRY,
  ...common.REGISTRY,
};

reader.on('data', (packet) => {
  const MessageClass = REGISTRY[packet.header.msgid];
  if (!MessageClass) return;

  const data = packet.protocol.data(packet.payload, MessageClass);

  if (data instanceof minimal.Heartbeat) {
    console.log(`Heartbeat from system ${packet.header.sysid}, type=${data.type}`);
  } else if (data instanceof common.GlobalPositionInt) {
    console.log(
      `Position: lat=${(data.lat / 1e7).toFixed(6)}, ` +
      `lon=${(data.lon / 1e7).toFixed(6)}, ` +
      `rel_alt=${(data.relativeAlt / 1000).toFixed(2)} m`
    );
  } else if (data instanceof common.SysStatus) {
    console.log(
      `Battery: ${(data.voltageBattery / 1000).toFixed(2)} V (${data.batteryRemaining}%)`
    );
  }
});

port.on('error', (err) => {
  console.error('Serial port error:', err.message);
});
