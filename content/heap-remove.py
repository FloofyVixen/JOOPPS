from sources import ALGS4_24, OPENDSA_HEAPS, PQ_API
from ds_code import HEAP_FILES, HEAP_HIDE, main_class, lines

STEPS = """public class RemoveSteps {
    public static String show(int[] a, int size) {
        String result = "heap [";
        for (int i = 0; i < size; i++) {
            result += (i > 0 ? ", " : "") + a[i];
        }
        return result + "]";
    }

    public static void main(String[] args) {
        int[] heap = {90, 85, 80, 70, 60, 50, 10, 20};
        int size = 8;
        // The root is the value to remove. The last value takes its place, and the heap gets one shorter.
        int max = heap[0];
        size--;
        heap[0] = heap[size];
        System.out.println(show(heap, size));
        int i = 0;
        while (true) {
            int left = 2 * i + 1;
            int right = 2 * i + 2;
            // Find the largest of this node and its (up to two) children.
            int largest = i;
            if (left < size && heap[left] > heap[largest]) {
                largest = left;
            }
            if (right < size && heap[right] > heap[largest]) {
                largest = right;
            }
            // Neither child is bigger, so heap order is restored.
            if (largest == i) {
                break;
            }
            int saved = heap[i];
            heap[i] = heap[largest];
            heap[largest] = saved;
            i = largest;
            System.out.println(show(heap, size));
        }
        System.out.println("removed " + max);
    }
}
"""
DRAIN = main_class("Drain", lines(
    'MaxHeap h = new MaxHeap();',
    'for (int v : new int[] {40, 70, 20, 90, 60, 30}) {',
    '    h.insert(v);',
    '}',
    'String out = "";',
    'while (!h.isEmpty()) {',
    '    out += h.removeMax() + " ";  // each call removes the largest value that is left',
    '}',
    'System.out.println(out.trim());',
    'h.removeMax();  // the heap is empty now, so this throws EmptyCollectionException'))
PQ = """import java.util.PriorityQueue;

public class JavaHeap {
    public static void main(String[] args) {
        // Java's PriorityQueue is a min heap: peek and poll give the smallest value, not the largest.
        PriorityQueue<Integer> pq = new PriorityQueue<>();
        for (int v : new int[] {40, 70, 20, 90, 60}) {
            pq.add(v);
        }
        System.out.println(pq.peek());
        String out = "";
        while (!pq.isEmpty()) {
            out += pq.poll() + " ";
        }
        System.out.println(out.trim());
    }
}
"""
T1 = main_class("RemoveTrace", lines(
    'MaxHeap h = new MaxHeap();',
    'for (int v : new int[] {80, 50, 70, 10, 40, 60}) {',
    '    h.insert(v);',
    '}',
    'h.removeMax();',
    'System.out.println(h);'))
A1 = main_class("TwoRemoves", lines(
    'MaxHeap h = new MaxHeap();',
    'for (int v : new int[] {95, 88, 60, 72, 70, 13, 5, 41}) {',
    '    h.insert(v);',
    '}',
    'h.removeMax();',
    'h.removeMax();',
    'System.out.println(h);'))
BL = """public class Sink {
    public static void heapifyDown(int[] heap, int size, int i) {
        while (true) {
            int left = [[left]];
            int right = left + 1;
            int largest = i;
            if (left < size && heap[left] > heap[largest]) {
                largest = left;
            }
            if (right < size && heap[right] > heap[[[cmp]]]) {
                largest = right;
            }
            if (largest == i) {
                return;
            }
            int saved = heap[i];
            heap[i] = heap[largest];
            heap[largest] = saved;
            i = [[next]];
        }
    }

    public static void main(String[] args) {
        int[][] tests = {{10, 70, 80, 50, 40, 60, 75}, {10, 80, 70, 50, 40, 60}};
        for (int[] heap : tests) {
            heapifyDown(heap, heap.length, 0);
            String out = "";
            for (int v : heap) {
                out += v + " ";
            }
            System.out.println(out.trim());
        }
    }
}
"""
ITEMS = [
    ("`insert`", "O(log n)", "Place at the end, then at most one swap per level going up."),
    ("`removeMax`", "O(log n)", "Move the last value to the root, then at most one swap per level going down."),
    ("`getMax` (look at the root)", "O(1)", "It's always at index 0."),
    ("Searching a heap for an arbitrary value", "O(n)", "Heap order says nothing about left versus right, so you may have to look everywhere."),
    ("Removing every value, one `removeMax` at a time (heap sort)", "O(n log n)", "n removals at O(log n) each."),
]

