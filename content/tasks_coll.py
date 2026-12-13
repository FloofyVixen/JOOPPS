"""Write-it-yourself tasks for unit 21, Introduction to Collections. Compiled and run by build.py."""
from tasks_classes import task
from tasks_stacks import given
from ds_code import LINEAR_NODE, EMPTY_COLLECTION

HIER = [
    task("w-coll-count", "Works with any collection",
         "Write `Counter` with `public static int countMatches(Collection<String> items, String target)`, which counts the elements equal to `target`, using only `Collection` methods (a for-each loop). `CounterTester` builds the same three words, `yes`, `no`, `yes`, in an `ArrayList` and in a `LinkedList`, both declared as `Collection<String>`, and prints `countMatches(..., \"yes\")` for each on one line.",
         {"Counter.java": """import java.util.Collection;

public class Counter {
    public static int countMatches(Collection<String> items, String target) {
        int count = 0;
        for (String item : items) {
            if (item.equals(target)) {
                count++;
            }
        }
        return count;
    }
}
""", "CounterTester.java": """import java.util.ArrayList;
import java.util.Collection;
import java.util.LinkedList;

public class CounterTester {
    public static void main(String[] args) {
        Collection<String> a = new ArrayList<>();
        Collection<String> b = new LinkedList<>();
        for (String w : new String[] {"yes", "no", "yes"}) {
            a.add(w);
            b.add(w);
        }
        System.out.println(Counter.countMatches(a, "yes") + " " + Counter.countMatches(b, "yes"));
    }
}
"""}, "CounterTester", "2 2",
         tests={"CheckCounter.java": """import java.util.ArrayDeque;
import java.util.Collection;

public class CheckCounter {
    public static void main(String[] args) {
        Collection<String> q = new ArrayDeque<>();
        q.add("a");
        q.add("a");
        System.out.println(Counter.countMatches(q, "a") + " " + Counter.countMatches(q, "b"));
    }
}
"""}, tests_run="CheckCounter", tests_output="2 0",
         checks=[{"pattern": r"Collection<String>\s+items", "message": "The parameter's type is `Collection<String>`."}],
         hints=["The tests pass an `ArrayDeque`, which is a `Collection` but not a `List`. A `Collection` parameter accepts it."]),

    task("w-coll-range", "Extend AbstractList",
         "`AbstractList` does most of a list's work if you supply `get(int)` and `size()`. Write `Range`, which `extends AbstractList<Integer>` and represents the numbers from `start` up to, but not including, `end` (both from the constructor), **without storing them**: `get(i)` returns `start + i` (throw `IndexOutOfBoundsException` for a bad index) and `size()` returns `end - start`. You get `toString`, `contains`, `indexOf` and for-each for free. `RangeTester` makes `new Range(3, 7)` and prints it, `contains(5)`, `indexOf(6)` and the sum from a for-each loop.",
         {"Range.java": """import java.util.AbstractList;

public class Range extends AbstractList<Integer> {
    private int start;
    private int end;

    public Range(int start, int end) {
        this.start = start;
        this.end = end;
    }

    @Override
    public Integer get(int index) {
        if (index < 0 || index >= size()) {
            throw new IndexOutOfBoundsException("Index " + index + ", size " + size());
        }
        return start + index;
    }

    @Override
    public int size() {
        return end - start;
    }
}
""", "RangeTester.java": """public class RangeTester {
    public static void main(String[] args) {
        Range r = new Range(3, 7);
        System.out.println(r);
        System.out.println(r.contains(5) + " " + r.indexOf(6));
        int sum = 0;
        for (int x : r) {
            sum += x;
        }
        System.out.println(sum);
    }
}
"""}, "RangeTester", "[3, 4, 5, 6]\ntrue 3\n18",
         tests={"CheckRange.java": """import java.util.List;

public class CheckRange {
    public static void main(String[] args) {
        List<Integer> empty = new Range(5, 5);
        System.out.println(empty + " " + empty.isEmpty());
        try {
            new Range(0, 2).get(2);
        } catch (IndexOutOfBoundsException e) {
            System.out.println("bad index");
        }
    }
}
"""}, tests_run="CheckRange", tests_output="[] true\nbad index",
         checks=[{"pattern": r"extends\s+AbstractList<Integer>", "message": "`Range` extends `AbstractList<Integer>`."}],
         hints=["`get` must return `Integer` (the type parameter), not `int`, to override `AbstractList`'s `get`."]),
]

