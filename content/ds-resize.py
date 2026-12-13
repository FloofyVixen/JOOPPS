from sources import ALGS4_13, ARRAYS_API, ARRAYLIST_API, EXCEPTIONS_TUT

INTLIST = """public class IntList {
    // data.length is the capacity (slots available). size is how many of them hold real
    // values.
    private int[] data;
    private int size;

    public IntList() {
        data = new int[2];
        size = 0;
    }

    public void add(int value) {
        // Full? Make room first, then add as usual.
        if (size == data.length) {
            grow();
        }
        data[size] = value;
        size++;
    }

    // Makes an array twice as big, copies the values across, and switches to it.
    private void grow() {
        int[] bigger = new int[data.length * 2];
        for (int i = 0; i < size; i++) {
            bigger[i] = data[i];
        }
        data = bigger;
    }

    public int get(int index) {
        // index >= size) { || Slots from size onwards exist in the array but hold no
        // real
        // values, so they are refused too.
        if (index < 0 || index >= size) {
            throw new IndexOutOfBoundsException("Index " + index + ", size " + size);
        }
        return data[index];
    }

    public int size() {
        return size;
    }

    public int capacity() {
        return data.length;
    }
}
"""
TESTER = """public class ListTester {
    public static void main(String[] args) {
        IntList list = new IntList();
        for (int i = 1; i <= 5; i++) {
            // Watch the capacity: it doubles each time the array is full (2, then 4,
            // then 8).
            list.add(i * 10);
            System.out.println("size " + list.size() + ", capacity " + list.capacity());
        }
        System.out.println(list.get(4));
    }
}
"""
TESTER2 = """public class ListTester {
    public static void main(String[] args) {
        IntList list = new IntList();
        for (int i = 1; i <= 5; i++) {
            list.add(i * 10);
        }
        System.out.println("capacity " + list.capacity());
        for (int i = 0; i < list.size(); i++) {
            System.out.print(list.get(i) + " ");
        }
        System.out.println();
    }
}
"""
BAD = """public class BadIndex {
    public static void main(String[] args) {
        IntList list = new IntList();
        list.add(7);
        System.out.println(list.get(0));
        System.out.println(list.get(1));  // only index 0 is in use
    }
}
"""

