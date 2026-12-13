from sources import ALGS4_24, OPENDSA_HEAPS
from ds_code import HEAP_TOOLS, main_class, lines

HT = {"HeapTools.java": HEAP_TOOLS}
FAMILY = """public class Family {
    // The three index formulas. Integer division rounds down, so both children of a
    // node get
    // the same parent.
    public static int parent(int i) {
        return (i - 1) / 2;
    }

    public static int left(int i) {
        return 2 * i + 1;
    }

    public static int right(int i) {
        return 2 * i + 2;
    }

    public static void main(String[] args) {
        int[] heap = {90, 70, 80, 20, 60, 50, 10};
        System.out.println(HeapTools.show(heap));
        for (int i = 0; i < heap.length; i++) {
            String line = "index " + i + " (" + heap[i] + "):";
            if (i > 0) {
                line += " parent " + heap[parent(i)];
            }
            // An index past the end of the array means that child doesn't exist.
            if (left(i) < heap.length) {
                line += " left " + heap[left(i)];
            }
            if (right(i) < heap.length) {
                line += " right " + heap[right(i)];
            }
            System.out.println(line);
        }
    }
}
"""
KIDS = """public class Kids {
    public static void main(String[] args) {
        int[] heap = {95, 81, 77, 63, 70, 40, 12, 9, 50, 33};
        int i = 3;
        System.out.println(heap[2 * i + 1] + " " + heap[2 * i + 2]);
        System.out.println(heap[(i - 1) / 2]);
    }
}
"""
CHECK_BL = """public class Check {
    public static boolean isMaxHeap(int[] a) {
        for (int i = 1; i < a.length; i++) {
            if (a[i] > a[[[parent]]]) {
                return [[result]];
            }
        }
        return true;
    }

    public static void main(String[] args) {
        System.out.println(isMaxHeap(new int[] {9, 7, 8, 3, 6, 5}));
        System.out.println(isMaxHeap(new int[] {9, 7, 8, 3, 6, 9}));
        System.out.println(isMaxHeap(new int[] {9, 5, 8, 6}));
    }
}
"""

CLIMB = main_class("Climb", lines(
    'int[] heap = {90, 70, 80, 20, 60, 50, 10};',
    'int i = 6;',
    'String path = "" + heap[i];',
    'while (i > 0) {',
    '    i = (i - 1) / 2;',
    '    path += " " + heap[i];',
    '}',
    'System.out.println(path);'))

