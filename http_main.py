import http.server
import atexit
import http_data
def save():
    with open("data.py","w") as f:
        f.write(f"count={http_data.a_count}")
atexit.register(save)
def handle(handler):
    if handler.path=="/add":
        http_data.a_count+=1
        handler.send_response(302)
        handler.send_header("Location","/")
        handler.end_headers()
        return
    html=f"""<html><body><p>{'A' * http_data.a_count}</p><a href="/add">click to add A</a></body></html>"""
    handler.send_response(200)
    handler.send_header("Content-Type","text/html")
    handler.end_headers()
    handler.wfile.write(html.encode())
http.server.HTTPServer(("localhost",8080), type("Handler",(http.server.BaseHTTPRequestHandler,),{"do_GET":handle})).serve_forever()
