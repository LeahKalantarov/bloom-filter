"""
Bloom Filter implementation using a bit vector and multiple hash functions.

A Bloom filter is a space-efficient data structure used to test whether an item
may be in a set. It can return false positives, but never false negatives.
"""

import math

import BitHash
import BitVector


class BloomFilter:
    """
    Bloom filter with a configurable expected number of keys, number of hash
    functions, and target false-positive rate.
    """

    def __bits_needed(self, num_keys, num_hashes, max_false_positive):
        """
        Estimate the number of bits needed for the bit vector.

        num_keys: expected number of inserted keys
        num_hashes: number of hash functions used
        max_false_positive: target false-positive rate
        """
        phi = 1 - (max_false_positive ** (1 / num_hashes))
        num_bits = num_hashes / (1 - (phi ** (1 / num_keys)))

        return math.ceil(num_bits)

    def __init__(self, num_keys, num_hashes, max_false_positive):
        """
        Create a Bloom filter.

        num_keys: expected number of keys
        num_hashes: number of hash functions
        max_false_positive: target false-positive rate
        """
        self.__num_keys = num_keys
        self.__num_hashes = num_hashes
        self.__max_false_positive = max_false_positive

        self.__num_bits = self.__bits_needed(num_keys, num_hashes, max_false_positive)

        self.__bit_vector = BitVector.BitVector(size=self.__num_bits)
        self.__num_bits_set = 0

    def insert(self, key):
        """
        Insert a key into the Bloom filter.
        """
        for i in range(1, self.__num_hashes + 1):
            position = BitHash.BitHash(key, i) % self.__num_bits

            if self.__bit_vector[position] == 0:
                self.__bit_vector[position] = 1
                self.__num_bits_set += 1

    def find(self, key):
        """
        Return True if the key may be in the Bloom filter.
        Return False if the key is definitely not in the Bloom filter.
        """
        for i in range(1, self.__num_hashes + 1):
            position = BitHash.BitHash(key, i) % self.__num_bits

            if self.__bit_vector[position] == 0:
                return False

        return True

    def false_positive_rate(self):
        """
        Return the projected false-positive rate based on the current number
        of bits that are set.
        """
        zero_bit_fraction = (self.__num_bits - self.__num_bits_set) / self.__num_bits

        return (1 - zero_bit_fraction) ** self.__num_hashes

    def num_bits_set(self):
        """
        Return the number of bits currently set to 1.
        """
        return self.__num_bits_set


def main():
    num_keys = 100000
    num_hashes = 4
    max_false_positive = 0.05

    bloom_filter = BloomFilter(num_keys, num_hashes, max_false_positive)

    with open("wordlist.txt") as file:
        for _ in range(num_keys):
            word = file.readline().strip()
            bloom_filter.insert(word)

    projected_rate = bloom_filter.false_positive_rate()
    print(
        "Projected False Positive Rate: "
        + str(round(projected_rate * 100, 3))
        + "%"
    )

    missing = 0

    with open("wordlist.txt") as file:
        for _ in range(num_keys):
            word = file.readline().strip()

            if not bloom_filter.find(word):
                missing += 1

        print("Missing From Bloom Filter: " + str(missing))

        false_positives = 0

        for _ in range(num_keys):
            word = file.readline().strip()

            if bloom_filter.find(word):
                false_positives += 1

    actual_rate = false_positives / num_keys
    print(
        "Actual False Positive Rate: "
        + str(round(actual_rate * 100, 3))
        + "%"
    )


if __name__ == "__main__":
    main()