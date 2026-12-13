from sources import COLLECTION_TUT, DEV_ITERATING, ITERATOR_API, ITERABLE_API, SCANNER_API, ALGS4_13
from ds_code import LINEAR_NODE, QUEUE_ADT, LINKED_QUEUE

BASIC = """import java.util.ArrayList;
import java.util.Iterator;

public class Walk {
    public static void main(String[] args) {
        ArrayList<String> stops = new ArrayList<>();
        stops.add("Orono");
        stops.add("Bangor");
        stops.add("Augusta");

        // Ask the list for an iterator. It starts just before the first element.
        Iterator<String> it = stops.iterator();
        while (it.hasNext()) {
            String stop = it.next();  // hands out one element and moves past it
            System.out.println(stop);
        }
        System.out.println(it.hasNext());  // false: the iterator has reached the end
    }
}
"""
SCAN = """import java.util.Scanner;

public class Words {
    public static void main(String[] args) {
        // A Scanner can read from a String as well as from the keyboard. Either way, it
        // is an
        // Iterator.
        Scanner scan = new Scanner("the tide comes in");
        int count = 0;
        while (scan.hasNext()) {
            String word = scan.next();
            count++;
            System.out.println(count + ": " + word);
        }
    }
}
"""
FOREACH = """import java.util.Iterator;
import java.util.LinkedList;

public class Ages {
    public static void main(String[] args) {
        LinkedList<Integer> ages = new LinkedList<>();
        ages.add(12);
        ages.add(7);
        ages.add(30);

        // The for-each loop...
        for (Integer k : ages) {
            System.out.print(k + " * ");
        }
        System.out.println();

        // ...is this loop, written for you.
        Iterator<Integer> it = ages.iterator();
        while (it.hasNext()) {
            Integer k = it.next();
            System.out.print(k + " * ");
        }
        System.out.println();

        // forEach takes the loop body as a lambda expression.
        ages.forEach(e -> System.out.print(e + " * "));
        System.out.println();
    }
}
"""
REMOVE = """import java.util.ArrayList;
import java.util.Iterator;

public class Filter {
    public static void main(String[] args) {
        ArrayList<Integer> marks = new ArrayList<>();
        marks.add(72);
        marks.add(38);
        marks.add(91);
        marks.add(45);

        Iterator<Integer> it = marks.iterator();
        while (it.hasNext()) {
            // next() hands out a mark. If it is below 50, remove() takes that same mark
            // out of
            // the list.
            if (it.next() < 50) {
                it.remove();
            }
        }
        System.out.println(marks);
    }
}
"""
BADREMOVE = """import java.util.ArrayList;

public class BadFilter {
    public static void main(String[] args) {
        ArrayList<Integer> marks = new ArrayList<>();
        marks.add(72);
        marks.add(38);
        marks.add(91);
        marks.add(45);

        for (Integer mark : marks) {
            if (mark < 50) {
                marks.remove(mark);
            }
        }
        System.out.println(marks);
    }
}
"""
QUEUE_ITER = """import java.util.Iterator;
import java.util.NoSuchElementException;

public class QueueIterator<T> implements Iterator<T> {
    private LinearNode<T> current;

    // Starts at the node it's given: the front of the queue.
    public QueueIterator(LinearNode<T> start) {
        current = start;
    }

    @Override
    public boolean hasNext() {
        return current != null;
    }

    // Hands out the current element, then moves on to the next node.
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
"""
ITER_QUEUE = (LINKED_QUEUE
              .replace("import java.util.NoSuchElementException;", "import java.util.Iterator;\nimport java.util.NoSuchElementException;")
              .replace("implements QueueADT<T> {", "implements QueueADT<T>, Iterable<T> {")
              .replace("    @Override\n    public boolean isEmpty() {",
                       "    // Iterable's one method: hand out a new iterator that starts at the front.\n"
                       "    @Override\n    public Iterator<T> iterator() {\n        return new QueueIterator<>(front);\n    }\n\n"
                       "    @Override\n    public boolean isEmpty() {", 1))
