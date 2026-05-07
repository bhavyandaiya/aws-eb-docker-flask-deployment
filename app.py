from flask import Flask
import random

app = Flask(__name__)

gifs =[
    "https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExZXg5bTlkaWQyczg4M3d6cGFncDg3M2NmYm14cjVrdGpzZ21rOWp0dyZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/QeIusqLjFzEslo9Qoi/giphy.gif",
    "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExYmwzYzAweHR0OHRrY2g4cTEwZm1wbnppenN5d21rZzRya2U1YWYxcCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/LXy11JxM8gAbcRHCi5/giphy.gif",
    "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExYmwzYzAweHR0OHRrY2g4cTEwZm1wbnppenN5d21rZzRya2U1YWYxcCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/vdGXCfSAAeI0VFBWxA/giphy.gif",
    "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExYmwzYzAweHR0OHRrY2g4cTEwZm1wbnppenN5d21rZzRya2U1YWYxcCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/NuiMlbmWgx3MIJ8hsJ/giphy.gif"
]

@app.route("/")
def index():
    return f"""
    <h1>Random GIF</h1>
    <img src="{random.choice(gifs)}" width=500>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)