import heapq
from collections import Counter


class Node:

    def __init__(self, char=None, freq=0, left=None, right=None):
        self.char = char
        self.freq = freq
        self.left = left
        self.right = right


def build_huffman_tree(text):

    frequency = Counter(text)

    heap = []

    counter = 0

    for char, freq in frequency.items():
        heapq.heappush(heap, (freq, counter, Node(char, freq)))
        counter += 1

    if not heap:
        return frequency, None

    if len(heap) == 1:
        return frequency, heap[0][2]

    while len(heap) > 1:

        freq1, _, left = heapq.heappop(heap)
        freq2, _, right = heapq.heappop(heap)

        merged = Node(
            char=None,
            freq=freq1 + freq2,
            left=left,
            right=right
        )

        heapq.heappush(heap, (merged.freq, counter, merged))
        counter += 1

    root = heap[0][2]

    return frequency, root


text = input("Enter text: ")

frequency, root = build_huffman_tree(text)

print("Frequency table:", dict(frequency))

if root:
    print("Huffman tree root frequency:", root.freq)
else:
    print("Huffman tree is empty.")