LESSON = {
    "id": "heap-array",
    "title": "Storing a heap in an array",
    "summary": "Because a heap is complete, its nodes can be stored in an array level by level with no gaps. A node's parent and children are then found by arithmetic on its index, with no references at all.",
    "goals": [
        "Write a complete tree into an array level by level, and draw the tree for an array",
        "Use the index formulas: children at 2i + 1 and 2i + 2, parent at (i − 1) / 2",
        "Check heap order with a loop over the array",
    ],
    "cos225": "The index formulas and the three \"could we...\" questions in the practice come from your Heaps slides. Heap diagrams on the exam may come as a tree or as an array. This lesson shows how to move between the two, which you'll need for insert and remove in the next unit.",
    "blocks": [
        {"type": "h", "text": "Level by level"},
        {"type": "p", "text": "List a complete tree's nodes level by level, left to right (a level-order traversal), and put them in an array in that order. The root goes in index 0, its children in 1 and 2, their children in 3 to 6, and so on. Completeness guarantees there are no gaps, so every index up to `size - 1` holds a node."},
        {"type": "diagram", "kind": "heap", "state": "heap [90, 70, 80, 20, 60, 50, 10]",
         "files": {**HT, "Family.java": FAMILY}, "run": "Family", "line": 0},

        {"type": "h", "text": "Finding parents and children"},
        {"type": "p", "text": "With that layout, family relationships are arithmetic. For the node at index `i`:"},
        {"type": "list", "items": [
            "its **left child** is at `2 * i + 1`,",
            "its **right child** is at `2 * i + 2`,",
            "its **parent** is at `(i - 1) / 2` (integer division rounds down).",
            "A child index of `size` or more means that child doesn't exist.",
        ]},
        {"type": "code", "files": {**HT, "Family.java": FAMILY}, "run": "Family", "hide": ["HeapTools.java"]},
        {"type": "p", "text": "Your slides compare this with a hash function (unit 28): arithmetic turns a node into an array index. The difference is that here there are no collisions. It's a one-to-one mapping, because each position in a complete tree has exactly one index."},
        {"type": "note", "label": "In your slides", "text": "One slide says the heap \"maps using inorder\". The formulas on the same slide (left `2i + 1`, right `2i + 2`, parent `(i − 1) / 2`) are the level-by-level layout shown here: the root at 0, then each level left to right. An inorder traversal of this heap would start with 20, not 90."},
        {"type": "note", "label": "Starting at 1", "text": "Some books (including Princeton's *Algorithms*) leave index 0 empty and put the root at 1. Then the children of `k` are `2k` and `2k + 1`, and its parent is `k / 2`. Same idea, shifted by one. Check which version a question uses."},
        {"type": "p", "text": "Storing the heap this way saves the two child references per node, and it makes the next free spot easy to find: it's simply index `size`. That's what makes heap insertion O(log n) instead of the O(n) queue search unit 23 needed for linked complete trees."},

        {"type": "h", "text": "Checking heap order"},
        {"type": "p", "text": "Every node except the root has a parent, so a heap check is one loop: compare each `a[i]` with `a[(i - 1) / 2]`. That's O(n)."},

        {"type": "h", "text": "Practice"},
        {"type": "predict", "id": "harr-kids", "prompt": "The array is a max heap. What does this print?",
         "files": {"Kids.java": KIDS}, "run": "Kids",
         "choices": ["9 50\n81", "70 40\n95", "9 50\n77", "50 33\n81"],
         "answer": 0,
         "explain": "Index 3 holds 63. Its children are at 7 and 8 (9 and 50), and its parent is at (3 − 1) / 2 = 1, which holds 81."},
        {"type": "diagram", "kind": "heap", "state": "heap [95, 81, 77, 63, 70, 40, 12, 9, 50, 33]",
         "files": {**HT, "Draw.java": main_class("Draw", lines('int[] a = {95, 81, 77, 63, 70, 40, 12, 9, 50, 33};', 'System.out.println(HeapTools.show(a));'))},
         "run": "Draw", "caption": "The same array drawn as a tree, to check your answer."},
        {"type": "blanks", "id": "harr-check", "title": "Check heap order",
         "prompt": "Fill in the blanks so `isMaxHeap` returns `false` as soon as a value is bigger than its parent.",
         "files": {"Check.java": CHECK_BL}, "run": "Check", "output": "true\nfalse\nfalse",
         "blanks": {
             "parent": {"accept": ["(i - 1) / 2", "(i-1)/2"], "hint": "The parent of index `i`.",
                        "wrong": [{"answer": "i / 2", "why": "That's the parent formula when the root is at index 1. With the root at 0, index 2's parent would come out as 1 instead of 0, and the first heap is wrongly rejected."}]},
             "result": {"accept": ["false"], "hint": "A child bigger than its parent breaks heap order."},
         },
         "explain": "Compare each value with `a[(i - 1) / 2]`; one violation is enough to answer `false`."},
        {"type": "predict", "id": "harr-climb", "prompt": "Three questions from your slides. First: if we keep following parents, where do we end up? This starts at index 6 and repeats `i = (i - 1) / 2`, collecting the values it passes.",
         "files": {"Climb.java": CLIMB}, "run": "Climb",
         "choices": ["10 80 90", "10 50 80 90", "10 60 70 90", "10 80"],
         "answer": 0,
         "explain": "Index 6's parent is (6 − 1) / 2 = 2, and index 2's parent is (2 − 1) / 2 = 0. Every path of parents ends at index 0, the root, and takes at most as many steps as the tree's height."},
        {"type": "quiz", "id": "harr-incomplete",
         "question": "Second: could we store an **incomplete** tree in an array with the same formulas?",
         "choices": ["No: the formulas give wrong answers", "The formulas still work, but every missing node leaves an unused slot, so the array has gaps and `size` no longer says where the next node goes", "Yes, with no drawbacks", "Only if the tree is a search tree"],
         "answer": 1,
         "explain": "Each position still has its own index, but missing nodes waste their slots. A chain of right children would need about 2ⁿ slots for n nodes. Completeness is what makes the array compact."},
        {"type": "quiz", "id": "harr-three",
         "question": "Third: could this work for a tree where every node has up to **three** children?",
         "choices": ["No: only binary trees can be stored in arrays", "Yes: the children of `i` are at `3i + 1`, `3i + 2` and `3i + 3`, and the parent of `i` is at `(i − 1) / 3`", "Yes, with exactly the same formulas as before", "Only if the tree has three levels"],
         "answer": 1,
         "explain": "The root's children are 1, 2 and 3; index 1's children are 4, 5 and 6; and so on. The 2 in the binary formulas is simply the number of children per node."},
        {"type": "quiz", "id": "harr-next",
         "question": "A heap stored in an array holds 10 values (indexes 0 to 9). At which index does the next value go, and which index is its parent?",
         "choices": ["Index 10; parent at index 4", "Index 9; parent at index 4", "Index 10; parent at index 5", "Index 0; it becomes the new root"],
         "answer": 0,
         "explain": "The next free spot is index `size`, 10. Its parent is (10 − 1) / 2 = 4."},
        {"type": "quiz", "id": "harr-children-of",
         "question": "In a heap stored from index 0, where are the children of the node at index 3?",
         "choices": ["Indexes 4 and 5", "Indexes 7 and 8", "Indexes 6 and 7", "Indexes 5 and 6"],
         "answer": 1,
         "explain": "2 × 3 + 1 = 7 and 2 × 3 + 2 = 8."},
        {"type": "quiz", "id": "harr-parent-of",
         "question": "Where is the parent of the node at index 8?",
         "choices": ["Index 4", "Index 2", "Index 3", "Index 7"],
         "answer": 2,
         "explain": "(8 − 1) / 2 is 3 in integer division. Index 7 has the same parent: 6 / 2 = 3."},
        {"type": "quiz", "id": "harr-read",
         "question": "The heap is `[90, 70, 80, 20, 60]`. Which values are the children of 70?",
         "choices": ["20 and 60", "80 and 20", "90 and 80", "It has none"],
         "answer": 0,
         "explain": "70 is at index 1, so its children are at indexes 3 and 4."},
        {"type": "quiz", "id": "harr-why-array",
         "question": "Why can a heap be stored in an array with no wasted slots?",
         "choices": ["Because it's sorted", "Because heaps are small", "Because every value is unique", "Because it's complete: listed level by level, there are no gaps"],
         "answer": 3,
         "explain": "Completeness means each level is full before the next begins, and the last level fills from the left."},
    ],
    "sources": [ALGS4_24, OPENDSA_HEAPS],
}
