import asyncio
from http import HTTPStatus
from websockets.asyncio.server import serve
from websockets.exceptions import ConnectionClosed

HTML = """<!DOCTYPE html>
<body>
<p id="a"></p>
<button onclick="ws.send('add')">click to add A</button>
<script>
let ws = new WebSocket('ws://' + location.host);
ws.onmessage = function(e) {
    document.getElementById('a').textContent = 'A'.repeat(parseInt(e.data));
};
</script>
</body>"""


def process_request(connection, request):
    if request.path == '/':
        if request.headers.get('Upgrade', '').lower() == 'websocket':
            return None
        response = connection.respond(HTTPStatus.OK, HTML)
        response.headers['Content-Type'] = 'text/html'
        return response


async def handler(websocket):
    a_count = 0
    try:
        await websocket.send(str(a_count))
        async for message in websocket:
            if message == 'add':
                a_count += 1
                await websocket.send(str(a_count))
    except ConnectionClosed:
        pass


async def main():
    async with serve(handler, 'localhost', 8080, process_request=process_request):
        await asyncio.Future()

asyncio.run(main())