LESSON = {
    "id": "heap-remove",
    "title": "Removing the root, then heapify down",
    "summary": "A heap only ever removes its root, the largest value. Move the last value into the root's place, then swap it down past larger children until heap order holds again. That's O(log n) too.",
    "goals": [
        "Remove the root from a max heap and heapify down",
        "Explain why the value always swaps with its larger child",
        "Give the big O of every heap operation, and defend it",
        "Use Java's `PriorityQueue`",
    ],
    "cos225": "The final exam guide: \"How do we remove the root from the heap? Heap removal does not take place anywhere else... But do remember heapify again. What does all of this say about its big O?\"",
    "blocks": [
        {"type": "h", "text": "Removing the root"},
        {"type": "p", "text": "The root holds the largest value, which is the one a heap exists to hand out. Taking it out leaves a hole at the top, and the tree must stay complete, so the node that disappears has to be the **last** one. The fix:"},
        {"type": "list", "items": [
            "Save the root's value to return.",
            "Move the **last** value (index `size - 1`) into the root, and shrink the size by one. The tree is complete again.",
            "**Heapify down**: while the moved value is smaller than one of its children, swap it with the **larger** child. Stop when it's at least both children, or it's a leaf. (Princeton calls this sinking.)",
        ]},
        {"type": "code", "files": {"RemoveSteps.java": STEPS}, "run": "RemoveSteps",
         "after": "The first line is right after moving 20 into the root; each line after it is one swap."},
        {"type": "diagram", "kind": "heap", "state": "heap [20, 85, 80, 70, 60, 50, 10]", "files": {"RemoveSteps.java": STEPS}, "run": "RemoveSteps", "line": 0,
         "caption": "90 is removed and the last value, 20, takes its place. Heap order is broken at the root."},
        {"type": "diagram", "kind": "heap", "state": "heap [85, 70, 80, 20, 60, 50, 10]", "files": {"RemoveSteps.java": STEPS}, "run": "RemoveSteps", "line": -2,
         "caption": "20 swaps with 85 (the larger of 85 and 80), then with 70 (the larger of 70 and 60), and stops at a leaf."},
        {"type": "p", "text": "Why the **larger** child? Whatever moves up becomes the parent of the other child. If 80 had moved up instead of 85, 80 would sit above 85, breaking heap order again. The larger child is the only one that can be the parent of both."},

        {"type": "h", "text": "In the MaxHeap class"},
        {"type": "p", "text": "`removeMax` and `heapifyDown` in last lesson's `MaxHeap` do exactly this. Removing until the heap is empty gives the values from largest to smallest; one more removal throws `EmptyCollectionException`:"},
        {"type": "code", "files": {**HEAP_FILES, "Drain.java": DRAIN}, "run": "Drain", "hide": HEAP_HIDE, "expect": "runtime",
         "after": "Inserting n values and then removing them all is a sorting algorithm, **heap sort**. A max heap hands the values back largest first, so they come out in descending order. Each of the n inserts and n removals is O(log n), so the whole sort is O(n log n), the same growth rate as quick sort and merge sort."},

        {"type": "h", "text": "Big O"},
        {"type": "match", "id": "hrem-bigo", "prompt": "Match each max heap operation with its big O.",
         "options": ["O(1)", "O(log n)", "O(n)", "O(n log n)"],
         "items": [{"text": t, "answer": a, "why": w} for t, a, w in ITEMS],
         "explain": "Insert and remove each walk one path between the root and a leaf, and a complete tree's height is about log₂ n."},

        {"type": "h", "text": "Java's PriorityQueue"},
        {"type": "p", "text": "Java's `PriorityQueue` is a heap, but a **min** heap: `poll()` removes the **smallest** value. `add` and `poll` are O(log n); `peek` is O(1)."},
        {"type": "code", "files": {"JavaHeap.java": PQ}, "run": "JavaHeap"},

        {"type": "h", "text": "Practice"},
        {"type": "trace", "id": "hrem-trace", "kind": "heap",
         "prompt": "The heap is built by inserting 80, 50, 70, 10, 40, 60 (which gives `[80, 50, 70, 10, 40, 60]`). Then `removeMax` runs once.",
         "files": {**HEAP_FILES, "RemoveTrace.java": T1}, "run": "RemoveTrace", "hide": HEAP_HIDE,
         "question": "Which drawing shows the heap after the removal?",
         "choices": ["heap [70, 50, 60, 10, 40]", "heap [60, 50, 70, 10, 40]", "heap [70, 60, 50, 10, 40]", "heap [50, 70, 60, 10, 40]"],
         "answer": 0,
         "explain": "80 is removed and the last value, 60, moves to the root. Its children are 50 and 70; it swaps with the larger, 70. At index 2 it has no children left, so it stops."},
        {"type": "answer", "id": "hrem-two",
         "prompt": "The max heap `[95, 88, 60, 72, 70, 13, 5, 41]` has its root removed twice. Write the array afterwards.",
         "files": {**HEAP_FILES, "TwoRemoves.java": A1}, "run": "TwoRemoves", "hide": HEAP_HIDE + ["TwoRemoves.java"], "label": "Array", "show_output": False,
         "mistakes": [{"answer": "88 72 60 41 70 13 5", "why": "That's after one removal. Remove the root again: 5 moves up and sinks."}],
         "explain": "First removal: 41 moves to the root and sinks past 88 and 72: [88, 72, 60, 41, 70, 13, 5]. Second: 5 moves to the root and sinks past 72 (larger than 60), then 70 (larger than 41): [72, 70, 60, 41, 5, 13]."},
        {"type": "blanks", "id": "hrem-sink", "title": "Heapify down",
         "prompt": "Fill in the blanks in `heapifyDown`. Each test array starts with 10 at the root, out of place.",
         "files": {"Sink.java": BL}, "run": "Sink", "output": "80 70 75 50 40 60 10\n80 50 70 10 40 60",
         "blanks": {
             "left": {"accept": ["2 * i + 1", "2*i+1", "i * 2 + 1"], "hint": "The left child of index `i`.",
                      "wrong": [{"answer": "2 * i", "why": "That's the formula for heaps whose root is at index 1. Here the root's left child would come out as index 0, the root itself."}]},
             "cmp": {"accept": ["largest"], "hint": "Compare with the biggest value found so far, not with `i`.",
                     "wrong": [{"answer": "i", "why": "Then the right child wins whenever it beats the parent, even if the left child is larger still, and the larger child ends up below the smaller one."}]},
             "next": {"accept": ["largest"], "hint": "Follow the value down to where it moved.",
                      "wrong": [{"answer": "left", "why": "If the swap went right, the moved value isn't at `left`, so the loop keeps fixing the wrong subtree."}]},
         },
         "explain": "Find the larger child (comparing against `largest`), swap if it beats the parent, and continue from the child's index."},
        {"type": "quiz", "id": "hrem-only-root",
         "question": "Which value can be removed from a heap?",
         "choices": ["Any value", "Only the last one", "Only the root", "Only a leaf"],
         "answer": 2,
         "explain": "A heap exists to hand out its largest value. As the exam guide puts it, heap removal doesn't take place anywhere else."},
        {"type": "quiz", "id": "hrem-what-moves",
         "question": "After the root is taken out, which value is moved into its place?",
         "choices": ["The last value in the heap", "The larger child", "The smaller child", "A zero"],
         "answer": 0,
         "explain": "Removing the last node is the only removal that keeps the tree complete, so its value goes to the root, and heapify down repairs the order."},
        {"type": "quiz", "id": "hrem-which-child",
         "question": "During heapify down, which child does an out-of-place value swap with?",
         "choices": ["Always the left child", "Always the right child", "The smaller child", "The larger child"],
         "answer": 3,
         "explain": "Whichever value moves up becomes the parent of the other child, so it has to be the larger of the two."},
        {"type": "quiz", "id": "hrem-small",
         "question": "The max heap `[50, 45, 40, 30]` has its root removed. What is the array afterwards?",
         "choices": ["`[45, 40, 30]`", "`[45, 30, 40]`", "`[30, 45, 40]`", "`[40, 45, 30]`"],
         "answer": 1,
         "explain": "30, the last value, moves to the root: `[30, 45, 40]`. It then swaps with its larger child, 45."},
        {"type": "quiz", "id": "hrem-pq",
         "question": "`pq` is a Java `PriorityQueue<Integer>` holding 40, 70 and 20. What does `pq.poll()` return?",
         "choices": ["70", "40", "20", "`null`"],
         "answer": 2,
         "explain": "Java's `PriorityQueue` is a min heap: the smallest value comes out first."},
    ],
    "sources": [ALGS4_24, OPENDSA_HEAPS, PQ_API],
}
