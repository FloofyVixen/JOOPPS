from sources import ORDER_TUT, COMPARABLE_API, COMPARATOR_API, ARRAYS_API, COLLECTIONS_API, ALGO_TUT

SIGNS = """public class Signs {
    public static void main(String[] args) {
        System.out.println("apple".compareTo("banana"));  // negative: apple comes first
        System.out.println("pear".compareTo("pear"));  // zero: they are equal
        System.out.println(Integer.valueOf(9).compareTo(4));  // positive: 9 is greater
        System.out.println(Double.valueOf(2.5).compareTo(7.0));  // negative: 2.5 is less
    }
}
"""
BYLEN = """import java.util.Comparator;

public class ByLength implements Comparator<String> {
    // Negative: a comes first. Positive: b comes first. Zero: they tie.
    @Override
    public int compare(String a, String b) {
        return a.length() - b.length();
    }
}
"""
SORTW = """import java.util.Arrays;

public class SortWords {
    public static void main(String[] args) {
        String[] trees = {"pine", "fir", "hemlock", "oak", "spruce"};

        // No comparator: the natural order of Strings, which is alphabetical.
        Arrays.sort(trees);
        System.out.println(Arrays.toString(trees));

        // With a comparator: its compare method decides the order instead.
        Arrays.sort(trees, new ByLength());
        System.out.println(Arrays.toString(trees));
    }
}
"""
LAMBDA = """import java.util.Arrays;

public class Shorthand {
    public static void main(String[] args) {
        String[] trees = {"pine", "fir", "hemlock", "oak", "spruce"};
        // The comparator written in place. The result is negative when a is the longer
        // word, so
        // longer words come first.
        Arrays.sort(trees, (a, b) -> b.length() - a.length());
        System.out.println(Arrays.toString(trees));
    }
}
"""
TOOLS = """import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class Toolbox {
    public static void main(String[] args) {
        List<Integer> scores = new ArrayList<>(List.of(40, 75, 20, 75, 60));

        System.out.println(Collections.max(scores) + " " + Collections.min(scores));
        System.out.println(Collections.frequency(scores, 75));

        // binarySearch only works on a sorted list, so sort comes first.
        Collections.sort(scores);
        System.out.println(scores);
        System.out.println(Collections.binarySearch(scores, 60));

        Collections.reverse(scores);
        System.out.println(scores);

        // shuffle gives a random order, different on every run, so only the size is
        // printed.
        Collections.shuffle(scores);
        System.out.println(scores.size());

        List<Integer> others = new ArrayList<>(List.of(1, 2));
        System.out.println(Collections.disjoint(scores, others));

        Collections.fill(scores, 0);
        System.out.println(scores);
    }
}
"""
WITHCMP = """import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class ListWords {
    public static void main(String[] args) {
        List<String> towns = new ArrayList<>(List.of("Orono", "Bath", "Kennebunk", "Saco"));

        Collections.sort(towns);
        System.out.println(towns + " " + Collections.max(towns));

        // The same methods with a comparator: order by length instead of
        // alphabetically.
        Collections.sort(towns, new ByLength());
        System.out.println(towns + " " + Collections.max(towns, new ByLength()));
    }
}
"""
P1 = """import java.util.Arrays;

public class Fruit {
    public static void main(String[] args) {
        String[] fruit = {"kiwi", "fig", "banana", "plum"};
        Arrays.sort(fruit, new ByLength());
        System.out.println(Arrays.toString(fruit));
    }
}
"""
BL = """import java.util.Comparator;

public class Descending implements Comparator<Integer> {
    // Larger numbers come first.
    @Override
    public int compare(Integer a, Integer b) {
        return b - a;
    }
}
"""
BLDEMO = """import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class Countdown {
    public static void main(String[] args) {
        List<Integer> values = new ArrayList<>(List.of(3, 9, 1, 7));
        Collections.sort(values, new Descending());
        System.out.println(values);
    }
}
"""
ITEMS = [
    ("`Collections.sort(list)`", "Puts the list in order"),
    ("`Collections.reverse(list)`", "Turns the list back to front"),
    ("`Collections.shuffle(list)`", "Puts the list in a random order"),
    ("`Collections.max(c)`", "Returns the largest element"),
    ("`Collections.frequency(c, x)`", "Counts how many elements equal x"),
    ("`Collections.disjoint(a, b)`", "Is true when two collections share no elements"),
    ("`Collections.fill(list, x)`", "Replaces every element with x"),
]

