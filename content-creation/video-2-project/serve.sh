# Builds the page and starts the small local server that the renderer reads from
cd "$(dirname "$0")"; mkdir -p out; python3 build.py
export PORT=${PORT:-8127}; node srv.js & SRV=$!; trap 'kill $SRV' EXIT; sleep .7