assert "Iterable<T>" in ITER_QUEUE and "QueueIterator<>(front)" in ITER_QUEUE and "import java.util.Iterator;" in ITER_QUEUE
QFILES = {"LinearNode.java": LINEAR_NODE, "QueueADT.java": QUEUE_ADT, "QueueIterator.java": QUEUE_ITER, "LinkedQueue.java": ITER_QUEUE}
QDEMO = """import java.util.Iterator;

public class Line {
    public static void main(String[] args) {
        LinkedQueue<String> line = new LinkedQueue<>();
        line.enqueue("Ana");
        line.enqueue("Ben");
        line.enqueue("Cy");

        Iterator<String> it = line.iterator();
        while (it.hasNext()) {
            System.out.println(it.next());
        }

        // Because LinkedQueue is Iterable, for-each works on it too.
        for (String name : line) {
            System.out.print(name + " ");
        }
        System.out.println();
        System.out.println(line.size());
    }
}
"""
P1 = """import java.util.ArrayList;
import java.util.Iterator;

public class Skip {
    public static void main(String[] args) {
        ArrayList<String> letters = new ArrayList<>();
        letters.add("a");
        letters.add("b");
        letters.add("c");
        letters.add("d");

        Iterator<String> it = letters.iterator();
        String out = "";
        while (it.hasNext()) {
            out += it.next();
            if (it.hasNext()) {
                it.next();
            }
        }
        System.out.println(out);
    }
}
"""
BL = """import java.util.ArrayList;
import java.util.Iterator;

public class Total {
    public static void main(String[] args) {
        ArrayList<Integer> prices = new ArrayList<>();
        prices.add(4);
        prices.add(9);
        prices.add(2);

        Iterator<Integer> it = prices.iterator();
        int total = 0;
        while (it.hasNext()) {
            total += it.next();
        }
        System.out.println(total);
    }
}
"""

