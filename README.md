# parallel-file-processor

A small demo showing how parallelism can significantly speed up bulk file ingestion.

## Background

This project is a simplified, self-contained recreation of patterns I’ve used in
production systems to process thousands of files efficiently.

It demonstrates:
- sequential vs parallel processing
- ThreadPoolExecutor concurrency
- thread-safe caching using locks
- measurable performance improvements
- environment-based configuration

All code here is written from scratch for demonstration purposes only.

---

## Setup

Generate sample data:

make data

Run benchmark:

make bench

Run tests:

pytest

---

## Configuration

Configuration is provided via environment variables:

export MAX_WORKERS=8

or copy:

cp .env.example .env

---

## Example output

INFO:processor.processor:Starting sequential processing (1000 files)
Sequential: 12.5 seconds
INFO:processor.processor:Starting parallel processing (1000 files, 8 workers)
Parallel: 1.57 seconds
