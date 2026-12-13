from sources import ALGS4_55, PQ_API, ALGS4_24, COMPARABLE_API
from ds_code import HUFF_NODE, HUFFMAN, HUFF_FILES, HUFF_HIDE, main_class, lines

STEPS = """import java.util.PriorityQueue;

public class BuildSteps {
    public static void main(String[] args) {
        String text = "mississippi";
        int[] counts = Huffman.count(text);
        PriorityQueue<HuffNode> pq = new PriorityQueue<>();
        // One single-node tree for each letter that appears, weighted by how often it
        // appears.
        for (char c = 0; c < 128; c++) {
            if (counts[c] > 0) {
                pq.add(new HuffNode(c, counts[c]));
            }
        }
        // Repeatedly take out the two lightest trees and join them under a new node
        // whose
        // weight is their total.
        while (pq.size() > 1) {
            HuffNode first = pq.poll();
            HuffNode second = pq.poll();
            HuffNode joined = new HuffNode(first, second);
            System.out.println("join " + Huffman.shape(first) + " and " + Huffman.shape(second) + " into " + joined.getWeight());
            pq.add(joined);
        }
        HuffNode root = pq.poll();
        System.out.println(Huffman.shape(root));
        Huffman.printCodes(root, "");
    }
}
"""
SHOW = main_class("ShowMiss", lines('System.out.println(Huffman.shape(Huffman.build("mississippi")));'))
T1 = main_class("TraceBuild", lines('System.out.println(Huffman.shape(Huffman.build("aaaabbc")));'))
T2 = main_class("TraceBuild2", lines('System.out.println(Huffman.shape(Huffman.build("eeeeettaaon")));'))
TOTAL = """public class Total {
    public static int bits(HuffNode node, int depth) {
        if (node.isLeaf()) {
            return node.getWeight() * depth;
        }
        return bits(node.getLeft(), depth + 1) + bits(node.getRight(), depth + 1);
    }

    public static void main(String[] args) {
        System.out.println(bits(Huffman.build("mississippi"), 0));
    }
}
"""
CODES2 = """public class Codes2 {
    // The path to the leaf holding c, or null if it isn't below this node.
    public static String codeFor(HuffNode node, char c, String path) {
        if (node.isLeaf()) {
            return node.getSymbol() == c ? path : null;
        }
        String left = codeFor(node.getLeft(), c, path + "0");
        if (left != null) {
            return left;
        }
        return codeFor(node.getRight(), c, path + "1");
    }

    public static void main(String[] args) {
        System.out.println(codeFor(Huffman.build("eeeeettaaon"), 't', ""));
    }
}
"""
F = HUFF_FILES

