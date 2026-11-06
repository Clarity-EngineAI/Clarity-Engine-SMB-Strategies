#!/bin/zsh
cd -- "${0:A:h}" || exit 1
if [[ -x /opt/homebrew/bin/node ]]; then
  /opt/homebrew/bin/node server.mjs
else
  node server.mjs
fi
