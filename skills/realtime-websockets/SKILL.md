---
name: realtime-websockets
description: Build realtime features with reconnect, ordering, backpressure and clear presence state.
---

# Realtime Websockets

Build realtime features with reconnect, ordering, backpressure and clear presence state.

## Workflow

1. Authenticate the socket; authorise every room and message.
2. Handle reconnect with backoff, resync and missed-event recovery.
3. Bound message size and rate; slow clients must not block others.
4. Presence expires; never show ghost users as online.
5. Test two clients, refresh, offline and server restart paths.

## Output

Report the result, checks run and remaining limits.

## Avoid

- Skipping the checks above.
