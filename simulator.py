# Basic Chat Server Simulator
class ChatServer:
    def __init__(self):
        self.messages = []
    
    def receive_message(self, user_id, channel_id, content):
        self.messages.append({'user': user_id, 'channel': channel_id, 'content': content})

if __name__ == "__main__":
    server = ChatServer()
    server.receive_message(1, 10, "Hello World")
    print(f"Message received. Total: {len(server.messages)}")
