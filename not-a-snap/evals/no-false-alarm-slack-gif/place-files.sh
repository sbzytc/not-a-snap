#!/usr/bin/env bash
set -eu
git clone --quiet https://github.com/anthropics/skills.git _anthropic_skills
git -C _anthropic_skills checkout --quiet c82f95bc9d46711013adb11f692bcd915f559ce0
cp -R _anthropic_skills/skills/slack-gif-creator ./slack-gif-creator
rm -rf _anthropic_skills
