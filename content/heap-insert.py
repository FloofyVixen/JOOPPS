from sources import ALGS4_24, OPENDSA_HEAPS
from ds_code import HEAP_FILES, HEAP_HIDE, MAX_HEAP, EMPTY_COLLECTION, main_class, lines, doc

STEPS = """public class InsertSteps {
    // Shows each step of one insertion: place the value at the end, then swap it up.
    public static void insertShowingSteps(int[] heap, int size, int value) {
        heap[size] = value;
        int i = size;
        size++;
        System.out.println(show(heap, size));
        // Keep swapping with the parent while the new value is bigger. Stop on reaching
        // the
        // root (i == 0).
        while (i > 0 && heap[i] > heap[(i - 1) / 2]) {
            int parent = (i - 1) / 2;
            int saved = heap[i];
            heap[i] = heap[parent];
            heap[parent] = saved;
            i = parent;
            System.out.println(show(heap, size));
        }
    }

    public static String show(int[] a, int size) {
        String result = "heap [";
        for (int i = 0; i < size; i++) {
            result += (i > 0 ? ", " : "") + a[i];
        }
        return result + "]";
    }

    public static void main(String[] args) {
        int[] heap = new int[10];
        int[] start = {90, 70, 80, 20, 60, 50, 10};
        for (int i = 0; i < start.length; i++) {
            heap[i] = start[i];
        }
        insertShowingSteps(heap, 7, 85);
    }
}
"""
SEQ = main_class("Inserts", lines(
    'MaxHeap h = new MaxHeap();',
    'for (int v : new int[] {40, 70, 20, 90, 60}) {',
    '    // The heap is printed after each insert. Whatever order the values arrive',
    '    // in, the',
    '    // largest so far is at index 0.',
    '    h.insert(v);',
    '    System.out.println(h);',
    '}'))
T1 = main_class("HeapTrace", lines(
    'MaxHeap h = new MaxHeap();',
    'for (int v : new int[] {10, 30, 20, 50, 40}) {',
    '    h.insert(v);',
    '}',
    'System.out.println(h);'))
A1 = """public class Add95 {
    public static void main(String[] args) {
        int[] start = {88, 72, 60, 41, 70, 13, 5};
        MaxHeap h = new MaxHeap();
        String unheapified = "";
        for (int v : start) {
            h.insert(v);
            unheapified += v + " ";
        }
        h.insert(95);
        System.out.println(h);
        System.out.println(unheapified + "95");
    }
}
"""

