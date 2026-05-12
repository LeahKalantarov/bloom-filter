# Bloom Filter

This project implements a Bloom filter in Python using a bit vector and multiple hash functions.

A Bloom filter is a space-efficient data structure used to test whether an item may be in a set. It can return false positives, but it does not return false negatives.

## Files

- `bloom_filter.py` — my Bloom filter implementation
- `BitHash.py` — course-provided helper file for hashing
- `BitVector.py` — course-provided helper file for bit vector storage

## How It Works

The Bloom filter:
- Calculates how many bits are needed based on the expected number of keys, number of hash functions, and target false-positive rate
- Inserts keys by hashing each key multiple times and setting positions in the bit vector
- Searches for keys by checking whether all hashed positions are set
- Estimates the current false-positive rate based on how many bits are currently set

## Note

`BitHash.py` and `BitVector.py` were provided as course support files. The Bloom filter implementation in `bloom_filter.py` is my work.