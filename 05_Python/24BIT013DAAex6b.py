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

    return frequency, heap[0][2]


def generate_codes(root):
    codes = {}

    if root is None:
        return codes

    def dfs(node, code):
        if node is None:
            return

        # Leaf node
        if node.char is not None:
            codes[node.char] = code if code else "0"
            return

        dfs(node.left, code + "0")
        dfs(node.right, code + "1")

    dfs(root, "")

    return codes


def encode(text, codes):
    return ''.join(codes[ch] for ch in text)


text = input("Enter text: ")

frequency, root = build_huffman_tree(text)

if root is None:
    print("Input text is empty.")
else:
    codes = generate_codes(root)
    encoded = encode(text, codes)

    print("Codes:", codes)
    print("Encoded:", encoded)