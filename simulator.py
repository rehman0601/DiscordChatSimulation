import time
import random

class Message:
    def __init__(self, message_id, user_id, channel_id, content):
        self.message_id = message_id
        self.user_id = user_id
        self.channel_id = channel_id
        self.content = content
        self.timestamp = time.time()

class Shard:
    def __init__(self, shard_id):
        self.shard_id = shard_id
        self.messages = []
        self.is_alive = True
    
    def add_message(self, message):
        self.messages.append(message)
        
    def get_messages(self):
        return self.messages

class ShardManager:
    def __init__(self, num_shards=3):
        self.num_shards = num_shards
        self.shards = [Shard(i) for i in range(num_shards)]
    
    def get_shard(self, message: Message):
        return self.shards[0] # Naive routing

    def route_message(self, message: Message):
        shard = self.get_shard(message)
        shard.add_message(message)

if __name__ == "__main__":
    manager = ShardManager()
    manager.route_message(Message(1, 1, 10, "Hello Distributed World"))
    print("Introduced Shard and ShardManager successfully.")
