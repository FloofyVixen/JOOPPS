"""Write-it-yourself tasks for unit 26, heap operations. Compiled and run by build.py."""
from tasks_classes import task
from tasks_stacks import given
from ds_code import HEAP_FILES, EMPTY_COLLECTION

H_NOTE = "`MaxHeap` and `EmptyCollectionException` from the lessons are already in the editor."

MINHEAP_INSERT = """public class MinHeap {
    private int[] heap = new int[8];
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
        while (i > 0 && heap[i] < heap[(i - 1) / 2]) {
            int parent = (i - 1) / 2;
            int saved = heap[i];
            heap[i] = heap[parent];
            heap[parent] = saved;
            i = parent;
        }
    }

    public int getMin() {
        if (size == 0) {
            throw new EmptyCollectionException("heap");
        }
        return heap[0];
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
REMOVE_MIN = MINHEAP_INSERT.replace("""    public int getMin() {""", """    public int removeMin() {
        if (size == 0) {
            throw new EmptyCollectionException("heap");
        }
        int min = heap[0];
        size--;
        heap[0] = heap[size];
        int i = 0;
        while (true) {
            int left = 2 * i + 1;
            int right = 2 * i + 2;
            int smallest = i;
            if (left < size && heap[left] < heap[smallest]) {
                smallest = left;
            }
            if (right < size && heap[right] < heap[smallest]) {
                smallest = right;
            }
            if (smallest == i) {
                return min;
            }
            int saved = heap[i];
            heap[i] = heap[smallest];
            heap[smallest] = saved;
            i = smallest;
        }
    }

    public boolean isEmpty() {
        return size == 0;
    }

    public int getMin() {""")

INSERT = [
    given(task("w-hins-min", "A min heap's insert",
         "Write `MinHeap`: an `int[]` of 8 that doubles when full, a `size`, and `insert(int)` that places the value at the end and heapifies **up** while it's **smaller** than its parent. Add `getMin()` (throw `new EmptyCollectionException(\"heap\")` when empty) and a `toString` that prints the array like `[1, 3, 2]`. `MinTester` inserts 40, 70, 20, 90, 10 and prints the heap and `getMin()`. `EmptyCollectionException` is already in the editor.",
         {"MinHeap.java": MINHEAP_INSERT, "MinTester.java": """public class MinTester {
    public static void main(String[] args) {
        MinHeap h = new MinHeap();
        for (int v : new int[] {40, 70, 20, 90, 10}) {
            h.insert(v);
        }
        System.out.println(h + " " + h.getMin());
    }
}
"""}, "MinTester", "[10, 20, 40, 90, 70] 10",
         tests={"CheckMinHeap.java": """public class CheckMinHeap {
    public static void main(String[] args) {
        MinHeap h = new MinHeap();
        try {
            h.getMin();
        } catch (EmptyCollectionException e) {
            System.out.println(e.getMessage());
        }
        for (int v = 20; v >= 1; v--) {
            h.insert(v);
        }
        System.out.println(h.getMin());
    }
}
"""}, tests_run="CheckMinHeap", tests_output="The heap is empty.\n1"), {"EmptyCollectionException.java": EMPTY_COLLECTION}),

    task("w-hins-swaps", "Count the swaps",
         "Write `SwapCount` with `public static int insertSwaps(int[] heap, int size, int value)`: insert `value` into the max heap stored in the first `size` slots of `heap` (which has room for one more), heapify up, and return how many swaps it took. `main` prints the swaps for inserting 85 into `{90, 70, 80, 20, 60, 50, 10, 0}` with size 7, and for inserting 5 into a fresh copy.",
         {"SwapCount.java": """public class SwapCount {
    public static int insertSwaps(int[] heap, int size, int value) {
        heap[size] = value;
        int i = size;
        int swaps = 0;
        while (i > 0 && heap[i] > heap[(i - 1) / 2]) {
            int parent = (i - 1) / 2;
            int saved = heap[i];
            heap[i] = heap[parent];
            heap[parent] = saved;
            i = parent;
            swaps++;
        }
        return swaps;
    }

    public static void main(String[] args) {
        System.out.println(insertSwaps(new int[] {90, 70, 80, 20, 60, 50, 10, 0}, 7, 85));
        System.out.println(insertSwaps(new int[] {90, 70, 80, 20, 60, 50, 10, 0}, 7, 5));
    }
}
"""}, "SwapCount", "2\n0",
         tests={"CheckSwaps.java": """public class CheckSwaps {
    public static void main(String[] args) {
        System.out.println(SwapCount.insertSwaps(new int[] {9, 5, 8, 1, 0}, 4, 100) + " " + SwapCount.insertSwaps(new int[] {0}, 0, 7));
    }
}
"""}, tests_run="CheckSwaps", tests_output="2 0"),
]

REMOVE = [
    given(task("w-hrem-sort", "Heap sort",
         "Write `HeapSort` with `public static int[] sortDescending(int[] values)`: insert every value into a `MaxHeap`, then fill a new array by calling `removeMax()` until the heap is empty. `main` prints the sorted result of `{31, 4, 15, 92, 65, 35}` with `java.util.Arrays.toString`. " + H_NOTE,
         {"HeapSort.java": """import java.util.Arrays;

public class HeapSort {
    public static int[] sortDescending(int[] values) {
        MaxHeap heap = new MaxHeap();
        for (int v : values) {
            heap.insert(v);
        }
        int[] sorted = new int[values.length];
        for (int i = 0; i < sorted.length; i++) {
            sorted[i] = heap.removeMax();
        }
        return sorted;
    }

    public static void main(String[] args) {
        System.out.println(Arrays.toString(sortDescending(new int[] {31, 4, 15, 92, 65, 35})));
    }
}
"""}, "HeapSort", "[92, 65, 35, 31, 15, 4]",
         tests={"CheckHeapSort.java": """import java.util.Arrays;

public class CheckHeapSort {
    public static void main(String[] args) {
        System.out.println(Arrays.toString(HeapSort.sortDescending(new int[] {})) + Arrays.toString(HeapSort.sortDescending(new int[] {2, 2, 1, 3})));
    }
}
"""}, tests_run="CheckHeapSort", tests_output="[][3, 2, 2, 1]"), HEAP_FILES),

    given(task("w-hrem-min", "A min heap's remove",
         "`MinHeap` from the last task is in the editor. Add `removeMin()`: save the root, move the last value to the root, shrink `size`, then heapify **down**, swapping with the **smaller** child while that child is smaller. Throw `EmptyCollectionException(\"heap\")` when empty. Add `isEmpty()` too. `DrainTester` inserts 40, 70, 20, 90, 10, 60 and removes everything onto one line.",
         {"MinHeap.java": REMOVE_MIN, "DrainTester.java": """public class DrainTester {
    public static void main(String[] args) {
        MinHeap h = new MinHeap();
        for (int v : new int[] {40, 70, 20, 90, 10, 60}) {
            h.insert(v);
        }
        String out = "";
        while (!h.isEmpty()) {
            out += h.removeMin() + " ";
        }
        System.out.println(out.trim());
    }
}
"""}, "DrainTester", "10 20 40 60 70 90",
         tests={"CheckDrain.java": """public class CheckDrain {
    public static void main(String[] args) {
        MinHeap h = new MinHeap();
        h.insert(3);
        System.out.println(h.removeMin() + " " + h.isEmpty());
        try {
            h.removeMin();
        } catch (EmptyCollectionException e) {
            System.out.println(e.getMessage());
        }
    }
}
"""}, tests_run="CheckDrain", tests_output="3 true\nThe heap is empty."), {"EmptyCollectionException.java": EMPTY_COLLECTION, "MinHeap.java": MINHEAP_INSERT}),

    task("w-hrem-pq", "The three smallest with PriorityQueue",
         "Write `Smallest` with `public static String smallest(int[] values, int k)`: add every value to a `java.util.PriorityQueue<Integer>` (a min heap), then `poll()` `k` times (or until it's empty), joining the results with spaces. `main` prints `smallest({42, 7, 19, 3, 88, 25}, 3)`.",
         {"Smallest.java": """import java.util.PriorityQueue;

public class Smallest {
    public static String smallest(int[] values, int k) {
        PriorityQueue<Integer> pq = new PriorityQueue<>();
        for (int v : values) {
            pq.add(v);
        }
        String out = "";
        for (int i = 0; i < k && !pq.isEmpty(); i++) {
            out += pq.poll() + " ";
        }
        return out.trim();
    }

    public static void main(String[] args) {
        System.out.println(smallest(new int[] {42, 7, 19, 3, 88, 25}, 3));
    }
}
"""}, "Smallest", "3 7 19",
         tests={"CheckSmallest.java": """public class CheckSmallest {
    public static void main(String[] args) {
        System.out.println("[" + Smallest.smallest(new int[] {5, 1}, 4) + "]");
    }
}
"""}, tests_run="CheckSmallest", tests_output="[1 5]",
         checks=[{"pattern": r"PriorityQueue", "message": "Use a `PriorityQueue`."}]),
]

TASKS = {"heap-insert": INSERT, "heap-remove": REMOVE}
