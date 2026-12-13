from sources import ALGS4_24, OPENDSA_HEAPS, PQ_API, COMPARABLE_API
from wshelp import step, guided, workshop, task
from tasks_stacks import given
from ds_code import EMPTY_COLLECTION, HEAP_FILES

H1 = """public class Heap {
    private int[] heap = new int[4];
    private int size = 0;

    public void insert(int value) {
        if (size == heap.length) {
            int[] bigger = new int[heap.length * 2];
            for (int i = 0; i < size; i++) {
                bigger[i] = heap[i];
            }
            heap = bigger;
        }
        heap[size] = value;
        int i = size;
        size++;
        while (i > 0 && heap[i] > heap[(i - 1) / 2]) {
            swap(i, (i - 1) / 2);
            i = (i - 1) / 2;
        }
    }

    private void swap(int i, int j) {
        int saved = heap[i];
        heap[i] = heap[j];
        heap[j] = saved;
    }

    @Override
    public String toString() {
        String result = "[";
        for (int i = 0; i < size; i++) {
            result += (i > 0 ? ", " : "") + heap[i];
        }
        return result + "]";
    }
}
"""
H2 = H1.replace("""    private void swap(int i, int j) {""", """    public int removeMax() {
        if (size == 0) {
            throw new EmptyCollectionException("heap");
        }
        int max = heap[0];
        size--;
        heap[0] = heap[size];
        int i = 0;
        while (true) {
            int left = 2 * i + 1;
            int right = 2 * i + 2;
            int largest = i;
            if (left < size && heap[left] > heap[largest]) {
                largest = left;
            }
            if (right < size && heap[right] > heap[largest]) {
                largest = right;
            }
            if (largest == i) {
                return max;
            }
            swap(i, largest);
            i = largest;
        }
    }

    public boolean isEmpty() {
        return size == 0;
    }

    private void swap(int i, int j) {""")
HT1 = """public class HeapTester {
    public static void main(String[] args) {
        Heap h = new Heap();
        for (int v : new int[] {5, 12, 3, 20, 8, 15}) {
            h.insert(v);
            System.out.println(h);
        }
    }
}
"""
HT2 = """public class HeapTester {
    public static void main(String[] args) {
        Heap h = new Heap();
        for (int v : new int[] {5, 12, 3, 20, 8, 15}) {
            h.insert(v);
        }
        System.out.println(h);
        System.out.println(h.removeMax() + " " + h);
        String rest = "";
        while (!h.isEmpty()) {
            rest += h.removeMax() + " ";
        }
        System.out.println(rest.trim());
        try {
            h.removeMax();
        } catch (EmptyCollectionException e) {
            System.out.println(e.getMessage());
        }
    }
}
"""
PAT = """public class Patient implements Comparable<Patient> {
    private String name;
    private int urgency;
    private int arrival;

    public Patient(String name, int urgency, int arrival) {
        this.name = name;
        this.urgency = urgency;
        this.arrival = arrival;
    }

    public String getName() {
        return name;
    }

    // "Smaller" means "seen first": higher urgency first, then earlier arrival.
    @Override
    public int compareTo(Patient other) {
        if (urgency != other.urgency) {
            return other.urgency - urgency;
        }
        return arrival - other.arrival;
    }

    @Override
    public String toString() {
        return name + "(" + urgency + ")";
    }
}
"""
P1 = """import java.util.PriorityQueue;

public class Triage {
    public static void main(String[] args) {
        PriorityQueue<Patient> waiting = new PriorityQueue<>();
        waiting.add(new Patient("Ana", 2, 1));
        waiting.add(new Patient("Ben", 5, 2));
        waiting.add(new Patient("Cy", 2, 3));
        waiting.add(new Patient("Dee", 4, 4));
        while (!waiting.isEmpty()) {
            System.out.println("seeing " + waiting.poll());
        }
    }
}
"""
ER = """import java.util.PriorityQueue;

public class ER {
    private PriorityQueue<Patient> waiting = new PriorityQueue<>();
    private int arrivals = 0;

    public void arrive(String name, int urgency) {
        arrivals++;
        waiting.add(new Patient(name, urgency, arrivals));
    }

    public String next() {
        if (waiting.isEmpty()) {
            return "nobody waiting";
        }
        return "seeing " + waiting.poll();
    }
}
"""
P2 = """public class Triage {
    public static void main(String[] args) {
        ER er = new ER();
        er.arrive("Ana", 2);
        er.arrive("Ben", 5);
        System.out.println(er.next());
        er.arrive("Cy", 2);
        er.arrive("Dee", 4);
        System.out.println(er.next());
        System.out.println(er.next());
        System.out.println(er.next());
        System.out.println(er.next());
    }
}
"""

