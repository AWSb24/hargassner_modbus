"""Constants for the Hargassner Modbus integration."""
from __future__ import annotations

DOMAIN = "hargassner_modbus"

CONF_HOST = "host"
CONF_PORT = "port"
CONF_SLAVE = "slave"
CONF_SCAN_INTERVAL = "scan_interval"
CONF_ENABLED_CATEGORIES = "enabled_categories"
CONF_EXCLUDED_KEYS = "excluded_keys"
CONF_CUSTOMIZE_ENTITIES = "customize_entities"
CONF_PRESET = "preset"
CONF_GATE_FILTER = "gate_filter"
CONF_REQUEST_DELAY = "request_delay"  # milliseconds between single Modbus reads
CONF_PARAM_INTERVAL = "param_interval"  # minutes between reads of setting registers

# Config-flow presets (step 2).
PRESET_AUTO = "auto"          # all categories, only installed components (gate-filtered)
PRESET_BASIS = "basis"        # core only
PRESET_FULL = "full"          # everything, incl. not-installed (no gate filter)
PRESET_CUSTOM = "custom"      # pick categories / entities manually
PRESETS = [PRESET_AUTO, PRESET_BASIS, PRESET_FULL, PRESET_CUSTOM]

DEFAULT_PORT = 502
DEFAULT_SLAVE = 1
DEFAULT_SCAN_INTERVAL = 60  # seconds; polling of measured (live) values
DEFAULT_PARAM_INTERVAL = 10  # minutes; polling of setting registers
DEFAULT_REQUEST_DELAY = 0  # milliseconds between single reads (0 = back-to-back)
WRITE_REFRESH_DELAY = 10  # seconds; re-read after a write so the new state shows quickly

# Transport tuning. The controller accepts only a few concurrent TCP sessions,
# so pymodbus' own background auto-reconnect is disabled (reconnect_delay=0) and
# reconnecting is done explicitly by the hub. With one request per register a
# high retry count would stretch a single poll far beyond the scan interval.
MODBUS_TIMEOUT = 3.0  # seconds per request
MODBUS_RETRIES = 1    # pymodbus-internal retries per request
# Abort the remaining reads of a poll after this many consecutive connection
# errors, instead of running into the timeout once per register.
MAX_CONSECUTIVE_CONN_ERRORS = 5

PLATFORMS = ["sensor", "binary_sensor", "select", "number"]

# Register types the controller updates on its own (measured process values and
# states). Everything else is a setting that only changes when someone edits it
# on the display or via a write, so it is polled at the slower parameter interval.
LIVE_TYPES = frozenset({"DAQ-ANA", "DAQ-DIG"})

# FLOAT / INT32 word order. The Hargassner manual does not state endianness;
# assumed high word first (big-endian word order). Flip to False after a live
# read if 32-bit values look wrong. See memory float-word-order-unverified.
WORD_ORDER_BIG = True

# Modbus function codes
FC_READ_HOLDING = 3
FC_WRITE_SINGLE = 6

# Core categories for the "Basis" preset (and the default pre-selection in the
# custom step). Other categories are added per preset or by the user.
BASIS_CATEGORIES: set[str] = {
    "kessel",
    "zentralpuffer",
    "witterung",
}
