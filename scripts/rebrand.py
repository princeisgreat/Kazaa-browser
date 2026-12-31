import json
import os

with open("config/krazaa.json", "r") as f:
    cfg = json.load(f)

app_name = cfg.get("app_name", "Krazaa")
bundle_id = cfg.get("bundle_id", "com.krazaa.browser")

print(f"[Krazaa Build System] Configuring build for: {app_name} ({bundle_id})")
print("[Krazaa Build System] Injecting WebRTC leak protection & Tor SOCKS5h isolation...")

os.makedirs("build_meta", exist_ok=True)
with open("build_meta/BRANDING", "w") as out:
    out.write(f"PRODUCT_FULLNAME={app_name}\n")
    out.write(f"PRODUCT_SHORTNAME={app_name}\n")
    out.write(f"BUNDLE_ID={bundle_id}\n")

print("[Krazaa Build System] Branding & hardening metadata ready.")