LESSON = {
    "id": "coll-iterators",
    "title": "Iterators",
    "summary": "An iterator is an object that hands you the elements of a collection one at a time. Java's for-each loop uses one behind the scenes, and you can write one for your own data structures.",
    "goals": [
        "Use an `Iterator` with `hasNext()` and `next()`",
        "Explain how `Iterator` and `Iterable` fit together, and why for-each works on a collection",
        "Remove elements safely while iterating",
        "Write an iterator class for a linked queue",
    ],
    "cos225": "This follows the iterators part of your Collections and Pre-tree slides: the two interfaces, `hasNext()` and `next()` (and the optional `remove()`), `Scanner` as an iterator, for-each behind the scenes, `forEach`, and adding an iterator to `LinkedQueue`. The slides say iterators come back with trees.",
    "blocks": [
        {"type": "h", "text": "One element at a time"},
        {"type": "p", "text": "An **iterator** is an object that lets you reach each element of a collection, one at a time, without knowing how the collection stores them. It has two essential methods:"},
        {"type": "list", "items": [
            "`boolean hasNext()`: is there another element to hand out?",
            "`T next()`: hand out the next element, and move past it.",
            "Optionally, `void remove()`: remove the element that `next()` just handed out.",
        ]},
        {"type": "p", "text": "You get an iterator by asking a collection for one with `iterator()`:"},
        {"type": "code", "files": {"Walk.java": BASIC}, "run": "Walk",
         "after": "The loop is always the same: while there's a next element, take it. After the last one, `hasNext()` is `false`. An iterator is used up once it reaches the end; to go through the list again, ask for a new one."},

        {"type": "h", "text": "Two interfaces"},
        {"type": "list", "items": [
            "**`Iterator<T>`** describes the object that does the walking: `hasNext()` and `next()`.",
            "**`Iterable<T>`** describes a collection that can produce an iterator. It has one method to write: `Iterator<T> iterator()`.",
        ]},
        {"type": "p", "text": "An iterator always operates on an iterable. `Collection` extends `Iterable`, which is why `ArrayList`, `LinkedList` and every other collection has an `iterator()` method."},

        {"type": "h", "text": "You've used one already"},
        {"type": "p", "text": "`Scanner` implements `Iterator<String>`. Every time you've called `next()` on a `Scanner`, you were calling an iterator method, and `hasNext()` is the other half. (`nextInt()` is a wrapper around `next()` that turns the text into an `int`.) Here a `Scanner` reads words from a string instead of the keyboard:"},
        {"type": "code", "files": {"Words.java": SCAN}, "run": "Words"},

        {"type": "h", "text": "For-each uses an iterator"},
        {"type": "p", "text": "The for-each loop works on anything `Iterable`. Behind the scenes, Java asks the collection for an iterator and calls `hasNext()` and `next()` for you. The first two loops below do exactly the same thing. The third, `forEach`, is a method every `Iterable` has: you pass it what to do with each element, written as a **lambda expression** (`e -> ...` means \"given an element e, do this\")."},
        {"type": "code", "files": {"Ages.java": FOREACH}, "run": "Ages"},

        {"type": "h", "text": "Removing while iterating"},
        {"type": "p", "text": "The explicit loop is needed when you want to **remove** elements as you go. A for-each loop hides its iterator, so you can't call the iterator's `remove()`, and changing the list behind the iterator's back makes its next step fail:"},
        {"type": "error", "id": "iter-cme", "expect": "runtime",
         "prompt": "This tries to remove the marks below 50 inside a for-each loop.",
         "files": {"BadFilter.java": BADREMOVE}, "run": "BadFilter",
         "question": "What goes wrong?",
         "choices": ["It doesn't compile, because for-each loops are read-only", "The list is changed while the hidden iterator is part-way through it, and the iterator throws `ConcurrentModificationException`", "It removes every mark", "Nothing: it prints [72, 91]"],
         "answer": 1,
         "explain": "The loop's hidden iterator notices that the list was modified by something other than itself, and throws. Use an explicit iterator and its own `remove()`.",
         "fix": [["BadFilter.java", """        for (Integer mark : marks) {
            if (mark < 50) {
                marks.remove(mark);
            }
        }""", """        java.util.Iterator<Integer> it = marks.iterator();
        while (it.hasNext()) {
            if (it.next() < 50) {
                it.remove();
            }
        }"""]],
         "fixed_output": "[72, 91]"},
        {"type": "code", "files": {"Filter.java": REMOVE}, "run": "Filter",
         "after": "`it.remove()` removes the element the last `next()` returned, and the iterator stays in step with the list."},

        {"type": "h", "text": "An iterator for LinkedQueue"},
        {"type": "p", "text": "Your own structures can have iterators too. Start with the new iterator class. For a linked structure, an iterator is the traversal loop from unit 16 cut into pieces: it keeps a `current` node, `hasNext()` is the loop's condition (`current != null`), and `next()` is the loop's body and step (take the element, move to the next node)."},
        {"type": "code", "files": QFILES, "hide": ["LinearNode.java", "QueueADT.java", "LinkedQueue.java"], "show": False},
        {"type": "p", "text": "Then `LinkedQueue` promises to be `Iterable` (`implements QueueADT<T>, Iterable<T>`) and writes the one method that promise requires:"},
        {"type": "snippet", "file": "LinkedQueue.java", "code": """    @Override
    public Iterator<T> iterator() {
        return new QueueIterator<>(front);
    }"""},
        {"type": "code", "files": {**QFILES, "Line.java": QDEMO}, "run": "Line", "hide": ["LinearNode.java", "QueueADT.java", "QueueIterator.java", "LinkedQueue.java"],
         "after": "Both loops visit Ana, Ben and Cy from front to rear, and neither removes anything: the queue still holds 3. The same idea works for `ArrayQueue`, `ArrayStack` and `LinkedStack`, and it comes back with trees, where an iterator hands out the nodes in a traversal order."},

        {"type": "h", "text": "Practice"},
        {"type": "predict", "id": "iter-skip", "prompt": "Each trip round the loop may call `next()` twice. What does this print?",
         "files": {"Skip.java": P1}, "run": "Skip",
         "choices": ["abcd", "ac", "bd", "ab"],
         "answer": 1,
         "explain": "Every call to `next()` moves the iterator on. The first call in each trip adds a letter to `out`; the second skips one. So `a` is kept, `b` skipped, `c` kept, `d` skipped."},
        {"type": "blanks", "id": "iter-total", "title": "Add up a list with an iterator",
         "prompt": "Fill in the two iterator calls.",
         "files": {"Total.java": BL.replace("while (it.hasNext())", "while ([[cond]])").replace("total += it.next();", "total += [[take]];")},
         "run": "Total",
         "blanks": {
             "cond": {"accept": ["it.hasNext()"], "hint": "Is there another element?",
                      "wrong": [{"answer": "it.next()", "why": "`next()` returns an element (here an `Integer`), not a `boolean`, so it can't be a loop condition. It would also use up an element."}]},
             "take": {"accept": ["it.next()"], "hint": "Hand out the next element.",
                      "wrong": [{"answer": "it.hasNext()", "why": "`hasNext()` is `true` or `false`; it can't be added to an `int`."}]},
         },
         "explain": "`hasNext()` asks, `next()` takes. 4 + 9 + 2 = 15."},
        {"type": "quiz", "id": "iter-iface",
         "question": "A class `Shelf` should work in a for-each loop: `for (String title : shelf)`. What does it need?",
         "choices": ["To extend `ArrayList`", "To implement `Iterable<String>`, with an `iterator()` method that returns an `Iterator<String>`", "To implement `Iterator<String>` itself", "A method called `forEach`"],
         "answer": 1,
         "explain": "For-each works on anything `Iterable`. The collection hands out an iterator; a separate iterator object does the walking."},
        {"type": "quiz", "id": "iter-linked",
         "question": "In `QueueIterator`, which line of an ordinary linked-list traversal does `hasNext()` correspond to?",
         "choices": ["`current = current.getNext()`", "The loop condition, `current != null`", "`LinearNode<T> current = front`", "`count++`"],
         "answer": 1,
         "explain": "The constructor is the starting point, `hasNext()` is the condition, and `next()` is the body plus the step to the next node."},
        {"type": "quiz", "id": "iter-next-does",
         "question": "What does one call to `it.next()` do?",
         "choices": ["Returns the next element and moves the iterator past it", "Checks whether another element exists", "Removes the next element from the collection", "Returns the element just handed out, again"],
         "answer": 0,
         "explain": "Every call moves on by one. Call it once per lap and store the result if you need the element more than once."},
        {"type": "quiz", "id": "iter-no-more",
         "question": "`hasNext()` is `false`, and the code calls `next()` anyway. What happens?",
         "choices": ["It returns `null`", "It starts again from the first element", "It throws `NoSuchElementException`", "Nothing"],
         "answer": 2,
         "explain": "There's no element to hand out. That's why the loop asks `hasNext()` before every `next()`."},
        {"type": "quiz", "id": "iter-scanner",
         "question": "How is `Scanner` related to iterators?",
         "choices": ["It isn't", "`Scanner` implements `Iterator<String>`: its `hasNext()` and `next()` are the iterator methods", "`Scanner` is an `Iterable`", "`Scanner` can only be used inside a for-each loop"],
         "answer": 1,
         "explain": "Each `next()` hands out the next piece of input. `nextInt()` wraps `next()` and converts the text to an `int`."},
        {"type": "quiz", "id": "iter-foreach-is",
         "question": "What does `for (String s : list) { ... }` do behind the scenes?",
         "choices": ["Calls `list.get(i)` for every index", "Copies the list into an array first", "Sorts the list, then loops", "Asks the list for an iterator, then repeats `hasNext()` and `next()` until there are no more elements"],
         "answer": 3,
         "explain": "For-each works on anything `Iterable`. The loop variable is given each value that `next()` returns."},
        {"type": "quiz", "id": "iter-safe-remove",
         "question": "You need to delete some elements from a list while looping over it. What's the safe way?",
         "choices": ["Call `list.remove(x)` inside a for-each loop", "Use an explicit `Iterator` and call its own `remove()`", "Set the elements to `null`", "It can't be done"],
         "answer": 1,
         "explain": "Changing the list behind a for-each loop's hidden iterator makes it throw `ConcurrentModificationException`. The iterator's own `remove()` keeps the two in step."},
    ],
    "sources": [COLLECTION_TUT, DEV_ITERATING, ITERATOR_API, ITERABLE_API, SCANNER_API, ALGS4_13],
}
