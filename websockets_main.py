import asyncio
import http
import websockets.asyncio.server
import websockets.exceptions
def process_request(connection, request):
    if request.path == '/':
        if request.headers.get('Upgrade', '').lower() == 'websocket':
            return None
        response = connection.respond(http.HTTPStatus.OK, """<!DOCTYPE html><body><p id="a"></p><button onclick="ws.send('add')">click to add A</button><script>let ws = new WebSocket('ws://' + location.host);ws.onmessage = function(e) {document.getElementById('a').textContent = 'A'.repeat(parseInt(e.data));};</script></body>""")
        response.headers['Content-Type'] = 'text/html'
        return response
    if request.headers.get('Upgrade', '').lower() == 'websocket':
        return None
async def handler(websocket):
    a_count = 0
    async for message in websocket:
        if message == 'add':
            a_count += 1
            await websocket.send(str(a_count))
async def main():
    async with websockets.asyncio.server.serve(handler, 'localhost', 8080, process_request=process_request) as server:
      await server.serve_forever()
asyncio.run(main())
