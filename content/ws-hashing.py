from sources import ALGS4_34, STRING_API, OBJECT_API
from wshelp import step, guided, workshop, task
from ds_code import LINEAR_NODE, NODE, CHAIN_TABLE

S1 = """public class StringSet {
    private LinearNode<String>[] table;
    private int count;

    @SuppressWarnings("unchecked")
    public StringSet(int capacity) {
        table = (LinearNode<String>[]) new LinearNode[capacity];
    }

    private int slot(String key) {
        return Math.floorMod(key.hashCode(), table.length);
    }

    public boolean contains(String key) {
        for (LinearNode<String> n = table[slot(key)]; n != null; n = n.getNext()) {
            if (n.getElement().equals(key)) {
                return true;
            }
        }
        return false;
    }

    public void add(String key) {
        if (contains(key)) {
            return;
        }
        LinearNode<String> node = new LinearNode<>(key);
        node.setNext(table[slot(key)]);
        table[slot(key)] = node;
        count++;
    }

    public int size() {
        return count;
    }
}
"""
S2 = S1.replace("""    public int size() {""", """    public int capacity() {
        return table.length;
    }

    public int size() {""").replace("""        LinearNode<String> node = new LinearNode<>(key);
        node.setNext(table[slot(key)]);
        table[slot(key)] = node;
        count++;
    }""", """        LinearNode<String> node = new LinearNode<>(key);
        node.setNext(table[slot(key)]);
        table[slot(key)] = node;
        count++;
        if ((double) count / table.length > 0.75) {
            resize();
        }
    }

    // Twice the slots; every key is re-inserted, since its slot depends on the
    // capacity.
    @SuppressWarnings("unchecked")
    private void resize() {
        LinearNode<String>[] old = table;
        table = (LinearNode<String>[]) new LinearNode[old.length * 2];
        for (LinearNode<String> head : old) {
            for (LinearNode<String> n = head; n != null; n = n.getNext()) {
                LinearNode<String> moved = new LinearNode<>(n.getElement());
                moved.setNext(table[slot(n.getElement())]);
                table[slot(n.getElement())] = moved;
            }
        }
    }""")
T1 = """public class SetTester {
    public static void main(String[] args) {
        StringSet set = new StringSet(4);
        for (String w : "the cat and the hat and the bat".split(" ")) {
            set.add(w);
        }
        System.out.println(set.size() + " " + set.contains("hat") + " " + set.contains("rat"));
    }
}
"""
T2 = """public class SetTester {
    public static void main(String[] args) {
        StringSet set = new StringSet(4);
        String[] words = "one two three four five six seven eight nine ten".split(" ");
        for (String w : words) {
            set.add(w);
            System.out.println(set.size() + " keys, " + set.capacity() + " slots");
        }
        boolean all = true;
        for (String w : words) {
            all = all && set.contains(w);
        }
        System.out.println(all);
    }
}
"""
D1 = """public class Repeats {
    public static String firstRepeat(String[] words) {
        StringSet seen = new StringSet(16);
        for (String w : words) {
            if (seen.contains(w)) {
                return w;
            }
            seen.add(w);
        }
        return "none";
    }

    public static void main(String[] args) {
        System.out.println(firstRepeat("it was the best of times it was".split(" ")));
        System.out.println(firstRepeat("no repeats here".split(" ")));
    }
}
"""
D2 = D1.replace("""    public static void main""", """    public static int distinct(String[] words) {
        StringSet seen = new StringSet(16);
        for (String w : words) {
            seen.add(w);
        }
        return seen.size();
    }

    public static void main""").replace("""        System.out.println(firstRepeat("no repeats here".split(" ")));""", """        System.out.println(firstRepeat("no repeats here".split(" ")));
        System.out.println(distinct("to be or not to be that is the question".split(" ")));""")

