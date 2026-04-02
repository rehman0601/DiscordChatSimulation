# High-Scale Chat System Simulation

## Day 1: Bottleneck Analysis
- **Problem**: Monolithic servers fail when scaling to millions of concurrent users.
- **Single Point of Failure**: A single server storing all messages and processing all requests quickly becomes a bottleneck.
- **Resource Exhaustion**: Memory limits and CPU bounds restrict a single machine's capacity. 
- **The Path Forward**: Sharding is required to distribute load across multiple servers/nodes, but it introduces issues with cross-shard routing and fault tolerance.
