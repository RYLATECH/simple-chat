from flask import Flask, render_template, redirect
from flask_socketio import SocketIO, send

app = Flask(__name__)
app.config["SECRET_KEY"] = "secret!"
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route("/")
def home():
    return redirect("/chat")

@app.route("/server")
def server_page():
    return "<h2>Server is running ✅</h2> <p>Go to /chat to join chat</p>"

@app.route("/chat")
def chat_page():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Chat Room</title>
        <script src="https://cdnjs.cloudflare.com/ajax/libs/socket.io/4.7.2/socket.io.min.js"></script>
    </head>
    <body>
        <h2>Simple Chat</h2>
        <div id="messages" style="border:1px solid #ccc; height:300px; overflow-y:scroll; padding:5px;"></div>
        <input id="msg" autocomplete="off" placeholder="Type a message..."/>
        <button onclick="sendMessage()">Send</button>
        <script>
            var socket = io();

            socket.on("message", function(msg){
                var div = document.getElementById("messages");
                div.innerHTML += "<p>" + msg + "</p>";
                div.scrollTop = div.scrollHeight;
            });

            function sendMessage(){
                var input = document.getElementById("msg");
                socket.send(input.value);
                input.value = "";
            }
        </script>
    </body>
    </html>
    """

@socketio.on("message")
def handle_message(msg):
    print("Message:", msg)
    send(msg, broadcast=True)

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=80)