LESSON = {
    "id": "ds-resize",
    "title": "Resizing an array",
    "summary": "Make a list that never runs out of room: when the array is full, make a bigger one and copy everything across.",
    "goals": [
        "Tell size (values stored) from capacity (slots available)",
        "Grow a full array by doubling it and copying the values",
        "Reject bad indexes with an exception, the way Java's own lists do",
    ],
    "blocks": [
        {"type": "h", "text": "Size and capacity"},
        {"type": "p", "text": "A growable list keeps two numbers: its **size**, how many values it holds, and its **capacity**, how many slots its array has. While size is below capacity, `add` just fills the next slot. When they're equal, the array is full."},

        {"type": "h", "text": "Grow by doubling"},
        {"type": "p", "text": "An array can't get bigger, so the list makes a new, larger array, copies the values over, and switches its field to the new array. The old one is no longer referenced, and Java reclaims its memory automatically. Doubling the size each time (as Princeton's *Algorithms* textbook does) means copies happen rarely: a list that grows to a million values copies only about twenty times."},
        {"type": "code", "files": {"IntList.java": INTLIST, "ListTester.java": TESTER}, "run": "ListTester"},
        {"type": "list", "items": [
            "`grow()` is `private`: it's a helper only the list uses. Outside code just calls `add` and never needs to know the array was replaced.",
            "Capacity goes 2, 2, 4, 4, 8. It doubles only on the adds that find the array full.",
            "`data = bigger;` is the switch. From then on, the field refers to the new array.",
        ]},

        {"type": "h", "text": "Refusing a bad index"},
        {"type": "p", "text": "Slots beyond `size` exist in the array but hold no real values, so `get` must refuse them, even though the array itself wouldn't complain. `throw new IndexOutOfBoundsException(...)` stops the method and reports the problem, just as Java's `ArrayList` does. The message you pass becomes part of the stack trace:"},
        {"type": "code", "files": {"IntList.java": INTLIST, "BadIndex.java": BAD}, "run": "BadIndex", "expect": "runtime",
         "after": "The array has 2 slots, so `data[1]` would have quietly returned 0, a value that was never added. The exception points at the real problem instead: the tester asked for index 1 in a list of size 1."},

        {"type": "h", "text": "Practice"},
        {"type": "blanks", "id": "resize-grow", "title": "Write grow",
         "prompt": "Finish `grow`: make a new array twice as big, copy the values, and switch to it.",
         "files": {"IntList.java": INTLIST.replace("""        int[] bigger = new int[data.length * 2];
        for (int i = 0; i < size; i++) {
            bigger[i] = data[i];
        }
        data = bigger;""", """        int[] bigger = new int[[[cap]]];
        for (int i = 0; i < size; i++) {
            [[copy]];
        }
        [[swap]];"""), "ListTester.java": TESTER2},
         "run": "ListTester",
         "output": "capacity 8\n10 20 30 40 50",
         "blanks": {
             "cap": {"accept": ["data.length * 2", "2 * data.length"], "hint": "Twice the current capacity.",
                     "wrong": [{"answer": "data.length + 1", "why": "This works, but the capacity only creeps up by one (2, 3, 4, 5), so every add after the first two triggers a full copy of the array. Doubling keeps copies rare."}]},
             "copy": {"accept": ["bigger[i] = data[i]"], "hint": "Copy slot `i` from the old array into the new one.",
                      "wrong": [{"answer": "data[i] = bigger[i]", "why": "That copies the wrong way: from the new, empty array into the old one, wiping out your values with 0s."}]},
             "swap": {"accept": ["data = bigger"], "hint": "Make the field refer to the new array.",
                      "wrong": [{"answer": "bigger = data", "why": "That points the local variable back at the old array, so the field still refers to the full one and the next write runs off its end."}]},
         },
         "explain": "Make a new array, copy each value into it, then point the field at it."},
        {"type": "quiz", "id": "resize-cap",
         "question": "An `IntList` starts with capacity 2 and doubles when full. After 9 `add` calls, what is its capacity?",
         "choices": ["9", "10", "16", "18"],
         "answer": 2,
         "explain": "It grows 2 → 4 (3rd add) → 8 (5th add) → 16 (9th add). Size is 9; capacity is 16."},
        {"type": "quiz", "id": "resize-size-cap",
         "question": "An `IntList` has `size` 3 and `data.length` 4. What do those two numbers mean?",
         "choices": ["It holds 3 values and has room for 4 before it must grow", "It holds 4 values and 3 of them are zero", "It has grown 3 times", "It holds 7 values"],
         "answer": 0,
         "explain": "Size counts the values stored. Capacity is the length of the array behind them."},
        {"type": "quiz", "id": "resize-why-double",
         "question": "Why does `grow` double the array instead of adding one slot?",
         "choices": ["Doubling uses less memory", "Arrays can only have even lengths", "Every grow copies all the values, so growing rarely (by doubling) means far less copying than growing on every add", "It makes `get` faster"],
         "answer": 2,
         "explain": "Adding one slot at a time would copy the whole list on every single `add`. With doubling, most adds copy nothing."},
        {"type": "quiz", "id": "resize-get-check",
         "question": "`size` is 3 and the array's length is 4. Why does `get(3)` throw an exception, when the array does have an index 3?",
         "choices": ["Because index 3 is odd", "Because that slot isn't in use: only indexes 0 to `size − 1` hold real values", "Because the array is full", "It doesn't throw; it returns 0"],
         "answer": 1,
         "explain": "The spare capacity is an implementation detail. Returning the 0 that happens to be there would look like a real value."},
        {"type": "quiz", "id": "resize-old-array",
         "question": "After `grow` runs `data = bigger;`, what has happened to the old, smaller array?",
         "choices": ["It's still used for the first half of the values", "It was made longer", "Both arrays are kept and searched in turn", "Nothing refers to it any more; its values were copied into the new array, which `data` now refers to"],
         "answer": 3,
         "explain": "An array can't change length, so growing means replacing it. Java reclaims the old one once nothing refers to it."},
    ],
    "sources": [ALGS4_13, ARRAYS_API, ARRAYLIST_API, EXCEPTIONS_TUT],
}
