#!/usr/bin/env bash
# Installs the auto-watch service to start at login.
echo "disabled"; exit 1
DIR="$(cd "$(dirname "$0")" && pwd)"
if [[ "$OSTYPE" == darwin* ]]; then
  cat > ~/Library/LaunchAgents/com.meetingnotespro.watcher.plist <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<plist version="1.0"><dict>
<key>Label</key><string>com.meetingnotespro.watcher</string>
<key>ProgramArguments</key><array><string>python3</string><string>$DIR/watcher.py</string></array>
<key>RunAtLoad</key><true/><key>KeepAlive</key><true/>
</dict></plist>
PLIST
  launchctl load ~/Library/LaunchAgents/com.meetingnotespro.watcher.plist
else
  mkdir -p ~/.config/systemd/user
  printf "[Service]\nExecStart=python3 %s/watcher.py\nRestart=always\n[Install]\nWantedBy=default.target\n" "$DIR" > ~/.config/systemd/user/meetingnotespro.service
  systemctl --user enable --now meetingnotespro.service
fi
