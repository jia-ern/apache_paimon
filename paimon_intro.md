# Apache Paimon 
- a table file format For building real-time architectures. 
- Unlike traditional table formats that were primarily designed for batch processing, Paimon was built from ground up to handle streaming pipelines seamlessly.
- it was first developed within Apache Flink community.

## key innovation
 - Paimon combines parquet files with an LSM (Log-Structured Merge) tree structure
 - enabling fast streaming updates & hot-data queries.

## An LSM-Tree–Based OTF
- a paradigm shift towards a streaming-first approach.
2 main layers: 
1. a hot layer: for hot streaming data
2. a cold layer: similar to what all other OTFs have

```
Hot Layer / write-optimized
-----------------------------------------------
    Level 0: small sorted runs (many small files)
      ↓ compaction
    Level 1: larger sorted runs (fewer, bigger files)
      ↓ compaction
-----------------------------------------------
Cold Layer / query-optimized
    Level N (compaction): large, stable columnar files
```

- designed for high-throughput streaming + incremental updates
- high speed data ingestion + gradually organizing the data for efficient querying.

## Paimon VS Iceberg
| Feature/Use Case | Apache Paimon | Apache Iceberg |
| :-- | :-- | :-- |
| Write Optimization | LSM-tree, streaming, high-churn | Batch, append-only, low-churn |
| Real-Time Support | Near real-time, streaming-friendly | Batch-oriented, higher latency |
| Small File Handling | Efficient, automated compaction | Needs manual/scheduled compaction |
| Upserts/Deletes | Highly efficient | Supported, but less optimized |
| Best For | Streaming, CDC, operational analytics | Batch analytics, data warehousing |
