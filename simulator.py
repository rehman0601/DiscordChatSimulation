import hashlib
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
        raise NotImplementedError

    def route_message(self, message: Message):
        shard = self.get_shard(message)
        shard.add_message(message)

class UserShardManager(ShardManager):
    def get_shard(self, message: Message):
        return self.shards[message.user_id % self.num_shards]

class ChannelShardManager(ShardManager):
    def get_shard(self, message: Message):
        return self.shards[message.channel_id % self.num_shards]

class HashShardManager(ShardManager):
    def get_shard(self, message: Message):
        hash_str = f"{message.channel_id}_{message.user_id}_{message.message_id}"
        hash_val = int(hashlib.md5(hash_str.encode()).hexdigest(), 16)
        return self.shards[hash_val % self.num_shards]

def simulate_stress(manager, event_type, total_msgs=1000):
    for i in range(total_msgs):
        if event_type == "influencer":
            user_id = 999 if random.random() < 0.8 else random.randint(1, 100)
            channel_id = random.randint(1, 50)
        elif event_type == "match_final":
            user_id = random.randint(1, 100)
            channel_id = 42 if random.random() < 0.8 else random.randint(1, 100)
        else:
            user_id = random.randint(1, 100)
            channel_id = random.randint(1, 50)
            
        msg = Message(i, user_id, channel_id, "hello")
        manager.route_message(msg)

    print(f"\n--- System Stress Log | Strategy: {type(manager).__name__} | Event: {event_type} ---")
    total_received = sum(len(s.messages) for s in manager.shards)
    for shard in manager.shards:
        load = len(shard.messages)
        pct = (load / total_received) * 100 if total_received > 0 else 0
        warning = "\t[WARNING] Shard overloaded! (>50% load)" if pct > 50 else ""
        print(f"Shard {shard.shard_id}: {load} msgs ({pct:.1f}%){warning}")

if __name__ == "__main__":
    print("\nTesting ChannelShardManager: Match Final Event...")
    simulate_stress(ChannelShardManager(3), "match_final")

    print("\nTesting HashShardManager: Match Final Event...")
    simulate_stress(HashShardManager(3), "match_final")