LESSON = workshop(
    "ws-hashing", "Workshop: hash tables",
    "Build a set of strings on a chained hash table that grows as it fills, use it to find repeats in O(n), and solve two classic problems with hashing.",
    ["Implement separate chaining with `LinearNode`",
     "Resize a table and re-insert every key",
     "Replace an O(n²) pairwise check with an O(n) pass using a hash table"],
    guided("ws-u28-set", "A set of strings", "A set stores each key once. Build it on an array of linked chains. Create `LinearNode<T>` too.", [
        step("Add and contains", "Write `StringSet` with an array of `LinearNode<String>` chains (Java can't create a generic array directly, so create a `LinearNode[]` and cast, as the code shows) and a `count`. `slot(key)` is `Math.floorMod(key.hashCode(), table.length)`. `contains` walks one chain comparing with `equals`; `add` does nothing if the key is there, otherwise adds a node at the head of its chain.",
             {"LinearNode.java": LINEAR_NODE, "StringSet.java": S1, "SetTester.java": T1}, "SetTester", "5 true false",
             hint="`the` and `and` appear more than once, but a set keeps one of each: the, cat, and, hat, bat."),
        step("Grow when crowded", "After adding, if the load factor (keys ÷ slots) is over 0.75, call `resize()`: make an array twice as big and re-insert every key from every old chain into its **new** slot. Add `capacity()` to watch it grow.",
             {"LinearNode.java": LINEAR_NODE, "StringSet.java": S2, "SetTester.java": T2}, "SetTester",
             "1 keys, 4 slots\n2 keys, 4 slots\n3 keys, 4 slots\n4 keys, 8 slots\n5 keys, 8 slots\n6 keys, 8 slots\n7 keys, 16 slots\n8 keys, 16 slots\n9 keys, 16 slots\n10 keys, 16 slots\ntrue",
             hint="4 keys in 4 slots is a load factor of 1.0, over 0.75, so the table doubles to 8."),
    ]),
    guided("ws-u28-repeats", "Finding repeats in O(n)", "Checking every pair of words for a repeat is O(n²). With a set, each word is checked once: O(n) on average.", [
        step("The first repeated word", "In `Repeats`, write `firstRepeat(String[] words)`: go through the words, returning the first one already in a `StringSet` of words seen so far, or `none`.",
             {"LinearNode.java": LINEAR_NODE, "StringSet.java": S2, "Repeats.java": D1}, "Repeats", "it\nnone"),
        step("Distinct words", "Write `distinct(String[] words)`: add every word to a set and return its size.",
             {"LinearNode.java": LINEAR_NODE, "StringSet.java": S2, "Repeats.java": D2}, "Repeats", "it\nnone\n8"),
    ]),
    task("ws-u28-twosum", "Two numbers that add up",
         "Write `TwoSum` with `public static boolean hasPair(int[] values, int target)` in O(n) on average: go through the values once, keeping a hash table of the values seen so far; for each `v`, if `target - v` has been seen, return `true`, then add `v`. Use a `ChainTable` of 16 slots (write it as in the lesson, with `Node`, `add` and `contains`). `main` prints `hasPair({8, 3, 11, 5}, 16)` and `hasPair({8, 3, 11, 5}, 15)`.",
         {"Node.java": NODE, "ChainTable.java": CHAIN_TABLE, "TwoSum.java": """public class TwoSum {
    public static boolean hasPair(int[] values, int target) {
        ChainTable seen = new ChainTable(16);
        for (int v : values) {
            if (seen.contains(target - v)) {
                return true;
            }
            seen.add(v);
        }
        return false;
    }

    public static void main(String[] args) {
        int[] values = {8, 3, 11, 5};
        System.out.println(hasPair(values, 16));
        System.out.println(hasPair(values, 15));
    }
}
"""}, "TwoSum", "true\nfalse",
         tests={"CheckTwoSum.java": """public class CheckTwoSum {
    public static void main(String[] args) {
        System.out.println(TwoSum.hasPair(new int[] {4}, 8) + " " + TwoSum.hasPair(new int[] {4, 4}, 8) + " " + TwoSum.hasPair(new int[] {-2, 7}, 5));
    }
}
"""}, tests_run="CheckTwoSum", tests_output="false true true",
         hints=["Check before adding, so a value isn't paired with itself: `{4}` with target 8 must be `false`."]),
    task("ws-u28-remove", "Remove from a chained table",
         "Write `RemovableTable`, a chained table of `int` keys like `ChainTable` (with `Node`), plus `public boolean remove(int key)`: find the key's chain and unlink the node holding it (the head is a special case, as in unit 16), returning `true`, or `false` if it isn't there. Keep `count` right. `RemoveTester` adds 1, 6, 11 and 2 to a table of 5, removes 6 and 7, and prints the two results, `contains(11)`, `contains(6)` and `size()` on one line.",
         {"Node.java": NODE, "RemovableTable.java": """public class RemovableTable {
    private Node[] table;
    private int count;

    public RemovableTable(int capacity) {
        table = new Node[capacity];
    }

    private int indexFor(int key) {
        return Math.floorMod(key, table.length);
    }

    public boolean contains(int key) {
        for (Node n = table[indexFor(key)]; n != null; n = n.getNext()) {
            if (n.getData() == key) {
                return true;
            }
        }
        return false;
    }

    public void add(int key) {
        if (contains(key)) {
            return;
        }
        Node node = new Node(key);
        node.setNext(table[indexFor(key)]);
        table[indexFor(key)] = node;
        count++;
    }

    public boolean remove(int key) {
        int i = indexFor(key);
        Node head = table[i];
        if (head == null) {
            return false;
        }
        if (head.getData() == key) {
            table[i] = head.getNext();
            count--;
            return true;
        }
        for (Node n = head; n.getNext() != null; n = n.getNext()) {
            if (n.getNext().getData() == key) {
                n.setNext(n.getNext().getNext());
                count--;
                return true;
            }
        }
        return false;
    }

    public int size() {
        return count;
    }
}
""", "RemoveTester.java": """public class RemoveTester {
    public static void main(String[] args) {
        RemovableTable t = new RemovableTable(5);
        for (int key : new int[] {1, 6, 11, 2}) {
            t.add(key);
        }
        System.out.println(t.remove(6) + " " + t.remove(7) + " " + t.contains(11) + " " + t.contains(6) + " " + t.size());
    }
}
"""}, "RemoveTester", "true false true false 3",
         tests={"CheckRemove.java": """public class CheckRemove {
    public static void main(String[] args) {
        RemovableTable t = new RemovableTable(5);
        t.add(1);
        t.add(6);
        System.out.println(t.remove(1) + " " + t.contains(6) + " " + t.remove(6) + " " + t.size());
    }
}
"""}, tests_run="CheckRemove", tests_output="true true true 0"),
    [ALGS4_34, STRING_API, OBJECT_API],
)
