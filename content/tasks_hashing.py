"""Write-it-yourself tasks for unit 28, hashing. Compiled and run by build.py."""
from tasks_classes import task
from tasks_stacks import given
from ds_code import CHAIN_FILES, CHAIN_TABLE, PROBE_FILES, PROBE_TABLE

ANCHOR_C = "    public int size() {"


def extend(src, method):
    return src.replace(ANCHOR_C, method + "\n" + ANCHOR_C, 1)


IDEA = [
    task("w-hash-divfold", "Division and folding",
         "Write `Hashes` with two static methods. `divide(int key, int size)` is the division technique: the remainder of `key` divided by `size`. `fold(int key, int size)` treats `key` as a nine-digit number, breaks it into three 3-digit pieces, adds them, and returns the sum's remainder when divided by `size`. `main` prints `divide(4821377, 1009)`, then `fold(602214076, 1009)`, each on its own line.",
         {"Hashes.java": """public class Hashes {
    public static int divide(int key, int size) {
        return key % size;
    }

    public static int fold(int key, int size) {
        int sum = key / 1000000 + key / 1000 % 1000 + key % 1000;
        return sum % size;
    }

    public static void main(String[] args) {
        System.out.println(divide(4821377, 1009));
        System.out.println(fold(602214076, 1009));
    }
}
"""}, "Hashes", "375\n892",
         tests={"CheckHashes.java": """public class CheckHashes {
    public static void main(String[] args) {
        System.out.println(Hashes.divide(2018, 1009) + " " + Hashes.divide(50, 7) + " " + Hashes.fold(999999999, 1009) + " " + Hashes.fold(1002003, 101));
    }
}
"""}, tests_run="CheckHashes", tests_output="0 1 979 6",
         hints=["`key / 1000000` is the first three digits, `key % 1000` the last three, and `key / 1000 % 1000` the middle three.",
                "602 + 214 + 76 = 892, which is already less than 1009."]),
    task("w-hash-string", "A string hash by hand",
         "Write `MyHash` with `public static int hash(String s)`: start at 0, and for each character do `h = 31 * h + s.charAt(i)`, letting `int` overflow as Java's own `hashCode` does. Add `public static int slot(String s, int capacity)`, using `Math.floorMod`. `main` prints, for `\"hash\"` and `\"table\"`, whether `hash(s) == s.hashCode()` and the slot in a table of 13, on one line each.",
         {"MyHash.java": """public class MyHash {
    public static int hash(String s) {
        int h = 0;
        for (int i = 0; i < s.length(); i++) {
            h = 31 * h + s.charAt(i);
        }
        return h;
    }

    public static int slot(String s, int capacity) {
        return Math.floorMod(hash(s), capacity);
    }

    public static void main(String[] args) {
        for (String s : new String[] {"hash", "table"}) {
            System.out.println((hash(s) == s.hashCode()) + " " + slot(s, 13));
        }
    }
}
"""}, "MyHash", "true 10\ntrue 5",
         tests={"CheckMyHash.java": """public class CheckMyHash {
    public static void main(String[] args) {
        String big = "a much longer string that overflows";
        System.out.println((MyHash.hash(big) == big.hashCode()) + " " + MyHash.hash("") + " " + (MyHash.slot(big, 10) >= 0));
    }
}
"""}, tests_run="CheckMyHash", tests_output="true 0 true"),

    task("w-hash-book", "equals and hashCode together",
         "Write `Book` with a private `String isbn` and `String title`. Two books are equal when their ISBNs are equal (`equals(Object)`, checking `instanceof Book` first), and `hashCode()` returns `isbn.hashCode()`, so equal books have equal codes. `BookTester` makes two `Book`s with ISBN `978-0` but different titles and prints `equals` and whether the hash codes match, then a third book with ISBN `978-1` and prints `equals` against the first.",
         {"Book.java": """public class Book {
    private String isbn;
    private String title;

    public Book(String isbn, String title) {
        this.isbn = isbn;
        this.title = title;
    }

    @Override
    public boolean equals(Object other) {
        if (!(other instanceof Book)) {
            return false;
        }
        return isbn.equals(((Book) other).isbn);
    }

    @Override
    public int hashCode() {
        return isbn.hashCode();
    }
}
""", "BookTester.java": """public class BookTester {
    public static void main(String[] args) {
        Book a = new Book("978-0", "Java");
        Book b = new Book("978-0", "Java, 2nd printing");
        Book c = new Book("978-1", "Java");
        System.out.println(a.equals(b) + " " + (a.hashCode() == b.hashCode()));
        System.out.println(a.equals(c));
    }
}
"""}, "BookTester", "true true\nfalse",
         tests={"CheckBook.java": """public class CheckBook {
    public static void main(String[] args) {
        System.out.println(new Book("1", "x").equals("1") + " " + new Book("1", "x").equals(null));
    }
}
"""}, tests_run="CheckBook", tests_output="false false",
         checks=[{"pattern": r"public\s+int\s+hashCode\s*\(", "message": "Override `hashCode` too."}]),
]

