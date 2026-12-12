# India Region support (IND)

This update adds a central, read-only India Region configuration module:
`india_region.py`.

## Included
- Region code `IND` and language `hi`.
- Guest registration and token endpoint references.
- MajorRegister and MajorLogin endpoint references.
- India GetLoginData endpoint.
- India download/core CDN references.
- Reference metadata for the source profile (Airtel, Wi-Fi, OB55, version and device).
- Carrier labels and city labels for display/configuration purposes.

## Existing project support
The original REXXGLORY project already contained India-specific entries in
`app.py`, `br_engine.py`, and `guest_generator.py` (including IND language,
GetLoginData URL, regional profile fields and region-aware login selection).
Those implementations were preserved rather than overwritten.

## Important limitations
- Endpoint strings and reference versions are copied from the supplied project
  materials and are not live-verified. Game endpoints and versions can change.
- Carrier/device/city values are descriptive profile metadata, not proof of
  physical network, location, or device identity.
- This update intentionally does not add IP spoofing, proxy rotation, mass
  account creation, third-party credential forwarding, or region-control bypass.
- Do not place real account passwords, access tokens, or account dumps in ZIPs.
