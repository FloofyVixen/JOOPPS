from sources import ALGS4_55, OPENDSA_TRAV, PQ_API
from ds_code import HUFF_FILES, HUFF_HIDE, main_class, lines

DEMO = main_class("CodeTree", lines(
    'HuffNode root = Huffman.build("abracadabra");',
    'System.out.println(Huffman.shape(root));',
    '// Each code is the path from the root to that letter\'s leaf: 0 for every left',
    '// turn, 1',
    '// for every right turn.',
    'Huffman.printCodes(root, "");'))
BITS = main_class("Bits", lines(
    'String text = "abracadabra";',
    'HuffNode root = Huffman.build(text);',
    'String encoded = "01101110100010101101110";',
    'System.out.println("fixed 8-bit: " + text.length() * 8 + " bits");',
    'System.out.println("fixed 3-bit: " + text.length() * 3 + " bits");',
    'System.out.println("Huffman:     " + encoded.length() + " bits");',
    '// Decoding follows the bits down from the root. Each time a leaf is reached,',
    '// its letter',
    '// is written and the walk starts again.',
    'System.out.println(Huffman.decode(root, encoded));'))
DEC = main_class("Decode", lines(
    'HuffNode root = Huffman.build("abracadabra");',
    'System.out.println(Huffman.decode(root, "1101111000"));'))
DEC2 = main_class("Decode2", lines(
    'HuffNode root = Huffman.build("abracadabra");',
    'System.out.println(Huffman.decode(root, "1010111110"));'))
FILES = {**HUFF_FILES, "CodeTree.java": DEMO}

