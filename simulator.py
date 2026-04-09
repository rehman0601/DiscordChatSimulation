import hashlib
import time
import random
from typing import List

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
        if not self.is_alive:
            raise Exception(f"Shard {self.shard_id} is down!")
        self.messages.append(message)
        
    def get_messages(self):
        if not self.is_alive:
            raise Exception(f"Shard {self.shard_id} is down!")
        return self.messages

class ShardManager:
    def __init__(self, num_shards=3):
        self.num_shards = num_shards
        self.shards = [Shard(i) for i in range(num_shards)]
    
    def get_shard(self, message: Message) -> Shard:
        raise NotImplementedError

    def route_message(self, message: Message):
        shard = self.get_shard(message)
        shard.add_message(message)

    def get_channel_history(self, channel_id: int) -> List[Message]:
        # Cross-Shard Challenge: Query every shard, aggregate & sort.
        results = []
        for shard in self.shards:
            if not shard.is_alive:
                print(f"  [WARNING] Skipping dead shard {shard.shard_id} during cross-shard query.")
                continue
            for msg in shard.get_messages():
                if msg.channel_id == channel_id:
                    results.append(msg)
        return sorted(results, key=lambda m: m.timestamp)
        
    def kill_shard(self, shard_id: int):
        self.shards[shard_id].is_alive = False

class UserShardManager(ShardManager):
    def get_shard(self, message: Message) -> Shard:
        return self.shards[message.user_id % self.num_shards]

class ChannelShardManager(ShardManager):
    def get_shard(self, message: Message) -> Shard:
        return self.shards[message.channel_id % self.num_shards]

class HashShardManager(ShardManager):
    def get_shard(self, message: Message) -> Shard:
        # MD5 logic for optimal distribution, avoiding user/channel hotspots
        hash_str = f"{message.channel_id}_{message.user_id}_{message.message_id}"
        hash_val = int(hashlib.md5(hash_str.encode()).hexdigest(), 16)
        return self.shards[hash_val % self.num_shards]

def simulate_stress(manager: ShardManager, event_type: str, total_msgs: int = 1000):
    for i in range(total_msgs):
        if event_type == "influencer":
            user_id = 999 if random.random() < 0.8 else random.randint(1, 100)
            channel_id = random.randint(1, 50)
        elif event_type == "match_final":
            user_id = random.randint(1, 1000)
            channel_id = 42 if random.random() < 0.8 else random.randint(1, 100)
        else: # normal
            user_id = random.randint(1, 1000)
            channel_id = random.randint(1, 100)
            
        msg = Message(i, user_id, channel_id, "hello")
        try:
            manager.route_message(msg)
        except Exception:
            pass # ignore failed routes natively for stress test logging

    print(f"\n--- System Stress Log | Strategy: {type(manager).__name__} | Event: {event_type} ---")
    total_received = sum(len(s.messages) for s in manager.shards)
    if total_received == 0:
        print("No messages processed.")
        return

    for shard in manager.shards:
        load = len(shard.messages)
        pct = (load / total_received) * 100
        warning = "\t[WARNING] Shard overloaded! (>50% load)" if pct > 50 else ""
        print(f"Shard {shard.shard_id}: {load} msgs ({pct:.1f}%){warning}")

if __name__ == "__main__":
    print("1. Testing UserShardManager: Influencer Event")
    sim1 = UserShardManager(3)
    simulate_stress(sim1, "influencer")

    print("\n2. Testing ChannelShardManager: Match Final Event")
    sim2 = ChannelShardManager(3)
    simulate_stress(sim2, "match_final")

    print("\n3. Testing HashShardManager: Match Final Event (Optimal Sharding)")
    sim3 = HashShardManager(3)
    simulate_stress(sim3, "match_final")

    print("\n4. Handling Failure & Cross-Shard Queries in HashShardManager")
    sim4 = HashShardManager(3)
    simulate_stress(sim4, "normal", 500)
    
    print("\nKilling Shard 1...")
    sim4.kill_shard(1)
    
    print("Routing message to simulate dead shard exception:")
    try:
        # Create a message loop until one hits shard 1 to show exception handling or just route generic
        for i in range(10):
            sim4.route_message(Message(999+i, 1, 1, "test"))
    except Exception as e:
        print(f"    Expected routing failure caught: {e}")
        
    print("\nRetrieving Cross-Shard History for Channel 42")
    history = sim4.get_channel_history(42)
    print(f"Aggregated {len(history)} messages across all ALIVE shards for channel 42.")
