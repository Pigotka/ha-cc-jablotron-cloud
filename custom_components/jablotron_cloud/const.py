"""Constants for Jablotron Cloud integration."""

from homeassistant.components.alarm_control_panel import AlarmControlPanelState
from homeassistant.components.climate import HVACMode
from homeassistant.const import Platform

# Integration constants
ALARM_EVENT_TYPE = "ALARM"
CONF_CLOUD = "cloud"
DEFAULT_CLOUD = "jablotron"
DOMAIN = "jablotron_cloud"
UNSUPPORTED_SERVICES = ["FUTURA2", "AMBIENTA", "VOLTA", "LOGBOOK"]
PLATFORMS: list[Platform] = [
    Platform.ALARM_CONTROL_PANEL,
    Platform.BINARY_SENSOR,
    Platform.CLIMATE,
    Platform.SENSOR,
    Platform.SWITCH,
]

# Apps whose accounts live on the Jablotron Cloud API, as (vendor id, client version). Partners sell Jablotron
# systems under their own brand with their own app, and such an account can only log in as that app.
CLOUDS: dict[str, tuple[str, str]] = {
    "indexa": ("INDEXA:System9000", "OEMJ-PUB-IOS-8.9.0.4444"),
    DEFAULT_CLOUD: ("JABLOTRON:Jablotron", "MYJ-PUB-ANDROID-15"),
}

# Jablotron states as Home Assistant states
SECTION_STATE_AS_ALARM_STATE = {
    "ARM": AlarmControlPanelState.ARMED_AWAY,
    "PARTIAL_ARM": AlarmControlPanelState.ARMED_HOME,
    "DISARM": AlarmControlPanelState.DISARMED,
}

PG_STATE_AS_BINARY_STATE = {"ON": True, "OFF": False}

# Jablotron Cloud often answers a thermo device change with 502 Bad Gateway and applies it 20-50 seconds
# later, so jablotronpy polls the device to confirm the change instead of failing straight away.
THERMO_CONFIRM_INTERVAL = 5
THERMO_CONFIRM_TIMEOUT = 45

# Jablotron thermo device heating modes as HVAC modes
THERMO_STATE_TO_HVAC_MODE = {
    "OFF": HVACMode.OFF,
    "STAND_BY": HVACMode.OFF,
    "MANUAL": HVACMode.HEAT,
    "MANUAL_TEMP": HVACMode.HEAT,
    "SCHEDULED": HVACMode.AUTO,
    "ON": HVACMode.HEAT,
}

HVAC_MODE_TO_THERMO_STATE = {
    HVACMode.OFF: "OFF",
    HVACMode.HEAT: "MANUAL",
    HVACMode.AUTO: "SCHEDULED",
}
