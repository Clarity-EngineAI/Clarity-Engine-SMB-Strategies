#!/bin/zsh
# Start the private interview test. Nothing is installed and no key is saved.
test_dir=${0:A:h}
internal_dir=${test_dir}/../../Internal/Interview_Test
internal_dir=${internal_dir:A}
node_command=/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node
if [[ ! -x "$node_command" ]]; then
  node_command=$(command -v node)
fi
if [[ -z "$node_command" ]]; then
  print 'Node.js is needed to run the audio test. The standalone typed form still works.'
  read 'reply?Press Return to close.'
  exit 1
fi
print 'Clarity Engine · Short interview test'
print 'Typing and client review work without an AI connection.'
print 'Audio processing sends the recording to OpenAI and uses your paid API account.'
read 'audio_choice?Enable audio for this test? [y/N] '
if [[ "$audio_choice" == [yY] ]]; then
  if [[ -z "$OPENAI_API_KEY" ]]; then
    read -rs 'OPENAI_API_KEY?OpenAI API key (hidden; not saved): '
    print
  fi
  if [[ -z "$OPENAI_API_KEY" ]]; then
    print 'No key entered. Starting with audio disconnected.'
    export CE_AUDIO_ENABLED=0
  else
    export OPENAI_API_KEY
    export CE_AUDIO_ENABLED=1
  fi
else
  export CE_AUDIO_ENABLED=0
fi
print 'Open http://127.0.0.1:4318 in your browser. Keep this window open during the test.'
print 'Press Control+C here when finished.'
"$node_command" --openssl-config="$internal_dir/openssl.cnf" "$internal_dir/server.mjs"
if [[ $? -ne 0 ]]; then
  read 'reply?The test stopped. Press Return to close.'
fi
