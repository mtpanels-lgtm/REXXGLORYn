"""Central India-region configuration for REXXGLORY.

This module contains public endpoint/configuration references only.
It does not spoof network identity, rotate IP addresses, bypass region controls,
or claim that any endpoint/version is currently supported by Garena.
"""
from copy import deepcopy

INDIA_REGION = "IND"
INDIA_LANGUAGE = "hi"
INDIA_CARRIER_LABELS = ("Airtel", "Jio", "Vodafone Idea", "BSNL")
INDIA_ENDPOINTS = {
    "guest_register": "https://100067.connect.garena.com/api/v2/oauth/guest:register",
    "guest_token": "https://100067.connect.garena.com/api/v2/oauth/guest/token:grant",
    "major_register": "https://loginbp.ppmainecoonghj.com/MajorRegister",
    "major_login": "https://loginbp.ppmainecoonghj.com/MajorLogin",
    "get_login_data": "https://client.ind.freefiremobile.com/GetLoginData",
    "download_cdn": "https://dl-tata.freefireind.in/live/ABHotUpdates/",
    "core_cdn": "https://core-tata.freefireind.in/live/ABHotUpdates/",
}
INDIA_REFERENCE_PROFILE = {
    "region": INDIA_REGION,
    "language": INDIA_LANGUAGE,
    "carrier": "airtel",
    "network": "WIFI",
    "reference_release": "OB55",
    "reference_game_version": "2.133.21",
    "reference_device": "Motorola Moto G96 5G",
    "cities": ("Mumbai", "Delhi", "Bengaluru", "Kolkata"),
}

def get_india_config():
    """Return a defensive copy so callers cannot mutate module constants."""
    return {
        "region": INDIA_REGION,
        "language": INDIA_LANGUAGE,
        "endpoints": deepcopy(INDIA_ENDPOINTS),
        "reference_profile": deepcopy(INDIA_REFERENCE_PROFILE),
        "carrier_options": list(INDIA_CARRIER_LABELS),
    }

def is_india_region(region):
    return str(region or "").strip().upper() in {"IND", "IN", "INDIA"}
