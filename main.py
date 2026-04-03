import time

class Message:
    def __init__(self, user_id, channel_id, content):
        self.user_id = user_id
        self.channel_id = channel_id
        self.content = content
        self.timestamp = time.time()

class ChatServer:
    def __init__(self):
        self.messages = []
    
    def send_message(self, message):
        # PROBLEM: Single point of failure. Memory grows linearly.
        self.messages.append(message)

    def stats(self):
        print(f"Total messages in RAM: {len(self.messages)}")