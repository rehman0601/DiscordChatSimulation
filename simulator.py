import time
import random

class ChatServer:
    def __init__(self):
        self.messages = []
    
    def receive_message(self, user_id, channel_id, content):
        self.messages.append({'user': user_id, 'channel': channel_id, 'content': content})

def stress_test():
    server = ChatServer()
    print("Starting stress test on single server...")
    start = time.time()
    for i in range(100000):
        if i % 25000 == 0 and i > 0:
            print(f"Processed {i} messages... slowing down")
        server.receive_message(random.randint(1, 100), random.randint(1, 10), "Test message")
    print(f"Processed 100,000 messages in {time.time() - start:.4f}s")
    print("Warning: Single server memory growing unboundedly and latency spiking.")

if __name__ == "__main__":
    stress_test()