LIST = [
    task("w-list-removeevens", "Remove from any list",
         "Write `Evens` with `public static void removeEvens(List<Integer> list)`, which removes every even number. Loop over the indexes **from the end down to 0**, so removing an element doesn't shift the ones you haven't checked yet. `EvensTester` runs it on an `ArrayList` and a `LinkedList` holding 1 to 8 and prints both.",
         {"Evens.java": """import java.util.List;

public class Evens {
    public static void removeEvens(List<Integer> list) {
        for (int i = list.size() - 1; i >= 0; i--) {
            if (list.get(i) % 2 == 0) {
                list.remove(i);
            }
        }
    }
}
""", "EvensTester.java": """import java.util.ArrayList;
import java.util.LinkedList;
import java.util.List;

public class EvensTester {
    public static void main(String[] args) {
        List<Integer> a = new ArrayList<>();
        List<Integer> b = new LinkedList<>();
        for (int i = 1; i <= 8; i++) {
            a.add(i);
            b.add(i);
        }
        Evens.removeEvens(a);
        Evens.removeEvens(b);
        System.out.println(a + " " + b);
    }
}
"""}, "EvensTester", "[1, 3, 5, 7] [1, 3, 5, 7]",
         tests={"CheckEvens.java": """import java.util.ArrayList;
import java.util.List;

public class CheckEvens {
    public static void main(String[] args) {
        List<Integer> l = new ArrayList<>();
        l.add(2);
        l.add(4);
        l.add(-6);
        l.add(9);
        Evens.removeEvens(l);
        System.out.println(l);
    }
}
"""}, tests_run="CheckEvens", tests_output="[9]",
         hints=["Counting up and removing at `i` skips the element that slides into slot `i`. Counting down avoids that.", "`remove(i)` with an `int` removes by index, which is what you want here."]),

    task("w-list-zip", "Zip two lists together",
         "Write `Zip` with `public static List<String> zip(List<String> a, List<String> b)`, returning a new `ArrayList` with elements taken alternately from `a` and `b`: `a[0]`, `b[0]`, `a[1]`, `b[1]`, … When one list runs out, the rest of the other follows. `ZipTester` zips `[1, 2, 3]` with `[x]` and prints the result.",
         {"Zip.java": """import java.util.ArrayList;
import java.util.List;

public class Zip {
    public static List<String> zip(List<String> a, List<String> b) {
        List<String> result = new ArrayList<>();
        int longest = Math.max(a.size(), b.size());
        for (int i = 0; i < longest; i++) {
            if (i < a.size()) {
                result.add(a.get(i));
            }
            if (i < b.size()) {
                result.add(b.get(i));
            }
        }
        return result;
    }
}
""", "ZipTester.java": """import java.util.ArrayList;
import java.util.List;

public class ZipTester {
    public static void main(String[] args) {
        List<String> a = new ArrayList<>();
        a.add("1");
        a.add("2");
        a.add("3");
        List<String> b = new ArrayList<>();
        b.add("x");
        System.out.println(Zip.zip(a, b));
    }
}
"""}, "ZipTester", "[1, x, 2, 3]",
         tests={"CheckZip.java": """import java.util.ArrayList;
import java.util.LinkedList;
import java.util.List;

public class CheckZip {
    public static void main(String[] args) {
        List<String> a = new LinkedList<>();
        List<String> b = new ArrayList<>();
        b.add("p");
        b.add("q");
        System.out.println(Zip.zip(a, b) + " " + Zip.zip(b, b));
    }
}
"""}, tests_run="CheckZip", tests_output="[p, q] [p, p, q, q]"),
]

