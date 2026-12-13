from sources import ALGS4_24, OPENDSA_HEAPS, PQ_API, ALGS4_32
from ds_code import HEAP_TOOLS, TREE_FILES, main_class, lines

HT = {"HeapTools.java": HEAP_TOOLS}


def heap_show(name, arr):
    return {**HT, f"{name}.java": main_class(name, lines(f'int[] a = {{{", ".join(map(str, arr))}}};',
                                                       'System.out.println(HeapTools.show(a));',
                                                       'System.out.println(HeapTools.isMaxHeap(a));'))}


EX = heap_show("Example", [90, 70, 80, 20, 60, 50, 10])
C1 = heap_show("CandA", [50, 44, 45, 10, 42, 30])
C2 = heap_show("CandB", [50, 40, 45, 41, 20, 30])
C3 = heap_show("CandC", [50, 30, 45, 35, 10])
BSTVS = main_class("NotABST", lines(
    'TreeNode<Integer> root = new TreeNode<>(90);',
    'root.setLeft(new TreeNode<>(70));',
    'root.setRight(new TreeNode<>(80));',
    'root.getLeft().setLeft(new TreeNode<>(20));',
    'root.getLeft().setRight(new TreeNode<>(60));',
    'root.getRight().setLeft(new TreeNode<>(50));',
    'root.getRight().setRight(new TreeNode<>(10));',
    'System.out.println(TreeShow.shape(root));'))
GAP = main_class("Gap", lines(
    'TreeNode<Integer> root = new TreeNode<>(9);',
    'root.setLeft(new TreeNode<>(5));',
    'root.setRight(new TreeNode<>(8));',
    'root.getRight().setLeft(new TreeNode<>(3));',
    'System.out.println(TreeShow.shape(root));'))

