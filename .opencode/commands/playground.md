---
description: Start the Sloperator playground on a port
---

Start the Sloperator playground on port `$ARGUMENTS`, using `8080` when no port
argument is given.

Before starting anything, check the listeners below for an existing Sloperator
server. Confirm a candidate with `ps -p <pid> -o command=`; if one is already
serving `playground/server.py`, reuse it instead of starting another.

!`lsof -nP -iTCP -sTCP:LISTEN`

If no Sloperator server is listening, start `uv run playground/server.py <port>`
in the background, substituting `$ARGUMENTS` or `8080` for `<port>`. Report the
chosen port and URL.
