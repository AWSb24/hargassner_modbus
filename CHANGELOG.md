# Changelog

All notable changes to this project are documented here. The format is based on
[Keep a Changelog](https://keepachangelog.com/), and this project adheres to
[Semantic Versioning](https://semver.org/).

## [0.3.0] - 2026-11-22

### Added
- **Tiered polling.** Measured values (`DAQ-ANA`/`DAQ-DIG`: temperatures, power,
  fuel level, states) are polled at the regular interval; settings (set points,
  modes, heating curves, schedules, component presence) are re-read only at a
  separate, slower interval (option "Polling interval for settings", default
  10 min) and keep their last value in between. With the Automatic preset this
  roughly halves the length of a regular poll (~27 s instead of ~50 s for ~500
  registers), so measured values refresh more often while the controller is
  queried less.
- A written setting is re-read in every poll until the controller has had time
  to apply it, so changes made from Home Assistant still show up promptly.

### Changed
- Default polling interval for measured values raised from 30 s to 60 s.
  Installations that have saved an interval in the options keep it.

## [0.2.1] - 2026-09-10

### Fixed
- **Counters went negative above 3276.7 (e.g. "Lagerstand Brennstoff").** Every
  DAQ-ANA register was decoded as a signed 16-bit word, so a value whose raw
  word passes 32767 wrapped into the negative range — at the ×10 scale that is
  a fuel store above 3276.7 kg. Quantities that cannot be negative but can
  exceed that range (kg, kWh, l, h, Min — 53 registers) are now read as
  unsigned, raising their ceiling to 6553.5. Temperatures keep signed decoding.
- **Connection losses were misclassified as data errors.** pymodbus reports a
  broken transport as a returned error object rather than an exception, so a
  dead socket was kept and reused for every following register. Transport
  failures are now told apart from real device exception responses.
- **Leaked Modbus clients.** A client that hit an error was dereferenced but
  never closed, leaving its background reconnect loop running. Those loops
  accumulated and competed for the few TCP sessions the controller offers,
  causing a permanent "Failed to connect / Repeating…" storm. Clients are now
  closed explicitly, and pymodbus' own auto-reconnect is disabled
  (`reconnect_delay=0`) since the hub reconnects itself.
- **A failed poll could outlast the scan interval.** Request timeout and retries
  are now bounded, and a poll aborts after several consecutive connection
  errors instead of running into the timeout once per register. Component
  presence (gate state) is retained across such an aborted poll, so entities
  are no longer torn down by a temporary network outage.

## [0.2.0] - 2026-07-02

### Added
- Options: **configurable pause between individual Modbus reads** (request delay,
  0–1000 ms; 0 = back-to-back as before) to relieve sensitive controllers.

## [0.1.0] - 2026-07-01

Initial release.

### Added
- Modbus TCP integration for Hargassner pellet/wood heating systems.
- Full register map (1400+ registers) as sensors, binary sensors, selects and
  numbers, generated from the curated `MODBUS-Parameter-erweitert.csv`.
- **Component auto-detection** via master ("Nicht vorhanden"/"Vorhanden") registers:
  absent components are hidden and skipped entirely during polling (gate logic +
  read-skip).
- **Config-flow presets**: Automatisch, Basis, Komplett, Benutzerdefiniert
  (with category and per-entity selection).
- **Writable controls** limited to OEM write function codes (FC6): heating-circuit
  modes, Programmwahlschalter, buffer/boiler "Ladung starten".
- **Heating schedules** (Tages-/Wochenuhr) decoded read-only, writable via the
  `hargassner_modbus.set_schedule` service (FC16).
- Correct DAQ-ANA ×10 scaling, verified Float/Int32 high-word-first decoding,
  German enum labels, synonym/address/gate exposed as entity attributes.
- Delayed refresh after writes so new values appear quickly.
- Floorplan dashboard (under `dashboards/`) that adapts to the installation.

[0.3.0]: https://github.com/AWSb24/hargassner_modbus/releases/tag/v0.3.0
[0.2.1]: https://github.com/AWSb24/hargassner_modbus/releases/tag/v0.2.1
[0.2.0]: https://github.com/AWSb24/hargassner_modbus/releases/tag/v0.2.0
[0.1.0]: https://github.com/AWSb24/hargassner_modbus/releases/tag/v0.1.0