LESSON = {
    "id": "heap-what",
    "title": "What a heap is",
    "summary": "A max heap is a binary tree with two rules: every parent is at least as large as its children, and the tree is complete. Together they put the largest value at the root and keep the tree as short as possible.",
    "goals": [
        "State the two requirements of a max heap: heap order and completeness",
        "Decide whether a drawing is a valid max heap",
        "Explain how a heap is similar to a binary tree and how it differs from a binary search tree",
        "Say what a heap is good for",
    ],
    "cos225": "This follows your Heaps slides. The final exam guide: what a heap tree is in general, how it's similar to a binary tree and how it's different, and its two requirements: parents greater than descendants (a max heap) and a complete tree, where insertions must go left to right.",
    "blocks": [
        {"type": "h", "text": "Two rules"},
        {"type": "p", "text": "A **max heap** is a binary tree that obeys two rules:"},
        {"type": "list", "items": [
            "**Heap order**: every node's value is greater than or equal to its children's values. Following any path down, the values never go up, so every node is at least as large as all its descendants, and the **largest value is at the root**.",
            "**Completeness**: every level is full except possibly the last, and the last level is filled from the **left**. No gaps. (Unit 23 built complete trees by inserting level by level.)",
        ]},
        {"type": "p", "text": "A **min heap** is the mirror image: every parent is at most its children, and the smallest value is at the root. Java's `PriorityQueue` is a min heap. This course's heaps are max heaps unless a question says otherwise."},
        {"type": "note", "label": "In your slides", "text": "The Heaps slides give the same two rules: a complete tree, where each node is greater than or equal to its children. In a couple of places they label that structure a \"min heap\". Go by the rule, which puts the largest value at the root: the final exam guide and most textbooks call that a **max heap**. If a question's wording leaves you unsure which is meant, ask."},
        {"type": "diagram", "kind": "heap", "state": "heap [90, 70, 80, 20, 60, 50, 10]", "files": {**EX}, "run": "Example", "line": 0,
         "caption": "A max heap, drawn as a tree with the array that stores it underneath (next lesson). 90 is the largest; each parent is bigger than its children."},

        {"type": "h", "text": "Like a binary tree, but not a search tree"},
        {"type": "list", "items": [
            "**Similar to a binary tree**: it *is* one. Every node has at most two children, and everything about traversals and height still applies.",
            "**Different from a binary search tree**: a BST orders values **left to right** (smaller on the left). A heap orders them **top to bottom** (parent at least its children) and says nothing about left versus right: 70 is on the left and 80 on the right here, but they could be swapped.",
            "**So you can't search a heap quickly.** Looking for 50, you can't tell which side to go down. Finding an arbitrary value is O(n). What a heap does quickly is give you the largest value, and keep giving you the largest as values come and go.",
            "**A heap is always balanced.** Completeness keeps its height at ⌊log₂ n⌋, the smallest possible, whatever order the values arrive in. A BST has no such guarantee.",
        ]},

        {"type": "h", "text": "The height of a heap"},
        {"type": "p", "text": "Height is counted the same way as in units 22 to 24: an empty tree has height −1, a single node has height 0, and a root with one level of children has height 1. Because every level of a complete tree is full before the next one starts, the sizes of the levels are fixed: 1 node, then 2, then 4, doubling each time. Counting levels from 1, the kth level holds up to 2<sup>k−1</sup> nodes."},
        {"type": "p", "text": "Doubling is why the height is so small: a heap of n nodes has height ⌊log₂ n⌋. Seven nodes fill three levels exactly (height 2); the eighth starts a fourth level (height 3). A million nodes need a height of only 19."},
        {"type": "p", "text": "Read as a BST, the same tree fails at the root: everything in 90's right subtree (80, 50, 10) should be larger than 90, and all of it is smaller. A tree can be a valid heap without being a BST, and the reverse."},
        {"type": "diagram", "kind": "tree", "state": "90(70(20,60),80(50,10))", "files": {**TREE_FILES, "NotABST.java": BSTVS}, "run": "NotABST",
         "caption": "The heap above, drawn as a plain binary tree."},

        {"type": "h", "text": "What heaps are for"},
        {"type": "p", "text": "A heap is the usual way to build a **priority queue**: a queue where whatever has the highest priority comes out first, not whatever arrived first. Emergency rooms, job schedulers, and the Huffman coding algorithm in unit 27 all use one. Removing the top and adding a new value both take O(log n), as unit 26 shows."},

        {"type": "h", "text": "Practice"},
        {"type": "p", "text": "Three candidates, each drawn from its array. Check both rules at every node."},
        {"type": "diagram", "kind": "heap", "state": "heap [50, 44, 45, 10, 42, 30]", "label": "Candidate A", "files": C1, "run": "CandA", "line": 0, "caption": "Candidate A"},
        {"type": "diagram", "kind": "heap", "state": "heap [50, 40, 45, 41, 20, 30]", "label": "Candidate B", "files": C2, "run": "CandB", "line": 0, "caption": "Candidate B"},
        {"type": "diagram", "kind": "heap", "state": "heap [50, 30, 45, 35, 10]", "label": "Candidate C", "files": C3, "run": "CandC", "line": 0, "caption": "Candidate C"},
        {"type": "predict", "id": "heap-valid-a", "prompt": "`isMaxHeap` checks every value against its parent. Is candidate A a valid max heap?",
         "files": C1, "run": "CandA", "hide": ["HeapTools.java", "CandA.java"],
         "choices": ["heap [50, 44, 45, 10, 42, 30]\ntrue", "heap [50, 44, 45, 10, 42, 30]\nfalse"],
         "answer": 0, "explain": "50 ≥ 44 and 45; 44 ≥ 10 and 42; 45 ≥ 30. Every parent is at least its children, and the tree is complete."},
        {"type": "predict", "id": "heap-valid-b", "prompt": "Is candidate B a valid max heap?",
         "files": C2, "run": "CandB", "hide": ["HeapTools.java", "CandB.java"],
         "choices": ["heap [50, 40, 45, 41, 20, 30]\ntrue", "heap [50, 40, 45, 41, 20, 30]\nfalse"],
         "answer": 1, "explain": "41 is a child of 40 but bigger than it. Heap order fails at 40."},
        {"type": "predict", "id": "heap-valid-c", "prompt": "Is candidate C a valid max heap?",
         "files": C3, "run": "CandC", "hide": ["HeapTools.java", "CandC.java"],
         "choices": ["heap [50, 30, 45, 35, 10]\ntrue", "heap [50, 30, 45, 35, 10]\nfalse"],
         "answer": 1, "explain": "35 is a child of 30 and bigger than it. 45 being bigger than its sibling 30 is fine, but a child can't beat its own parent."},
        {"type": "quiz", "id": "heap-gap",
         "question": "The tree `9(5,8(3,))` (9 at the root, 5 and 8 below, and 3 as 8's left child) has every parent larger than its children. Why isn't it a heap?",
         "choices": ["Because 5 is smaller than 8", "Because it isn't complete: the last level has a gap on the left, under 5", "Because a heap needs an even number of nodes", "It is a valid heap"],
         "answer": 1,
         "explain": "The last level must fill from the left. 3 should be 5's left child, the first free spot; under 8 leaves a gap."},
        {"type": "diagram", "kind": "tree", "state": "9(5,8(3,))", "files": {**TREE_FILES, "Gap.java": GAP}, "run": "Gap", "caption": "Heap order holds, but there's a gap."},
        {"type": "quiz", "id": "heap-two-rules",
         "question": "What are the two requirements of a max heap?",
         "choices": ["Sorted left to right, and balanced", "Every parent is at least as large as its children, and the tree is complete", "Every node has two children, and the root is the smallest value", "Smaller values on the left, larger on the right"],
         "answer": 1,
         "explain": "Heap order and completeness. Smaller-left, larger-right is the binary search tree rule."},
        {"type": "quiz", "id": "heap-largest",
         "question": "Where is the largest value in a max heap?",
         "choices": ["At the root", "At the last leaf", "At the rightmost node", "It could be anywhere"],
         "answer": 0,
         "explain": "Every parent is at least as large as its children, so following parents upwards the values never get smaller."},
        {"type": "quiz", "id": "heap-which-array",
         "question": "Each array stores a tree level by level. Which one is a valid max heap?",
         "choices": ["`[9, 5, 8, 1, 6]`", "`[5, 9, 8]`", "`[9, 7, 8, 1, 6]`", "`[9, 8, 7, 10]`"],
         "answer": 2,
         "explain": "In `[9, 7, 8, 1, 6]`, 9 is above 7 and 8, and 7 is above 1 and 6. In the first array 6 sits under 5; in the second 9 sits under 5; in the last 10 sits under 8."},
        {"type": "quiz", "id": "heap-search",
         "question": "How quickly can you find an arbitrary value, say 50, in a max heap of n values?",
         "choices": ["O(1)", "O(log n), like a binary search tree", "It can't be found", "O(n): heap order doesn't say whether to go left or right, so you may have to look everywhere"],
         "answer": 3,
         "explain": "A heap is built to hand over its largest value quickly, not to be searched."},
    ],
    "sources": [ALGS4_24, OPENDSA_HEAPS, PQ_API, ALGS4_32],
}
