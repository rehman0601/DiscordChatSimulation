# High-Scale Chat System Simulation

## Day 1: Bottleneck Analysis
- **Problem**: Monolithic servers fail when scaling to millions of concurrent users.
- **Single Point of Failure**: A single server storing all messages and processing all requests quickly becomes a bottleneck.
- **Resource Exhaustion**: Memory limits and CPU bounds restrict a single machine's capacity. 
- **The Path Forward**: Sharding is required to distribute load across multiple servers/nodes, but it introduces issues with cross-shard routing and fault tolerance.

## Day 10: Final Analysis Report
- **Scaling Evolution**: We evolved from a single Naive ChatServer to a Sharded architecture.
- **Hotspot Lessons**: 
  - **User-Based Sharding** failed during "Influencer" events, causing severe shard overloads since all messages from a single highly-active user hit one shard.
  - **Channel-Based Sharding** failed during "Match Final" (high-traffic channels), again pushing >50% of system load to a single shard.
- **The Hash Sharding Solution**: Applying MD5 logic distributed traffic evenly across shards even during massive single-channel scale spikes.
- **Cross-Shard Query Challenges**: Getting a sorted timeline for a channel now requires a scatter-gather approach (`get_channel_history`), querying all shards, filtering, and sorting to merge the timeline. This is the trade-off for perfectly distributed write traffic!
- **Fault Simulation**: If a shard dies, we successfully isolate failures, preventing total system collapse, but writes targeting that specific shard slice are dropped (handling this would require replication).