LESSON = {
    "id": "coll-compare",
    "title": "Comparators and the Collections class",
    "summary": "`Comparable` gives a class one natural order. A `Comparator` is a separate object that supplies a different order. `Arrays.sort` and the static methods of the `Collections` class accept either.",
    "goals": [
        "Read the result of `compareTo`: zero, positive or negative",
        "Write a `Comparator` for a second way of ordering",
        "Sort with `Arrays.sort`, with and without a `Comparator`",
        "Use the `Collections` class's static methods: sort, reverse, shuffle, max, min, frequency and others",
    ],
    "cos225": "This follows the end of your Collections slides: `Comparable` and `compareTo`, `Comparator` for a new sort criterion (the slides' example is sorting words by length), `Arrays.sort` with and without a comparator, and the `Collections` class's static methods. The exam guides keep collections to general questions, so this is mostly for your programming.",
    "blocks": [
        {"type": "h", "text": "Comparable: one natural order"},
        {"type": "p", "text": "Unit 9 introduced `Comparable`: a class implements it and writes `compareTo`, which compares this object with another and answers with an `int`:"},
        {"type": "list", "items": [
            "**zero** if the two are equal,",
            "a **positive** number if this object is greater (comes after),",
            "a **negative** number if this object is less (comes first).",
        ]},
        {"type": "p", "text": "`String`, `Integer`, `Double` and `Date` all implement it. Only the sign of the answer matters, not its size:"},
        {"type": "code", "files": {"Signs.java": SIGNS}, "run": "Signs",
         "after": "`apple` comes before `banana` (negative), `pear` equals `pear` (zero), 9 is greater than 4 (positive), and 2.5 is less than 7.0 (negative)."},

        {"type": "h", "text": "Comparator: a different order"},
        {"type": "p", "text": "A class has only one `compareTo`, so only one natural order: for strings, alphabetical. To sort the same objects by some other criterion, write a **`Comparator`**: a separate class whose one job is to compare two objects. Its method, `compare(a, b)`, uses the same sign rule. This one orders words by length:"},
        {"type": "code", "files": {"ByLength.java": BYLEN}, "show": False},

        {"type": "h", "text": "Arrays.sort, with and without"},
        {"type": "p", "text": "`Arrays.sort(array)` uses the elements' natural order. `Arrays.sort(array, comparator)` uses the comparator's order instead:"},
        {"type": "code", "files": {"ByLength.java": BYLEN, "SortWords.java": SORTW}, "run": "SortWords", "hide": ["ByLength.java"],
         "after": "First alphabetical, then by length. `fir` and `oak` tie on length, and stay in the order they were already in."},
        {"type": "p", "text": "A comparator needs objects to compare, so this works on a `String[]` or an `Integer[]`, not on an `int[]`."},
        {"type": "p", "text": "Since a comparator has only one method, Java also lets you write one in place as a lambda expression, without a separate class. This one puts the longest words first:"},
        {"type": "code", "files": {"Shorthand.java": LAMBDA}, "run": "Shorthand"},

        {"type": "h", "text": "The Collections class"},
        {"type": "p", "text": "Mind the names. `Collection`, without an s, is the interface at the top of the hierarchy. **`Collections`**, with an s, is a class full of **static** helper methods that work on lists and other collections. You call them on the class, passing the collection in:"},
        {"type": "code", "files": {"Toolbox.java": TOOLS}, "run": "Toolbox"},
        {"type": "list", "items": [
            "`max` and `min` return the largest and smallest element; `frequency` counts how often a value appears.",
            "`sort` puts a list in order, and `binarySearch` then finds a value's index in O(log n). It only works on a sorted list.",
            "`reverse` turns a list back to front; `shuffle` puts it in a random order (different every run, which is why the program only prints the size afterwards).",
            "`disjoint` is `true` when two collections have no element in common; `fill` replaces every element; `copy` copies one list's elements into another.",
        ]},
        {"type": "p", "text": "`sort`, `max` and `min` also accept a comparator as an extra argument:"},
        {"type": "code", "files": {"ByLength.java": BYLEN, "ListWords.java": WITHCMP}, "run": "ListWords", "hide": ["ByLength.java"],
         "after": "Alphabetically, the last town is Saco. By length, it's Kennebunk."},

        {"type": "h", "text": "Practice"},
        {"type": "predict", "id": "cmp-fruit", "prompt": "`ByLength` is the comparator from this lesson. What does this print?",
         "files": {"ByLength.java": BYLEN, "Fruit.java": P1}, "run": "Fruit", "hide": ["ByLength.java"],
         "choices": ["[fig, kiwi, plum, banana]", "[banana, fig, kiwi, plum]", "[fig, plum, kiwi, banana]", "[banana, kiwi, plum, fig]"],
         "answer": 0,
         "explain": "Shortest first: `fig` (3), then `kiwi` and `plum` (4 each, kept in their original order), then `banana` (6). The alphabetical order would be the second choice."},
        {"type": "blanks", "id": "cmp-desc", "title": "Largest first",
         "prompt": "Finish the comparator so that larger numbers come first.",
         "files": {"Descending.java": BL.replace("implements Comparator<Integer>", "implements [[iface]]").replace("return b - a;", "return [[expr]];"),
                   "Countdown.java": BLDEMO},
         "run": "Countdown",
         "blanks": {
             "iface": {"accept": ["Comparator<Integer>"], "hint": "The interface for a separate comparing object, for `Integer`s.",
                       "wrong": [{"answer": "Comparable<Integer>", "why": "`Comparable` is for a class comparing **itself** with another, using `compareTo`. A separate comparing object implements `Comparator`, and `compare` wouldn't override anything in `Comparable`."}]},
             "expr": {"accept": ["b - a", "b-a", "b.compareTo(a)"], "hint": "Negative when `a` should come first. `a` should come first when it's the larger one.",
                      "wrong": [{"answer": "a - b", "why": "That's negative when `a` is smaller, which puts small numbers first: ascending order. The list would print as [1, 3, 7, 9]."}]},
         },
         "explain": "`b - a` is negative when `a` is larger, so larger values come first: [9, 7, 3, 1]."},
        {"type": "match", "id": "cmp-tools", "prompt": "Match each `Collections` method with what it does.",
         "options": sorted({a for _, a in ITEMS}),
         "items": [{"text": t, "answer": a} for t, a in ITEMS]},
        {"type": "quiz", "id": "cmp-which",
         "question": "A `Runner` class already implements `Comparable<Runner>`, ordering runners by finishing time. You also need a list of runners in order of name. What's the usual way?",
         "choices": ["Add a second `compareTo` method to `Runner`", "Write a `Comparator<Runner>` that compares names, and pass it to `Collections.sort`", "Change `compareTo` every time you need a different order", "It can't be done: a class has one order"],
         "answer": 1,
         "explain": "A class can have only one `compareTo`, its natural order. Any number of comparators can supply other orders without touching the class."},
        {"type": "quiz", "id": "cmp-where",
         "question": "What's the difference between `Comparable` and `Comparator`?",
         "choices": ["`Comparable` is written inside the class being ordered (`compareTo`, one natural order); a `Comparator` is a separate object (`compare`), and you can have as many as you like", "They're two names for one interface", "`Comparator` is only for numbers", "`Comparable` needs two objects passed in; `Comparator` needs one"],
         "answer": 0,
         "explain": "`a.compareTo(b)` asks the object itself. `comparator.compare(a, b)` asks an outside judge."},
        {"type": "quiz", "id": "cmp-natural",
         "question": "`String[] words = {\"pine\", \"fir\", \"oak\"};` What does `Arrays.sort(words);` give, with no comparator?",
         "choices": ["`[fir, oak, pine]`: alphabetical, the natural order of strings", "`[oak, fir, pine]`", "`[pine, fir, oak]`: unchanged", "A compile error: a comparator is required"],
         "answer": 0,
         "explain": "`String` implements `Comparable`, and its `compareTo` is alphabetical, so `sort` needs nothing more."},
        {"type": "quiz", "id": "cmp-collections-class",
         "question": "What is `Collections`, with an s?",
         "choices": ["The interface at the top of the hierarchy", "Another name for `ArrayList`", "A class of static helper methods, such as `Collections.sort(list)` and `Collections.max(list)`", "An abstract class that lists extend"],
         "answer": 2,
         "explain": "`Collection` (no s) is the interface. `Collections` is a toolbox you call on the class itself, passing the collection in."},
        {"type": "quiz", "id": "cmp-binary",
         "question": "What does `Collections.binarySearch(list, key)` need in order to work?",
         "choices": ["A `LinkedList`", "A list with no duplicates", "A list of strings", "A list that is already sorted"],
         "answer": 3,
         "explain": "Binary search halves the range it's looking in each time, which only makes sense when the values are in order."},
        {"type": "predict", "id": "cmp-chain",
         "prompt": "Three `Collections` methods in a row. What does this print?",
         "files": {"Chain.java": """import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class Chain {
    public static void main(String[] args) {
        List<Integer> values = new ArrayList<>(List.of(3, 9, 1, 9));
        Collections.sort(values);
        Collections.reverse(values);
        System.out.println(values + " " + Collections.frequency(values, 9) + " " + Collections.min(values));
    }
}
"""},
         "run": "Chain",
         "choices": ["[1, 3, 9, 9] 2 1", "[9, 9, 3, 1] 2 1", "[9, 1, 9, 3] 2 1", "[9, 9, 3, 1] 9 3"],
         "answer": 1,
         "explain": "Sorting gives [1, 3, 9, 9]; reversing gives [9, 9, 3, 1]. The value 9 appears twice, and the smallest value is 1."},
    ],
    "sources": [ORDER_TUT, COMPARABLE_API, COMPARATOR_API, ARRAYS_API, COLLECTIONS_API, ALGO_TUT],
}