COLL = [
    given(task("w-hash-longest", "The longest chain",
         "Add `public int longestChain()` to `ChainTable` (already in the editor with `Node`): the length of the longest list in any slot. `LongTester` adds the keys 0 to 19 and then 100, 200 and 300 to a table of 10 slots and prints `longestChain()`.",
         {"ChainTable.java": extend(CHAIN_TABLE, """    public int longestChain() {
        int longest = 0;
        for (Node head : table) {
            int length = 0;
            for (Node current = head; current != null; current = current.getNext()) {
                length++;
            }
            longest = Math.max(longest, length);
        }
        return longest;
    }
"""), "LongTester.java": """public class LongTester {
    public static void main(String[] args) {
        ChainTable t = new ChainTable(10);
        for (int key = 0; key < 20; key++) {
            t.add(key);
        }
        t.add(100);
        t.add(200);
        t.add(300);
        System.out.println(t.longestChain());
    }
}
"""}, "LongTester", "5",
         tests={"CheckLongest.java": """public class CheckLongest {
    public static void main(String[] args) {
        System.out.println(new ChainTable(3).longestChain());
    }
}
"""}, tests_run="CheckLongest", tests_output="0",
         hints=["Slot 0 gets 0, 10, 100, 200 and 300."]), CHAIN_FILES),

    given(task("w-hash-probes", "Count the probes",
         "Add `public int probes(int key)` to `ProbeTable` (already in the editor): how many slots a search for `key` looks at, including the one where it stops (the key, or an empty slot). `ProbeCount` adds 10, 3, 17 and 24 to a table of 7, then prints `probes` for 10, 24 and 31 on one line.",
         {"ProbeTable.java": extend(PROBE_TABLE, """    public int probes(int key) {
        int i = Math.floorMod(key, slots.length);
        int looked = 1;
        while (slots[i] != null && slots[i] != key) {
            i = (i + 1) % slots.length;
            looked++;
        }
        return looked;
    }
"""), "ProbeCount.java": """public class ProbeCount {
    public static void main(String[] args) {
        ProbeTable t = new ProbeTable(7);
        for (int key : new int[] {10, 3, 17, 24}) {
            t.add(key);
        }
        System.out.println(t.probes(10) + " " + t.probes(24) + " " + t.probes(31));
    }
}
"""}, "ProbeCount", "1 4 5",
         hints=["31 also hashes to slot 3, and walks past 10, 3, 17 and 24 before reaching an empty slot."]), PROBE_FILES),

    given(task("w-hash-load", "Load factor",
         "Add `public double loadFactor()` to `ChainTable` (already in the editor with `Node`): the number of keys divided by the number of slots, as a `double`. `LoadTester` makes a table of 8 slots, prints the load factor, adds 1 to 6, and prints it again.",
         {"ChainTable.java": extend(CHAIN_TABLE, """    public double loadFactor() {
        return (double) count / table.length;
    }
"""), "LoadTester.java": """public class LoadTester {
    public static void main(String[] args) {
        ChainTable t = new ChainTable(8);
        System.out.println(t.loadFactor());
        for (int key = 1; key <= 6; key++) {
            t.add(key);
        }
        System.out.println(t.loadFactor());
    }
}
"""}, "LoadTester", "0.0\n0.75",
         tests={"CheckLoad.java": """public class CheckLoad {
    public static void main(String[] args) {
        ChainTable t = new ChainTable(2);
        t.add(1);
        t.add(1);
        t.add(3);
        t.add(5);
        System.out.println(t.loadFactor());
    }
}
"""}, tests_run="CheckLoad", tests_output="1.5"), CHAIN_FILES),
]

TASKS = {"hash-idea": IDEA, "hash-collisions": COLL}