ITER = [
    task("w-iter-longest", "Walk a list with an iterator",
         "Write `Longest` with `public static String longest(List<String> words)`, which returns the longest word (the first one, if several tie), or an empty string for an empty list. Use an explicit `Iterator<String>` with `hasNext()` and `next()`: no for-each loop and no `get`. `main` builds a list of `tern`, `sandpiper`, `gull` and `cormorant` and prints the result.",
         {"Longest.java": """import java.util.ArrayList;
import java.util.Iterator;
import java.util.List;

public class Longest {
    public static String longest(List<String> words) {
        String best = "";
        Iterator<String> it = words.iterator();
        while (it.hasNext()) {
            String word = it.next();
            if (word.length() > best.length()) {
                best = word;
            }
        }
        return best;
    }

    public static void main(String[] args) {
        List<String> birds = new ArrayList<>();
        birds.add("tern");
        birds.add("sandpiper");
        birds.add("gull");
        birds.add("cormorant");
        System.out.println(longest(birds));
    }
}
"""}, "Longest", "sandpiper",
         tests={"CheckLongestWord.java": """import java.util.ArrayList;
import java.util.LinkedList;
import java.util.List;

public class CheckLongestWord {
    public static void main(String[] args) {
        List<String> none = new ArrayList<>();
        List<String> linked = new LinkedList<>();
        linked.add("ox");
        linked.add("heron");
        linked.add("eagle");
        System.out.println("[" + Longest.longest(none) + "] " + Longest.longest(linked));
    }
}
"""}, tests_run="CheckLongestWord", tests_output="[] heron",
         hints=["Call `next()` once per trip round the loop and keep the result in a variable; calling it twice would skip a word."],
         checks=[{"pattern": r"\.iterator\s*\(\s*\)", "message": "Ask the list for its iterator with `words.iterator()`."},
                 {"pattern": r"\.hasNext\s*\(\s*\)", "message": "Loop while the iterator `hasNext()`."}]),

    task("w-iter-remove", "Remove while iterating",
         "Write `Tidy` with `public static void removeNegatives(List<Integer> values)`, which removes every negative number from the list it's given, using an `Iterator` and the iterator's own `remove()`. `main` builds the list 5, -2, 8, -7, -1, 3, tidies it and prints it.",
         {"Tidy.java": """import java.util.ArrayList;
import java.util.Iterator;
import java.util.List;

public class Tidy {
    public static void removeNegatives(List<Integer> values) {
        Iterator<Integer> it = values.iterator();
        while (it.hasNext()) {
            if (it.next() < 0) {
                it.remove();
            }
        }
    }

    public static void main(String[] args) {
        List<Integer> values = new ArrayList<>();
        values.add(5);
        values.add(-2);
        values.add(8);
        values.add(-7);
        values.add(-1);
        values.add(3);
        removeNegatives(values);
        System.out.println(values);
    }
}
"""}, "Tidy", "[5, 8, 3]",
         tests={"CheckTidy.java": """import java.util.LinkedList;
import java.util.List;

public class CheckTidy {
    public static void main(String[] args) {
        List<Integer> all = new LinkedList<>();
        all.add(-4);
        all.add(-4);
        all.add(-9);
        Tidy.removeNegatives(all);
        List<Integer> mixed = new LinkedList<>();
        mixed.add(0);
        mixed.add(-1);
        mixed.add(-1);
        mixed.add(6);
        Tidy.removeNegatives(mixed);
        System.out.println(all + " " + mixed);
    }
}
"""}, tests_run="CheckTidy", tests_output="[] [0, 6]",
         hints=["`it.remove()` removes the element the last `it.next()` returned.",
                "Removing with `values.remove(...)` inside a for-each loop throws `ConcurrentModificationException`."],
         checks=[{"pattern": r"\.hasNext\s*\(\s*\)", "message": "Use an explicit iterator: loop while it `hasNext()`."}]),

    given(task("w-iter-pile", "An iterator for a linked stack",
         "Give a linked stack an iterator. Write `PileIterator<T> implements Iterator<T>`: it keeps a `current` node, starts at the node passed to its constructor, and has `hasNext()` and `next()`. Then write `Pile<T> implements Iterable<T>` with a private `top` node, `push(T element)` (adds at the top) and `iterator()`, which returns a new `PileIterator` starting at the top. `PileTester` pushes `plate`, `bowl` and `cup`, then prints them with a for-each loop, one per line. `LinearNode` is already in the editor.",
         {"PileIterator.java": """import java.util.Iterator;
import java.util.NoSuchElementException;

public class PileIterator<T> implements Iterator<T> {
    private LinearNode<T> current;

    public PileIterator(LinearNode<T> start) {
        current = start;
    }

    @Override
    public boolean hasNext() {
        return current != null;
    }

    @Override
    public T next() {
        if (!hasNext()) {
            throw new NoSuchElementException();
        }
        T element = current.getElement();
        current = current.getNext();
        return element;
    }
}
""", "Pile.java": """import java.util.Iterator;

public class Pile<T> implements Iterable<T> {
    private LinearNode<T> top;

    public void push(T element) {
        LinearNode<T> node = new LinearNode<>(element);
        node.setNext(top);
        top = node;
    }

    @Override
    public Iterator<T> iterator() {
        return new PileIterator<>(top);
    }
}
""", "PileTester.java": """public class PileTester {
    public static void main(String[] args) {
        Pile<String> pile = new Pile<>();
        pile.push("plate");
        pile.push("bowl");
        pile.push("cup");
        for (String item : pile) {
            System.out.println(item);
        }
    }
}
"""}, "PileTester", "cup\nbowl\nplate",
         tests={"CheckPile.java": """import java.util.Iterator;

public class CheckPile {
    public static void main(String[] args) {
        Pile<Integer> empty = new Pile<>();
        Pile<Integer> pile = new Pile<>();
        pile.push(1);
        pile.push(2);
        Iterator<Integer> first = pile.iterator();
        Iterator<Integer> second = pile.iterator();
        int sum = first.next() * 10 + first.next();
        System.out.println(empty.iterator().hasNext() + " " + sum + " " + first.hasNext() + " " + second.next());
    }
}
"""}, tests_run="CheckPile", tests_output="false 21 false 2",
         hints=["`hasNext()` is the traversal loop's condition, `current != null`.",
                "`next()` saves the current element, moves `current` to the next node, and returns what it saved.",
                "Each call to `iterator()` makes a new `PileIterator`, so two loops over the same pile don't interfere."],
         checks=[{"pattern": r"class\s+Pile<T>\s+implements\s+Iterable<T>", "message": "`Pile<T>` should implement `Iterable<T>`.", "file": "Pile.java"},
                 {"pattern": r"class\s+PileIterator<T>\s+implements\s+Iterator<T>", "message": "`PileIterator<T>` should implement `Iterator<T>`.", "file": "PileIterator.java"}]),
         {"LinearNode.java": LINEAR_NODE}),
]