LESSON = {
    "id": "huff-idea",
    "title": "Codes from a tree",
    "summary": "Text is normally stored with the same number of bits for every character. Giving common characters shorter codes saves space, and a binary tree with the characters at its leaves gives codes that can always be decoded without confusion.",
    "goals": [
        "Compare fixed-length and variable-length codes",
        "Explain the prefix rule, and why codes at a tree's leaves follow it",
        "Read a character's code from a code tree (left is 0, right is 1)",
        "Decode a string of bits by walking the tree",
    ],
    "cos225": "In your slides, \"Trees organization\" means balancing and binary-search-tree ordering, which this site covers in units 23 and 24. The slides you've been given don't include Huffman codes, and the final exam guide doesn't list them, so treat this unit as extra practice on the outline's last tree topic: the guide's tree questions (traversals, paths from the root, big O) all apply to code trees.",
    "blocks": [
        {"type": "h", "text": "Fixed-length codes"},
        {"type": "p", "text": "Computers store text as numbers. In ASCII, every character takes 8 bits, so `abracadabra` (11 characters) takes 88 bits. If you only need the five letters a, b, c, d and r, 3 bits each is enough (3 bits give 8 different codes), for 33 bits. Either way, every character costs the same."},
        {"type": "h", "text": "Variable-length codes"},
        {"type": "p", "text": "But `a` appears 5 times and `c` only once. If common characters got short codes and rare ones longer codes, the total could shrink. The danger is ambiguity: with codes a = 0, b = 01 and c = 1, the bits `01` could mean `a` followed by `c`, or a single `b`. You can't tell where one code ends."},
        {"type": "p", "text": "The fix is the **prefix rule**: no code may be the start (prefix) of another code. Then, reading the bits from the left, as soon as you've read a whole code you know it's a code, because no longer code starts the same way."},

        {"type": "h", "text": "A code tree"},
        {"type": "p", "text": "A binary tree gives prefix codes automatically. Put each character at a **leaf**. A character's code is the path from the root to its leaf, writing **0 for each left** step and **1 for each right** step. Since characters sit only at leaves, no character's path continues on to another character, so no code is a prefix of another."},
        {"type": "p", "text": "Here's a code tree for `abracadabra`. Each leaf shows its character and how many times it appears; each internal node shows the total below it. (The next lesson builds this tree; this one is about using it.)"},
        {"type": "diagram", "kind": "tree", "state": "11(a:5,6(2(c:1,d:1),4(b:2,r:2)))", "files": FILES, "run": "CodeTree", "line": 0},
        {"type": "code", "files": FILES, "run": "CodeTree", "hide": HUFF_HIDE,
         "after": "`a` is one step left: code `0`. `c` is right, left, left: `100`. The most common letter has the shortest code."},

        {"type": "h", "text": "Encoding and decoding"},
        {"type": "p", "text": "To **encode**, replace each character with its code. To **decode**, start at the root and follow the bits: 0 goes left, 1 goes right. When you reach a leaf, output its character and go back to the root."},
        {"type": "code", "files": {**HUFF_FILES, "Bits.java": BITS}, "run": "Bits", "hide": HUFF_HIDE,
         "after": "The encoded `abracadabra` is a 0, b 110, r 111, a 0, c 100, a 0, d 101, a 0, b 110, r 111, a 0: 23 bits instead of 33 or 88."},

        {"type": "h", "text": "Practice"},
        {"type": "answer", "id": "huff-dec1", "prompt": "Using the code tree above, decode `1101111000`.",
         "files": {**HUFF_FILES, "Decode.java": DEC}, "run": "Decode", "hide": HUFF_HIDE + ["Decode.java"], "label": "Text", "show_output": False,
         "explain": "110 is b, 111 is r, 100 is c, 0 is a: `brca`."},
        {"type": "answer", "id": "huff-dec2", "prompt": "Decode `1010111110` with the same tree.",
         "files": {**HUFF_FILES, "Decode2.java": DEC2}, "run": "Decode2", "hide": HUFF_HIDE + ["Decode2.java"], "label": "Text", "show_output": False,
         "explain": "101 is d, 0 is a, 111 is r, 110 is b: `darb`."},
        {"type": "quiz", "id": "huff-prefix",
         "question": "Which set of codes follows the prefix rule?",
         "choices": ["x = 0, y = 01, z = 11", "x = 1, y = 10, z = 00", "x = 0, y = 10, z = 11", "x = 01, y = 0, z = 1"],
         "answer": 2,
         "explain": "In the third set, no code starts another: 0, 10 and 11. In the others, one code begins another: 0 starts 01, 1 starts 10, and 0 starts 01."},
        {"type": "quiz", "id": "huff-length",
         "question": "In a code tree, what decides how long a character's code is?",
         "choices": ["Its position in the alphabet", "The depth of its leaf", "Its ASCII value", "The number of leaves in the tree"],
         "answer": 1,
         "explain": "The code is the path from the root, one bit per edge, so its length is the leaf's depth. Common characters should be shallow."},
        {"type": "quiz", "id": "huff-why-short",
         "question": "Why does a variable-length code give common characters the shortest codes?",
         "choices": ["So the message as a whole takes fewer bits", "So common characters are easier to read", "Because short codes are required for vowels", "It makes no difference to the size"],
         "answer": 0,
         "explain": "A character that appears a thousand times saves a thousand bits for every bit shaved off its code."},
        {"type": "quiz", "id": "huff-read-code",
         "question": "How do you read a character's code from a code tree?",
         "choices": ["Count the leaves to its left", "Add up the weights on the way", "Read the values of the nodes above it", "Follow the path from the root to its leaf: 0 for each left turn, 1 for each right turn"],
         "answer": 3,
         "explain": "A leaf near the root has a short path and so a short code."},
        {"type": "quiz", "id": "huff-leaves-only",
         "question": "In a code tree, characters sit only at the leaves. Why does that matter?",
         "choices": ["It makes the tree complete", "It guarantees that no character's code is the beginning of another's, so the bits can be decoded without separators", "It sorts the characters", "It doesn't matter"],
         "answer": 1,
         "explain": "That's the prefix rule. A path to a leaf never continues through another leaf."},
        {"type": "quiz", "id": "huff-fixed",
         "question": "How many bits does an 11-character message take in a fixed 8-bit code?",
         "choices": ["11", "19", "88", "8"],
         "answer": 2,
         "explain": "Every character costs 8 bits whatever it is: 11 × 8."},
    ],
    "sources": [ALGS4_55, OPENDSA_TRAV, PQ_API],
}