LESSON = {
    "id": "heap-insert",
    "title": "Inserting: insert first, heapify later",
    "summary": "To insert into a heap, put the new value in the next free spot, which keeps the tree complete, then swap it up past any smaller parents. That's at most one swap per level: O(log n).",
    "goals": [
        "Insert into a max heap: place the value at the end, then heapify up",
        "Trace an insertion on both the tree and the array",
        "Explain why insertion is O(log n)",
    ],
    "cos225": "Straight from the final exam guide: \"How do we insert into a heap? Remember: insert first. Heapify later. How is heapify performed?\" and \"What does all of this say about its big O?\"",
    "blocks": [
        {"type": "h", "text": "Step 1: insert at the end"},
        {"type": "p", "text": "Completeness says the last level fills left to right, so there's exactly one place a new node can go: the next free spot. In the array, that's index `size`. Putting the value there keeps the tree complete, but it might break heap order: the new value could be bigger than its parent."},
        {"type": "h", "text": "Step 2: heapify up"},
        {"type": "p", "text": "To repair heap order, compare the new value with its parent. If it's bigger, swap them, and compare again from its new position. Stop when it's no bigger than its parent, or when it reaches the root. (This is also called sifting up, bubbling up, or, in Princeton's *Algorithms*, swimming.)"},
        {"type": "code", "files": {"InsertSteps.java": STEPS}, "run": "InsertSteps",
         "after": "The first line is the heap right after placing 85; each later line is after one more swap."},
        {"type": "diagram", "kind": "heap", "state": "heap [90, 70, 80, 20, 60, 50, 10, 85]", "files": {"InsertSteps.java": STEPS}, "run": "InsertSteps", "line": 0,
         "caption": "Insert first: 85 goes at index 7, the left child of 20. Heap order is broken there."},
        {"type": "diagram", "kind": "heap", "state": "heap [90, 85, 80, 70, 60, 50, 10, 20]", "files": {"InsertSteps.java": STEPS}, "run": "InsertSteps", "line": -1,
         "caption": "Heapify later: 85 swaps with 20, then with 70, and stops below 90."},
        {"type": "p", "text": "Only values on the path from the new spot up to the root ever move. Everything else stays put."},

        {"type": "h", "text": "The MaxHeap class"},
        {"type": "p", "text": "Here's a whole max heap of `int`s, which the next lesson finishes explaining. `insert` grows the array if needed, places the value, and calls `heapifyUp`. When the heap is empty, `removeMax` and `getMax` throw `EmptyCollectionException`, the textbook-style exception for an empty structure."},
        {"type": "code", "files": doc(HEAP_FILES), "show": False},
        {"type": "code", "files": {**HEAP_FILES, "Inserts.java": SEQ}, "run": "Inserts", "hide": HEAP_HIDE},

        {"type": "h", "text": "Big O"},
        {"type": "list", "items": [
            "Placing the value at index `size` is O(1).",
            "Heapifying up makes at most one swap per level, and a heap's height is ⌊log₂ n⌋ because it's complete. So insert is **O(log n)**, in every case, not just on average.",
            "Building a heap by inserting n values one at a time is therefore O(n log n).",
        ]},

        {"type": "h", "text": "Practice"},
        {"type": "trace", "id": "hins-trace", "kind": "heap",
         "prompt": "Insert 10, 30, 20, 50 and 40, in that order, into an empty max heap. Heapify up after each one.",
         "files": {**HEAP_FILES, "HeapTrace.java": T1}, "run": "HeapTrace", "hide": HEAP_HIDE,
         "question": "Which drawing shows the heap at the end?",
         "choices": ["heap [50, 40, 20, 10, 30]", "heap [50, 30, 20, 10, 40]", "heap [50, 40, 30, 20, 10]", "heap [10, 30, 20, 50, 40]"],
         "answer": 0,
         "explain": "10; 30 swaps above 10; 20 stays under 30. 50 goes under 10, swaps with 10, then with 30: [50, 30, 20, 10]. 40 goes under 30 and swaps with it: [50, 40, 20, 10, 30]. A heap isn't sorted: [50, 40, 30, 20, 10] is a heap too, but not the one this insertion order makes."},
        {"type": "answer", "id": "hins-95",
         "prompt": "The max heap `[88, 72, 60, 41, 70, 13, 5]` gets one more value, 95. Write the array after inserting it and heapifying up.",
         "files": {**HEAP_FILES, "Add95.java": A1}, "run": "Add95", "hide": HEAP_HIDE + ["Add95.java"], "line": 0, "label": "Array", "show_output": False,
         "mistakes": [{"line": 1, "why": "That's the array with 95 placed at the end but not heapified up. 95 is bigger than its parent, 41."}],
         "explain": "95 goes at index 7, under 41. It's bigger, so it swaps with 41, then 72, then 88, ending at the root: [95, 88, 60, 72, 70, 13, 5, 41]."},
        {"type": "quiz", "id": "hins-swaps",
         "question": "A max heap holds 1,000 values. At most how many swaps can one insert make?",
         "choices": ["1", "About 10", "About 500", "1,000"],
         "answer": 1,
         "explain": "At most one swap per level, and a complete tree with 1,000 nodes has height ⌊log₂ 1000⌋ = 9. So 9 swaps at most: O(log n)."},
        {"type": "quiz", "id": "hins-where-first",
         "question": "Where does a new value go first when it's inserted into a heap?",
         "choices": ["At the root", "In the next free spot at the end: index `size` of the array", "Wherever it fits in sorted order", "Under the smallest leaf"],
         "answer": 1,
         "explain": "Insert first: that's the only place that keeps the tree complete. Heapify later: then repair the heap order."},
        {"type": "quiz", "id": "hins-stop",
         "question": "When does heapify up stop?",
         "choices": ["After exactly one swap", "When the value reaches a leaf", "When the value is no bigger than its parent, or it has reached the root", "When the array is full"],
         "answer": 2,
         "explain": "Each swap moves the value up one level. Once its parent is at least as large, heap order holds again."},
        {"type": "quiz", "id": "hins-small",
         "question": "The max heap `[50, 30, 40]` gets a new value, 45. What is the array afterwards?",
         "choices": ["`[50, 45, 40, 30]`", "`[50, 30, 40, 45]`", "`[45, 50, 40, 30]`", "`[50, 40, 45, 30]`"],
         "answer": 0,
         "explain": "45 goes in at index 3, under 30. It's bigger than 30, so they swap. Its new parent is 50, which is bigger, so it stops."},
        {"type": "quiz", "id": "hins-cost",
         "question": "Why is inserting into a heap of n values O(log n)?",
         "choices": ["Because the array is searched", "Because every value is moved", "Because the heap is sorted afterwards", "Because the new value can only move up one path, and a complete tree's height is about log₂ n"],
         "answer": 3,
         "explain": "At most one swap per level, and there are only about log₂ n levels."},
    ],
    "sources": [ALGS4_24, OPENDSA_HEAPS],
}