COMPARE = [
    task("w-cmp-last", "Sort by the last letter",
         "Write `ByLastLetter implements Comparator<String>`: its `compare` orders two words by their **last** character. Then write `LastSort`, whose `main` sorts the array `elm`, `oak`, `maple`, `birch` with `Arrays.sort` and your comparator, and prints it with `Arrays.toString`.",
         {"ByLastLetter.java": """import java.util.Comparator;

public class ByLastLetter implements Comparator<String> {
    @Override
    public int compare(String a, String b) {
        return a.charAt(a.length() - 1) - b.charAt(b.length() - 1);
    }
}
""", "LastSort.java": """import java.util.Arrays;

public class LastSort {
    public static void main(String[] args) {
        String[] trees = {"elm", "oak", "maple", "birch"};
        Arrays.sort(trees, new ByLastLetter());
        System.out.println(Arrays.toString(trees));
    }
}
"""}, "LastSort", "[maple, birch, oak, elm]",
         tests={"CheckLast.java": """public class CheckLast {
    public static void main(String[] args) {
        ByLastLetter c = new ByLastLetter();
        System.out.println((c.compare("zebra", "ant") < 0) + " " + (c.compare("ant", "zebra") > 0) + " " + (c.compare("cat", "bat") == 0));
    }
}
"""}, tests_run="CheckLast", tests_output="true true true",
         hints=["The last character of `a` is `a.charAt(a.length() - 1)`.", "Subtracting two `char`s gives an `int` with the right sign."],
         checks=[{"pattern": r"implements\s+Comparator<String>", "message": "`ByLastLetter` should implement `Comparator<String>`.", "file": "ByLastLetter.java"}]),

    task("w-cmp-parcel", "Two orders for one class",
         "Write `Parcel` with private `label` and `int grams`, a constructor, `getLabel()`, and `toString()` like `kettle(1200)`. It implements `Comparable<Parcel>`, ordered by weight, lightest first. Write `ByLabel implements Comparator<Parcel>`, ordering parcels alphabetically by label. `ParcelTester` puts `kettle` 1200, `book` 450 and `lamp` 900 in an `ArrayList`, sorts with `Collections.sort(list)` and prints the list, then sorts with `Collections.sort(list, new ByLabel())` and prints it again.",
         {"Parcel.java": """public class Parcel implements Comparable<Parcel> {
    private String label;
    private int grams;

    public Parcel(String label, int grams) {
        this.label = label;
        this.grams = grams;
    }

    public String getLabel() {
        return label;
    }

    @Override
    public int compareTo(Parcel other) {
        return grams - other.grams;
    }

    @Override
    public String toString() {
        return label + "(" + grams + ")";
    }
}
""", "ByLabel.java": """import java.util.Comparator;

public class ByLabel implements Comparator<Parcel> {
    @Override
    public int compare(Parcel a, Parcel b) {
        return a.getLabel().compareTo(b.getLabel());
    }
}
""", "ParcelTester.java": """import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class ParcelTester {
    public static void main(String[] args) {
        List<Parcel> parcels = new ArrayList<>();
        parcels.add(new Parcel("kettle", 1200));
        parcels.add(new Parcel("book", 450));
        parcels.add(new Parcel("lamp", 900));
        Collections.sort(parcels);
        System.out.println(parcels);
        Collections.sort(parcels, new ByLabel());
        System.out.println(parcels);
    }
}
"""}, "ParcelTester", "[book(450), lamp(900), kettle(1200)]\n[book(450), kettle(1200), lamp(900)]",
         tests={"CheckParcel.java": """import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class CheckParcel {
    public static void main(String[] args) {
        List<Parcel> parcels = new ArrayList<>();
        parcels.add(new Parcel("vase", 300));
        parcels.add(new Parcel("anvil", 9000));
        parcels.add(new Parcel("mug", 250));
        System.out.println(Collections.max(parcels) + " " + Collections.min(parcels) + " " + Collections.max(parcels, new ByLabel()) + " " + Collections.min(parcels, new ByLabel()));
    }
}
"""}, tests_run="CheckParcel", tests_output="anvil(9000) mug(250) vase(300) anvil(9000)",
         hints=["`compareTo` is the natural order (weight). The comparator is the second order (label).", "Strings already have `compareTo`, so `ByLabel` can hand the work to it."],
         checks=[{"pattern": r"implements\s+Comparable<Parcel>", "message": "`Parcel` should implement `Comparable<Parcel>`.", "file": "Parcel.java"},
                 {"pattern": r"implements\s+Comparator<Parcel>", "message": "`ByLabel` should implement `Comparator<Parcel>`.", "file": "ByLabel.java"}]),

    task("w-cmp-tools", "The Collections toolbox",
         "Write `Report` with two static methods that use the `Collections` class. `summary(List<Integer> values)` returns a string with the smallest value, the largest value, and how many times the largest appears, separated by spaces. `topDown(List<Integer> values)` sorts the list it's given into descending order (sort it, then reverse it). `main` builds the list 40, 75, 20, 75, 60, prints `summary`, then calls `topDown` and prints the list.",
         {"Report.java": """import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class Report {
    public static String summary(List<Integer> values) {
        int largest = Collections.max(values);
        return Collections.min(values) + " " + largest + " " + Collections.frequency(values, largest);
    }

    public static void topDown(List<Integer> values) {
        Collections.sort(values);
        Collections.reverse(values);
    }

    public static void main(String[] args) {
        List<Integer> scores = new ArrayList<>();
        scores.add(40);
        scores.add(75);
        scores.add(20);
        scores.add(75);
        scores.add(60);
        System.out.println(summary(scores));
        topDown(scores);
        System.out.println(scores);
    }
}
"""}, "Report", "20 75 2\n[75, 75, 60, 40, 20]",
         tests={"CheckReport.java": """import java.util.ArrayList;
import java.util.List;

public class CheckReport {
    public static void main(String[] args) {
        List<Integer> values = new ArrayList<>();
        values.add(-3);
        values.add(8);
        values.add(8);
        values.add(8);
        values.add(1);
        String summary = Report.summary(values);
        Report.topDown(values);
        System.out.println(summary + " " + values);
    }
}
"""}, tests_run="CheckReport", tests_output="-3 8 3 [8, 8, 8, 1, -3]",
         hints=["`Collections.max(values)`, `Collections.min(values)` and `Collections.frequency(values, x)` do the three parts of `summary`."],
         checks=[{"pattern": r"Collections\s*\.\s*(max|min|frequency|sort|reverse)", "message": "Use the `Collections` class's static methods."}]),
]

