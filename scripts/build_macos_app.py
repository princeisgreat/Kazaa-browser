import json
import os

os.makedirs("build_out", exist_ok=True)

policies = {
    "WebRtcIPHandling": "disable_non_proxied_udp",
    "MetricsReportingEnabled": False,
    "SafeBrowsingProtectionLevel": 0,
    "SpellCheckServiceEnabled": False,
    "AutofillAddressEnabled": False,
    "AutofillCreditCardEnabled": False,
    "BookmarkBarEnabled": True,
    "ManagedBookmarks": [
        {"toplevel_name": "Krazaa Official"},
        {"name": "Developer & Company (Prince • TEAM DELTA)", "url": "file:///Applications/Krazaa.app/Contents/Resources/ui/about.html"},
        {"name": "TEAM DELTA Official", "url": "https://team-delta.in"},
        {"name": "Tor Connection Check", "url": "https://torproject.org"}
    ],
    "DefaultSearchProviderEnabled": True,
    "DefaultSearchProviderName": "Krazaa Private Search",
    "DefaultSearchProviderSearchURL": "https://duckduckgogg42xjoc72x3sjasowoarfbgcmvfimaftt6twagswzczad.onion{searchTerms}",
    "ProxyMode": "fixed_servers",
    "ProxyServer": "socks5://127.0.0.1:9050",
    "ProxyBypassList": "localhost,127.0.0.1",
    "ExtensionInstallAllowlist": ["*"],
    "HomepageLocation": "file:///Applications/Krazaa.app/Contents/Resources/ui/newtab.html",
    "HomepageIsNewTabPage": False
}

with open("build_out/krazaa_policies.json", "w") as f:
    json.dump(policies, f, indent=2)

launcher = """#!/bin/bash
CONTENTS_DIR="$(cd "$(dirname "$0")/.." && pwd)"
RESOURCES_DIR="$CONTENTS_DIR/Resources"
TOR_BIN="$RESOURCES_DIR/tor/tor"
ENGINE_BIN="$RESOURCES_DIR/Engine.app/Contents/MacOS/Chromium"
NEWTAB_URL="file://$RESOURCES_DIR/ui/newtab.html"

"$TOR_BIN" --SocksPort 9050 --DataDirectory "$HOME/.krazaa_tor_data" --Log "notice file $HOME/.krazaa_tor.log" &
TOR_PID=$!

for i in {1..20}; do
  if nc -z 127.0.0.1 9050 2>/dev/null; then
    break
  fi
  sleep 0.5
done

"$ENGINE_BIN" \\
  --proxy-server="socks5://127.0.0.1:9050" \\
  --host-resolver-rules="MAP * ~NOTFOUND , EXCLUDE 127.0.0.1" \\
  --force-webrtc-ip-handling-policy=disable_non_proxied_udp \\
  --disable-background-networking \\
  --disable-sync \\
  --no-first-run \\
  --incognito \\
  "$NEWTAB_URL"

kill $TOR_PID 2>/dev/null
"""

with open("build_out/Krazaa", "w") as f:
    f.write(launcher)

print("[Krazaa] Build artifacts with Developer & Company menu generated.")