LESSON = workshop(
    "ws-heap-ops", "Workshop: heaps at work",
    "Write a max heap from scratch, then use Java's heap-based `PriorityQueue` to run an emergency-room waiting list, and solve two \"largest\" problems with heaps.",
    ["Insert first, heapify up; remove the root, heapify down",
     "Use `PriorityQueue` with your own `Comparable` class",
     "Choose a heap when you repeatedly need the largest or smallest value"],
    guided("ws-u26-heap", "A max heap from scratch", "Write the whole heap of `int`s. Create `EmptyCollectionException` too: a `RuntimeException` whose constructor takes the collection's name and passes `\"The \" + collection + \" is empty.\"` to `super`.", [
        step("Insert", "In `Heap`, keep an `int[]` of 4 (doubling when full) and a `size`. `insert` places the value at index `size`, then swaps it up while it's bigger than its parent. Add a `toString` printing the array.",
             {"EmptyCollectionException.java": EMPTY_COLLECTION, "Heap.java": H1, "HeapTester.java": HT1}, "HeapTester",
             "[5]\n[12, 5]\n[12, 5, 3]\n[20, 12, 3, 5]\n[20, 12, 3, 5, 8]\n[20, 12, 15, 5, 8, 3]"),
        step("Remove the root", "Add `removeMax`: throw `EmptyCollectionException(\"heap\")` if empty; otherwise save the root, move the last value to the root, shrink `size`, and swap it down with its larger child while that child is bigger. Add `isEmpty`.",
             {"EmptyCollectionException.java": EMPTY_COLLECTION, "Heap.java": H2, "HeapTester.java": HT2}, "HeapTester",
             "[20, 12, 15, 5, 8, 3]\n20 [15, 12, 3, 5, 8]\n15 12 8 5 3\nThe heap is empty."),
    ]),
    guided("ws-u26-er", "An emergency-room waiting list", "Patients are seen by urgency (5 is most urgent), and patients with the same urgency in order of arrival. Java's `PriorityQueue` keeps them in a heap ordered by `compareTo`.", [
        step("Comparable patients", "Write `Patient` (name, urgency, arrival number) implementing `Comparable<Patient>`. `PriorityQueue` polls the **smallest** first, so `compareTo` must treat higher urgency as smaller: `other.urgency - urgency`, and for equal urgency, `arrival - other.arrival`. Add all four patients, then poll them.",
             {"Patient.java": PAT, "Triage.java": P1}, "Triage", "seeing Ben(5)\nseeing Dee(4)\nseeing Ana(2)\nseeing Cy(2)",
             hint="Ana and Cy are both urgency 2; Ana arrived first, so she's seen first."),
        step("A waiting room class", "Write `ER` with a private `PriorityQueue<Patient>` and an arrival counter. `arrive(name, urgency)` numbers each patient as they come in; `next()` polls, or returns `nobody waiting`. Patients now arrive while others are being seen.",
             {"Patient.java": PAT, "ER.java": ER, "Triage.java": P2}, "Triage",
             "seeing Ben(5)\nseeing Dee(4)\nseeing Ana(2)\nseeing Cy(2)\nnobody waiting"),
    ]),
    task("ws-u26-topk", "The k largest, with a small heap",
         "To find the `k` largest of many values without sorting them all, keep a **min** heap of at most `k` values: add each value, and if the heap grows past `k`, `poll()` its smallest. What's left is the `k` largest, for O(n log k) work. Write `TopK` with `public static String largest(int[] values, int k)` using a `PriorityQueue<Integer>`; at the end, poll the heap empty and join the values with spaces (they come out smallest first). `main` prints `largest({5, 1, 9, 3, 7, 8, 2}, 3)`.",
         {"TopK.java": """import java.util.PriorityQueue;

public class TopK {
    public static String largest(int[] values, int k) {
        PriorityQueue<Integer> heap = new PriorityQueue<>();
        for (int v : values) {
            heap.add(v);
            if (heap.size() > k) {
                heap.poll();
            }
        }
        String out = "";
        while (!heap.isEmpty()) {
            out += heap.poll() + " ";
        }
        return out.trim();
    }

    public static void main(String[] args) {
        System.out.println(largest(new int[] {5, 1, 9, 3, 7, 8, 2}, 3));
    }
}
"""}, "TopK", "7 8 9",
         tests={"CheckTopK.java": """public class CheckTopK {
    public static void main(String[] args) {
        System.out.println("[" + TopK.largest(new int[] {4, 4, 1}, 2) + "] [" + TopK.largest(new int[] {6}, 3) + "]");
    }
}
"""}, tests_run="CheckTopK", tests_output="[4 4] [6]",
         checks=[{"pattern": r"size\(\)\s*>\s*k", "message": "Keep the heap at no more than `k` values: poll when `size() > k`."}]),
    given(task("ws-u26-kth", "The k-th largest",
         "Write `Kth` with `public static int kthLargest(int[] values, int k)` using the lesson's `MaxHeap`: insert everything, call `removeMax()` `k - 1` times, then return `getMax()`. `main` prints the 1st, 2nd and 4th largest of `{12, 40, 7, 40, 25}` on one line. `MaxHeap` and `EmptyCollectionException` are already in the editor.",
         {"Kth.java": """public class Kth {
    public static int kthLargest(int[] values, int k) {
        MaxHeap heap = new MaxHeap();
        for (int v : values) {
            heap.insert(v);
        }
        for (int i = 0; i < k - 1; i++) {
            heap.removeMax();
        }
        return heap.getMax();
    }

    public static void main(String[] args) {
        int[] v = {12, 40, 7, 40, 25};
        System.out.println(kthLargest(v, 1) + " " + kthLargest(v, 2) + " " + kthLargest(v, 4));
    }
}
"""}, "Kth", "40 40 12",
         tests={"CheckKth.java": """public class CheckKth {
    public static void main(String[] args) {
        try {
            Kth.kthLargest(new int[] {1}, 2);
        } catch (EmptyCollectionException e) {
            System.out.println(e.getMessage());
        }
    }
}
"""}, tests_run="CheckKth", tests_output="The heap is empty."), HEAP_FILES),
    [ALGS4_24, OPENDSA_HEAPS, PQ_API, COMPARABLE_API],
)