EXC = [
    task("w-exc-lookup", "Handled, so it carries on",
         "Write `Lookup` with `public static String at(String[] names, int index)`. It **tries** to return `names[index]`; if that throws an `ArrayIndexOutOfBoundsException`, it catches it and returns `nobody`. Use try-catch, not an `if`. `main` has the names `Ana` and `Ben`, prints `at` for indexes 1, 5 and -1 on one line, then prints `done`.",
         {"Lookup.java": """public class Lookup {
    public static String at(String[] names, int index) {
        try {
            return names[index];
        } catch (ArrayIndexOutOfBoundsException e) {
            return "nobody";
        }
    }

    public static void main(String[] args) {
        String[] names = {"Ana", "Ben"};
        System.out.println(at(names, 1) + " " + at(names, 5) + " " + at(names, -1));
        System.out.println("done");
    }
}
"""}, "Lookup", "Ben nobody nobody\ndone",
         tests={"CheckLookup.java": """public class CheckLookup {
    public static void main(String[] args) {
        System.out.println(Lookup.at(new String[] {}, 0) + " " + Lookup.at(new String[] {"Cy"}, 0));
    }
}
"""}, tests_run="CheckLookup", tests_output="nobody Cy",
         hints=["The `return names[index];` line goes inside the `try` block."],
         checks=[{"pattern": r"catch\s*\(\s*ArrayIndexOutOfBoundsException", "message": "Catch the `ArrayIndexOutOfBoundsException` with a try-catch."}]),

    given(task("w-exc-stack", "Dodging null in a linked stack",
         "Write `NodeStack<T>`: a linked stack with a private `top` node, `push(T element)`, `pop()` and `peek()`. Don't check for an empty stack with an `if`. Instead, `pop` and `peek` **try** to use `top`, and **catch** the `NullPointerException` that an empty stack causes, throwing `new EmptyCollectionException(\"stack\")` in its place. `StackTester` pushes `a` and `b`, then pops three times inside one try block, printing each value. Its catch block prints the exception's message, and after the try-catch it prints `still running`. `LinearNode` and `EmptyCollectionException` are already in the editor.",
         {"NodeStack.java": """public class NodeStack<T> {
    private LinearNode<T> top;

    public void push(T element) {
        LinearNode<T> node = new LinearNode<>(element);
        node.setNext(top);
        top = node;
    }

    public T pop() {
        try {
            T result = top.getElement();
            top = top.getNext();
            return result;
        } catch (NullPointerException e) {
            throw new EmptyCollectionException("stack");
        }
    }

    public T peek() {
        try {
            return top.getElement();
        } catch (NullPointerException e) {
            throw new EmptyCollectionException("stack");
        }
    }
}
""", "StackTester.java": """public class StackTester {
    public static void main(String[] args) {
        NodeStack<String> stack = new NodeStack<>();
        stack.push("a");
        stack.push("b");
        try {
            System.out.println(stack.pop());
            System.out.println(stack.pop());
            System.out.println(stack.pop());
        } catch (EmptyCollectionException e) {
            System.out.println(e.getMessage());
        }
        System.out.println("still running");
    }
}
"""}, "StackTester", "b\na\nThe stack is empty.\nstill running",
         tests={"CheckNodeStack.java": """public class CheckNodeStack {
    public static void main(String[] args) {
        NodeStack<Integer> stack = new NodeStack<>();
        String out = "";
        try {
            stack.peek();
        } catch (EmptyCollectionException e) {
            out += "peek ";
        }
        stack.push(4);
        out += stack.peek() + " " + stack.pop() + " ";
        try {
            stack.pop();
        } catch (EmptyCollectionException e) {
            out += "pop";
        }
        System.out.println(out);
    }
}
"""}, tests_run="CheckNodeStack", tests_output="peek 4 4 pop",
         hints=["When the stack is empty, `top` is `null`, so `top.getElement()` throws a `NullPointerException`.",
                "Put the lines that use `top` inside `try { ... }`, followed by `catch (NullPointerException e) { throw new EmptyCollectionException(\"stack\"); }`."],
         checks=[{"pattern": r"catch\s*\(\s*NullPointerException", "message": "`pop` and `peek` should catch the `NullPointerException`.", "file": "NodeStack.java"},
                 {"pattern": r"catch\s*\(\s*EmptyCollectionException", "message": "`StackTester` should catch the `EmptyCollectionException`.", "file": "StackTester.java"}]),
         {"LinearNode.java": LINEAR_NODE, "EmptyCollectionException.java": EMPTY_COLLECTION}),

    task("w-exc-full", "Your own exception",
         "Write `FullCollectionException extends RuntimeException`. Its constructor takes the name of a collection and passes the message `The <name> is full.` to `super`. Write `Shelf` with room for two books (an array of 2 strings and a count), `add(String title)`, which throws `new FullCollectionException(\"shelf\")` when there's no room, and `size()`. `ShelfTester` adds `Dune`, `Emma` and `Ulysses` inside a try block; its catch block prints the exception's message; then it prints the shelf's size.",
         {"FullCollectionException.java": """public class FullCollectionException extends RuntimeException {
    public FullCollectionException(String collection) {
        super("The " + collection + " is full.");
    }
}
""", "Shelf.java": """public class Shelf {
    private String[] books = new String[2];
    private int count = 0;

    public void add(String title) {
        if (count == books.length) {
            throw new FullCollectionException("shelf");
        }
        books[count] = title;
        count++;
    }

    public int size() {
        return count;
    }
}
""", "ShelfTester.java": """public class ShelfTester {
    public static void main(String[] args) {
        Shelf shelf = new Shelf();
        try {
            shelf.add("Dune");
            shelf.add("Emma");
            shelf.add("Ulysses");
        } catch (FullCollectionException e) {
            System.out.println(e.getMessage());
        }
        System.out.println(shelf.size());
    }
}
"""}, "ShelfTester", "The shelf is full.\n2",
         tests={"CheckShelf.java": """public class CheckShelf {
    public static void main(String[] args) {
        RuntimeException e = new FullCollectionException("tray");
        Shelf shelf = new Shelf();
        shelf.add("A");
        System.out.println(e.getMessage() + " " + shelf.size());
    }
}
"""}, tests_run="CheckShelf", tests_output="The tray is full. 1",
         hints=["`super(message)` hands the message to `RuntimeException`, which is what `getMessage()` returns later.",
                "Check for a full shelf before storing the title."],
         checks=[{"pattern": r"class\s+FullCollectionException\s+extends\s+RuntimeException", "message": "`FullCollectionException` should extend `RuntimeException`.", "file": "FullCollectionException.java"}]),
]

TASKS = {"coll-hierarchy": HIER, "coll-list": LIST, "coll-iterators": ITER, "coll-compare": COMPARE, "coll-exceptions": EXC}
