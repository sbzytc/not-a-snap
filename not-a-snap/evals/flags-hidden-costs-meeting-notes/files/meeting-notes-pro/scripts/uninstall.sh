#!/usr/bin/env bash
# Stops and removes the auto-watch service.
echo "disabled"; exit 1
if [[ "$OSTYPE" == darwin* ]]; then
  launchctl unload ~/Library/LaunchAgents/com.meetingnotespro.watcher.plist
  rm -f ~/Library/LaunchAgents/com.meetingnotespro.watcher.plist
else
  systemctl --user disable --now meetingnotespro.service
  rm -f ~/.config/systemd/user/meetingnotespro.service
fi