LESSON = {
    "id": "huff-build",
    "title": "Building a Huffman tree",
    "summary": "Huffman's algorithm builds the best code tree for a text from the bottom up: count each character, then keep joining the two lightest trees until only one is left. A priority queue (a heap) hands out the lightest trees.",
    "goals": [
        "Count character frequencies",
        "Build a Huffman tree by repeatedly joining the two lightest trees",
        "Read off the codes and work out the encoded length",
        "Give the big O of building the tree",
    ],
    "cos225": "The course outline closes its tree section with Huffman codes. Building the tree uses a heap-based priority queue from units 25 and 26, and the codes are root-to-leaf paths, so expect questions that combine them.",
    "blocks": [
        {"type": "h", "text": "The algorithm"},
        {"type": "list", "items": [
            "**Count** how many times each character appears. Each character becomes a one-node tree (a leaf) whose weight is its count.",
            "Put all the trees in a **min priority queue**, ordered by weight.",
            "**Repeat** until one tree is left: remove the two lightest trees, make a new internal node with the first as its left child and the second as its right, give it the sum of their weights, and add it back to the queue.",
            "The last tree is the **Huffman tree**. Read the codes off as root-to-leaf paths: 0 for left, 1 for right.",
        ]},
        {"type": "p", "text": "Light (rare) characters get joined early, so they end up deep in the tree with long codes; heavy (common) ones are joined late and stay near the root with short codes."},
        {"type": "code", "files": HUFF_FILES, "show": False},
        {"type": "note", "label": "Ties", "text": "When two trees weigh the same, some rule has to choose. In this course's code, the tree created **earlier** comes out first, and the leaves are created in alphabetical order (by character code). Other rules give different trees, but every Huffman tree for a text gives the same, smallest possible, total number of bits. On an exam, use the tie rule the question gives."},

        {"type": "h", "text": "Step by step"},
        {"type": "code", "files": {**F, "BuildSteps.java": STEPS}, "run": "BuildSteps", "hide": HUFF_HIDE,
         "after": "`mississippi` has i ×4, m ×1, p ×2, s ×4. First m and p (the two lightest) join into 3. Next the lightest are 3 and 4, and of the two 4s, `i` was made first. Finally `s:4` and the 7 join into the root."},
        {"type": "diagram", "kind": "tree", "state": "11(s:4,7(3(m:1,p:2),i:4))", "files": {**F, "ShowMiss.java": SHOW}, "run": "ShowMiss"},
        {"type": "p", "text": "The encoded length is each character's count times its code length: s 4 × 1, i 4 × 2, m 1 × 3, p 2 × 3, for 21 bits, against 22 bits with a fixed 2-bit code (4 letters) or 88 in ASCII."},

        {"type": "h", "text": "Big O"},
        {"type": "list", "items": [
            "Counting the characters of a text of length n: **O(n)**.",
            "With k different characters, there are k − 1 joins, each doing a few priority queue operations at O(log k): building the tree is **O(k log k)**.",
            "Encoding with a code table is O(1) per character after the table is built; decoding walks one root-to-leaf path per character.",
        ]},

        {"type": "h", "text": "Practice"},
        {"type": "trace", "id": "huff-trace1", "kind": "tree",
         "prompt": "Build the Huffman tree for `aaaabbc`: a ×4, b ×2, c ×1. The first tree removed becomes the left child.",
         "files": {**F, "TraceBuild.java": T1}, "run": "TraceBuild", "hide": HUFF_HIDE,
         "question": "Which tree does the algorithm build?",
         "choices": ["7(3(c:1,b:2),a:4)", "7(a:4,3(b:2,c:1))", "7(3(b:2,c:1),a:4)", "7(c:1,6(b:2,a:4))"],
         "answer": 0,
         "explain": "The two lightest are c (1) and b (2): c is removed first, so it's the left child of a new 3. Then 3 and a (4) join, the 3 first because it's lighter."},
        {"type": "trace", "id": "huff-trace2", "kind": "tree",
         "prompt": "Now `eeeeettaaon`: e ×5, t ×2, a ×2, o ×1, n ×1. Ties go to the tree made first, and leaves are made alphabetically (a, e, n, o, t).",
         "files": {**F, "TraceBuild2.java": T2}, "run": "TraceBuild2", "hide": HUFF_HIDE,
         "question": "Which tree does the algorithm build?",
         "choices": ["11(e:5,6(2(n:1,o:1),4(a:2,t:2)))", "11(6(2(n:1,o:1),4(a:2,t:2)),e:5)", "11(e:5,6(4(a:2,t:2),2(n:1,o:1)))", "11(e:5,6(2(o:1,n:1),4(t:2,a:2)))"],
         "answer": 0,
         "explain": "n and o (1 each, n made first) join into 2. Then the lightest are a:2, t:2 and the new 2; a and t were made first, so they join into 4. Then 2 and 4 join into 6, and finally e:5 (lighter) and 6."},
        {"type": "answer", "id": "huff-codes2", "prompt": "For that tree, what is the code for `t`?",
         "files": {**F, "Codes2.java": CODES2}, "run": "Codes2", "hide": HUFF_HIDE + ["Codes2.java"], "label": "Code", "show_output": False,
         "mistakes": [{"answer": "110", "why": "That's `a`, t's sibling. t is the right child."}],
         "explain": "From the root: right to 6, right to 4, right to t: `111`."},
        {"type": "answer", "id": "huff-total", "prompt": "How many bits does `mississippi` take with its Huffman code? (Add up count × code length.)",
         "files": {**F, "Total.java": TOTAL}, "run": "Total", "hide": HUFF_HIDE + ["Total.java"], "label": "Bits", "show_output": False,
         "mistakes": [{"answer": "22", "why": "That's a fixed 2-bit code for the 4 letters. Huffman does a little better."},
                      {"answer": "88", "why": "That's plain 8-bit ASCII."}],
         "explain": "s 4 × 1 + i 4 × 2 + m 1 × 3 + p 2 × 3 = 4 + 8 + 3 + 6 = 21."},
        {"type": "quiz", "id": "huff-step",
         "question": "What does each step of the Huffman algorithm do?",
         "choices": ["Removes the heaviest tree", "Removes the two lightest trees, joins them under a new node, and puts the joined tree back", "Sorts the characters alphabetically", "Splits the heaviest tree in two"],
         "answer": 1,
         "explain": "The joined tree's weight is the sum of the two it was made from."},
        {"type": "quiz", "id": "huff-stop",
         "question": "When does the algorithm stop?",
         "choices": ["When only one tree is left: that's the code tree", "After one join", "When every weight is equal", "When the queue is empty"],
         "answer": 0,
         "explain": "Each join turns two trees into one, so n starting trees take n − 1 joins."},
        {"type": "quiz", "id": "huff-deepest",
         "question": "Which characters end up deepest in the tree, with the longest codes?",
         "choices": ["The most frequent", "The first in the alphabet", "The ones at the start of the text", "The least frequent"],
         "answer": 3,
         "explain": "The lightest trees are joined first, so they sit under every later join."},
        {"type": "quiz", "id": "huff-pq-why",
         "question": "Why does the algorithm keep its trees in a priority queue?",
         "choices": ["To keep them in alphabetical order", "To store them in an array", "Because it repeatedly needs the two lightest trees, and a priority queue (a min heap) hands those out in O(log n) each", "Because trees can't be stored in a list"],
         "answer": 2,
         "explain": "This is the heap from units 25 and 26 doing a real job."},
    ],
    "sources": [ALGS4_55, PQ_API, ALGS4_24, COMPARABLE_API],
}
