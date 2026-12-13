from sources import EXCEPTIONS_TUT, CATCH_TUT, THROWS_TUT, UNCHECKED_TUT, NPE
from ds_code import EMPTY_COLLECTION, LINEAR_NODE, QUEUE_ADT, main_class, lines

UNHANDLED = """public class Unhandled {
    public static int third(int[] values) {
        return values[2];
    }

    public static void main(String[] args) {
        System.out.println("start");
        System.out.println(third(new int[] {4, 5}));  // the array has no index 2, so third throws, and nothing here catches it
        System.out.println("end");
    }
}
"""
HANDLED = """public class Handled {
    public static int third(int[] values) {
        return values[2];
    }

    public static void main(String[] args) {
        System.out.println("start");
        // try: run this code as normal.
        try {
            System.out.println(third(new int[] {4, 5}));
            System.out.println("this line is skipped");
        } catch (ArrayIndexOutOfBoundsException e) {  // catch: runs only if that exception is thrown inside the try
            System.out.println("caught: " + e.getMessage());
        } finally {  // finally: runs either way
            System.out.println("finally always runs");
        }
        System.out.println("end");
    }
}
"""
STACK = """public class TinyStack {
    private int[] values = new int[10];
    private int top = 0;

    public void push(int value) {
        values[top] = value;
        top++;
    }

    public int pop() {
        if (top == 0) {
            // Nothing to pop. Throwing an exception that names the problem tells the caller exactly what went wrong.
            throw new EmptyCollectionException("stack");
        }
        top--;
        return values[top];
    }
}
"""
EMPTY = main_class("EmptyDemo", lines(
    'TinyStack s = new TinyStack();',
    's.push(7);',
    'try {',
    '    System.out.println(s.pop());',
    '    System.out.println(s.pop());',
    '} catch (EmptyCollectionException e) {',
    '    System.out.println(e.getMessage());',
    '}'))
NULLS = """public class Nulls {
    public static int lengthOrZeroCheck(String s) {
        // Way 1: check for null before using the reference.
        if (s == null) {
            return 0;
        }
        return s.length();
    }

    public static int lengthOrZeroCatch(String s) {
        // Way 2: go ahead, and catch the NullPointerException if s turns out to be null.
        try {
            return s.length();
        } catch (NullPointerException e) {
            return 0;
        }
    }

    public static void main(String[] args) {
        System.out.println(lengthOrZeroCheck("node") + " " + lengthOrZeroCheck(null));
        System.out.println(lengthOrZeroCatch("node") + " " + lengthOrZeroCatch(null));
    }
}
"""
CHECKED = """public class Checked {
    public static void pause() {  // no throws clause here, and no try-catch inside
        Thread.sleep(10);
    }

    public static void main(String[] args) {
        pause();
    }
}
"""
CHECKED_FIX = """public class Checked {
    public static void pause() throws InterruptedException {  // throws: this method passes the exception on to its caller
        Thread.sleep(10);
    }

    public static void main(String[] args) {
        try {
            pause();
            System.out.println("rested");
        } catch (InterruptedException e) {
            System.out.println("interrupted");
        }
    }
}
"""
P1 = """public class Flow {
    public static void main(String[] args) {
        int[] data = {1, 2, 3};
        String out = "";
        for (int i = 0; i <= 3; i++) {
            try {
                out += data[i] + " ";
            } catch (ArrayIndexOutOfBoundsException e) {
                out += "oops ";
            }
        }
        System.out.println(out.trim());
    }
}
"""
P2 = """public class Flow2 {
    public static void main(String[] args) {
        String s = null;
        try {
            System.out.println("a");
            System.out.println(s.length());
            System.out.println("b");
        } catch (NullPointerException e) {
            System.out.println("c");
        } finally {
            System.out.println("d");
        }
        System.out.println("e");
    }
}
"""
BARE_QUEUE = """public class LinkedQueue<T> implements QueueADT<T> {
    private LinearNode<T> front;  // null whenever the queue is empty
    private LinearNode<T> rear;
    private int count;

    @Override
    public void enqueue(T element) {
        LinearNode<T> node = new LinearNode<>(element);
        if (isEmpty()) {
            front = node;
        } else {
            rear.setNext(node);
        }
        rear = node;
        count++;
    }

    @Override
    public T dequeue() {
        T result = front.getElement();
        front = front.getNext();
        count--;
        if (isEmpty()) {
            rear = null;
        }
        return result;
    }

    @Override
    public T getFront() {
        return front.getElement();
    }

    @Override
    public boolean isEmpty() {
        return count == 0;
    }

    @Override
    public int size() {
        return count;
    }
}
"""
SAFE_QUEUE = BARE_QUEUE.replace("""    public T dequeue() {
        T result = front.getElement();
        front = front.getNext();
        count--;
        if (isEmpty()) {
            rear = null;
        }
        return result;
    }""", """    public T dequeue() {
        try {
            // If the queue is empty, front is null, and this first line throws.
            T result = front.getElement();
            front = front.getNext();
            count--;
            if (isEmpty()) {
                rear = null;
            }
            return result;
        } catch (NullPointerException e) {
            // Report what really went wrong: the queue is empty.
            throw new EmptyCollectionException("queue");
        }
    }""").replace("""    public T getFront() {
        return front.getElement();
    }""", """    public T getFront() {
        try {
            return front.getElement();
        } catch (NullPointerException e) {
            throw new EmptyCollectionException("queue");
        }
    }""")
assert SAFE_QUEUE.count("catch (NullPointerException e)") == 2
QBASE = {"LinearNode.java": LINEAR_NODE, "QueueADT.java": QUEUE_ADT}
BARE_DEMO = main_class("EmptyLine", lines(
    'LinkedQueue<String> line = new LinkedQueue<>();',
    'line.enqueue("Ana");',
    'System.out.println(line.dequeue());  // Ana leaves, so the queue is now empty',
    'System.out.println(line.dequeue());  // front is null, so this call throws',
    'System.out.println("still running");'))
SAFE_DEMO = main_class("SafeLine", lines(
    'LinkedQueue<String> line = new LinkedQueue<>();',
    'line.enqueue("Ana");',
    'System.out.println(line.dequeue());',
    '// The caller knows the queue might be empty, and says what to do if it is.',
    'try {',
    '    System.out.println(line.dequeue());',
    '} catch (EmptyCollectionException e) {',
    '    System.out.println("Nobody is waiting. " + e.getMessage());',
    '}',
    'line.enqueue("Ben");',
    'System.out.println(line.getFront() + " " + line.size());'))
CAUSES = [
    ("Calling a method on a variable that holds `null`", "NullPointerException"),
    ("Reading `values[5]` from an array of length 5", "ArrayIndexOutOfBoundsException"),
    ("Popping a textbook-style stack that holds nothing", "EmptyCollectionException"),
    ("A recursive method with no base case", "StackOverflowError"),
    ("Dividing an `int` by zero", "ArithmeticException"),
]

LESSON = {
    "id": "coll-exceptions",
    "title": "Exceptions and try-catch",
    "summary": "What an exception is, what happens when one isn't handled and when it is, and how try-catch lets a data structure such as a linked queue cope with being empty. Covers the four names the final exam guide asks about: try-catch, throws, EmptyCollectionException and NullPointerException.",
    "goals": [
        "Explain what an exception is, and what handled and unhandled exceptions do, and why",
        "Tell an exception from a true crash",
        "Use try-catch where a linked structure has to dodge a null",
        "Say what `throws`, `EmptyCollectionException` and `NullPointerException` are for",
    ],
    "cos225": "This follows the exception-handling part of your Pre-tree slides: exceptions aren't crashes, unhandled ones usually end the program, handled ones let it continue, and try-catch goes wherever the linked queue needs to dodge nulls (dequeue and peek). The final exam guide asks general questions, without code, on the same ideas, plus throws, EmptyCollectionException and NullPointerException.",
    "blocks": [
        {"type": "h", "text": "What an exception is"},
        {"type": "p", "text": "An **exception** is an event that disrupts the normal flow of a program, such as reading past the end of an array or calling a method on `null`. You've been getting them for a while: null references, dividing by zero, a file that isn't found. When one happens, Java creates an exception **object** describing the problem (its type, a message and the stack trace) and **throws** it: normal execution stops at that line, and Java looks back down the call stack for code that will handle it."},

        {"type": "h", "text": "Unhandled: the program ends"},
        {"type": "p", "text": "If no method on the call stack catches the exception, it reaches the top, and Java ends the program, printing the exception and its stack trace. The final exam guide's short answer for what an unhandled exception does is \"crash the program\". **Why**: nothing told Java how to continue, and the program is likely too unstable to carry on safely with a missing or wrong value, so Java rarely tries."},
        {"type": "code", "files": {"Unhandled.java": UNHANDLED}, "run": "Unhandled", "expect": "runtime",
         "after": "`start` prints, then `third` throws, `main` doesn't catch it, and the program ends. `end` never prints."},

        {"type": "h", "text": "Handled: the program carries on"},
        {"type": "p", "text": "Sometimes an exception is something you want to account for instead. That's what **try-catch** is for, and it has two required parts. The `try` block is the code you want to run, executed as normal. The `catch` block (there can be several) is the code to run **in the event of an exception**. If the exception is thrown, the rest of the `try` is skipped, the `catch` runs, and the program continues after it. The guide's short answer for a handled exception: it doesn't crash the program. **Why**: the exception was dealt with, so there's no reason to stop. An optional `finally` block runs either way, which makes it the place for clean-up."},
        {"type": "code", "files": {"Handled.java": HANDLED}, "run": "Handled"},

        {"type": "h", "text": "An exception isn't a true crash"},
        {"type": "p", "text": "Your slides are firm that an exception is not itself a crash, and the exam guide asks how an exception being thrown is different from a **true** crash. The answer has two parts. First, exceptions are **detected**: Java noticed the problem, described it and reported it, and the program ending is the *result* of nobody handling it. The stack trace even says where it started. Second, a true crash, such as the power failing or the process being killed, gives the program no time to throw anything; it just stops. In the guide's words: \"Exceptions are detected, and crash is a result\", and if we truly crash our programs, \"they won't have time to throw an exception\"."},

        {"type": "h", "text": "Dodging nulls in a linked queue"},
        {"type": "p", "text": "Data structures are where this matters in this course. Here's a linked queue with nothing to protect it. When the queue is empty, `front` is `null`, so `front.getElement()` in `dequeue` and `getFront` calls a method on `null`:"},
        {"type": "code", "files": {**QBASE, "LinkedQueue.java": BARE_QUEUE}, "hide": list(QBASE), "show": False, "collapsed": True},
        {"type": "code", "files": {**QBASE, "LinkedQueue.java": BARE_QUEUE, "EmptyLine.java": BARE_DEMO}, "run": "EmptyLine", "hide": list(QBASE) + ["LinkedQueue.java"], "expect": "runtime",
         "after": "The second `dequeue` throws a `NullPointerException` from inside the queue, nothing handles it, and the program ends. The message is accurate, but it talks about the queue's private `front` field, which means nothing to whoever is using the queue."},
        {"type": "p", "text": "When dequeueing, what we want to **try** is removing and returning the front element. Should that fail, we use **catch** to control the error. Here the catch block replaces the `NullPointerException` with one that says what actually went wrong, an `EmptyCollectionException`:"},
        {"type": "code", "files": {**QBASE, "EmptyCollectionException.java": EMPTY_COLLECTION, "LinkedQueue.java": SAFE_QUEUE}, "hide": list(QBASE) + ["EmptyCollectionException.java"], "show": False, "collapsed": True},
        {"type": "snippet", "file": "LinkedQueue.java", "code": """    public T dequeue() {
        try {
            // If the queue is empty, front is null, and this first line throws.
            T result = front.getElement();
            front = front.getNext();
            count--;
            if (isEmpty()) {
                rear = null;
            }
            return result;
        } catch (NullPointerException e) {
            // Report what really went wrong: the queue is empty.
            throw new EmptyCollectionException("queue");
        }
    }"""},
        {"type": "p", "text": "If `front` is `null`, the very first line of the `try` throws, so none of the lines after it run and the queue is left exactly as it was. Now code that uses the queue can handle an empty queue and keep going:"},
        {"type": "code", "files": {**QBASE, "EmptyCollectionException.java": EMPTY_COLLECTION, "LinkedQueue.java": SAFE_QUEUE, "SafeLine.java": SAFE_DEMO}, "run": "SafeLine",
         "hide": list(QBASE) + ["EmptyCollectionException.java", "LinkedQueue.java"],
         "after": "The second `dequeue` fails, the `catch` in `main` reports it, and the program carries on: Ben joins the queue and is at the front."},
        {"type": "note", "label": "In your lecture code", "text": "Your class's `LinkedQueue` calls its fields `head` and `tail` and its `dequeue` returns `null` for an empty queue, while its `getFront` calls `head.getElement()` unguarded, like the first version above. The catch block written in lecture may do something different from this one (print a message, or return `null`). The pattern is the same: try the normal thing, and use catch to control what happens when it fails."},

        {"type": "h", "text": "throws, and checked exceptions"},
        {"type": "p", "text": "Some exceptions are **checked**: the compiler insists that a method either catches them or declares them with `throws` in its header, passing the responsibility to its caller. Java's `Thread.sleep` can throw the checked `InterruptedException`:"},
        {"type": "code", "files": {"Checked.java": CHECKED}, "expect": "compile"},
        {"type": "code", "files": {"Checked.java": CHECKED_FIX}, "run": "Checked",
         "after": "`pause` declares `throws InterruptedException`, so its caller, `main`, must catch it (or declare it too)."},
        {"type": "p", "text": "Exceptions that extend `RuntimeException`, such as `NullPointerException`, `ArrayIndexOutOfBoundsException` and the course's `EmptyCollectionException`, are **unchecked**: no `throws` or `catch` is required, because they usually signal a programming mistake that should be fixed rather than expected."},

        {"type": "h", "text": "EmptyCollectionException"},
        {"type": "p", "text": "The exam guide's line for this one: \"We use this when any structure we use is empty.\" Textbook-style data structures throw an `EmptyCollectionException` whenever an operation needs an element and the structure is **empty**: popping or peeking an empty stack, dequeueing an empty queue, removing from an empty heap. It isn't part of Java; it's a small class you add to your project:"},
        {"type": "code", "files": {"EmptyCollectionException.java": EMPTY_COLLECTION}, "show": False},
        {"type": "code", "files": {"EmptyCollectionException.java": EMPTY_COLLECTION, "TinyStack.java": STACK, "EmptyDemo.java": EMPTY},
         "run": "EmptyDemo", "hide": ["EmptyCollectionException.java"]},
        {"type": "p", "text": "Earlier units used Java's built-in equivalents for the same job (`EmptyStackException` for stacks, `NoSuchElementException` for queues). Any of them answers the same question: what should happen when someone asks an empty structure for an element?"},

        {"type": "h", "text": "NullPointerException"},
        {"type": "p", "text": "A `NullPointerException` is thrown when code uses a reference that is `null` as if it referred to an object: calling a method on it, reading a field, or taking its length. Linked lists and trees are full of `null`s (the end of a list, a missing child). You can guard against them with an `if (x == null)` check, or catch the exception, which the exam guide describes as a way \"to catch null in a different way\". Both work:"},
        {"type": "code", "files": {"Nulls.java": NULLS}, "run": "Nulls"},

        {"type": "h", "text": "Practice"},
        {"type": "predict", "id": "exc-flow", "prompt": "The loop goes one index too far. What does it print?",
         "files": {"Flow.java": P1}, "run": "Flow",
         "choices": ["1 2 3 oops", "1 2 3", "oops", "The program ends with an exception after 1 2 3"],
         "answer": 0,
         "explain": "The `try` is inside the loop, so the bad index is caught, `oops` is added, and the loop (which was ending anyway) finishes normally."},
        {"type": "predict", "id": "exc-flow2", "prompt": "What does this print?",
         "files": {"Flow2.java": P2}, "run": "Flow2",
         "choices": ["a\nc\nd\ne", "a\nb\nd\ne", "a\nc\ne", "a\nc\nd"],
         "answer": 0,
         "explain": "`a` prints; `s.length()` throws, so `b` is skipped; the catch prints `c`; `finally` prints `d`; then the program continues with `e`."},
        {"type": "match", "id": "exc-causes", "prompt": "Match each situation with what Java throws.",
         "options": ["NullPointerException", "ArrayIndexOutOfBoundsException", "EmptyCollectionException", "StackOverflowError", "ArithmeticException"],
         "items": [{"text": t, "answer": a} for t, a in CAUSES]},
        {"type": "quiz", "id": "exc-parts",
         "question": "What are the two required parts of a try-catch, and what does each hold?",
         "choices": ["`try` holds the code to run if something goes wrong; `catch` holds the normal code", "`try` holds the code to run as normal; `catch` holds the code to run if an exception is thrown", "`try` holds the test; `catch` holds the loop", "`try` and `finally`; `catch` is optional"],
         "answer": 1,
         "explain": "The `try` block runs like any other code. A `catch` block only runs when the exception it names is thrown inside the `try`."},
        {"type": "quiz", "id": "exc-queue",
         "question": "In the linked queue above, why does calling `dequeue` on an empty queue raise a `NullPointerException` in the first place?",
         "choices": ["Because `count` is 0", "Because `front` is `null`, and `front.getElement()` calls a method on `null`", "Because queues can't be empty", "Because `rear` wasn't updated"],
         "answer": 1,
         "explain": "An empty linked queue has no nodes, so `front` holds `null`. Wrapping that line in a `try` and catching the exception is how the queue dodges the null."},
        {"type": "quiz", "id": "exc-unhandled",
         "question": "What happens when an exception is thrown and no method on the call stack catches it?",
         "choices": ["Java skips the bad line and carries on", "The program ends, printing the exception and its stack trace", "The method returns 0", "The compiler refuses to compile the program"],
         "answer": 1,
         "explain": "An unhandled exception travels up the call stack; if it reaches the top, the program stops and Java reports it."},
        {"type": "quiz", "id": "exc-throws",
         "question": "What does `throws InterruptedException` in a method header mean?",
         "choices": ["The method always throws that exception", "The method might throw it and doesn't handle it, so its callers must catch or declare it", "The method catches that exception", "The exception will be ignored"],
         "answer": 1,
         "explain": "`throws` declares a checked exception the method may pass on. Catching happens with `try`/`catch`."},
        {"type": "quiz", "id": "exc-skip-rest",
         "question": "A `try` block has four statements, and the second one throws an exception that the `catch` handles. What runs?",
         "choices": ["All four statements, then the `catch`", "Only the `catch`", "The first statement, then the `catch` block, then the code after the try-catch; statements three and four are skipped", "The first statement, then the program ends"],
         "answer": 2,
         "explain": "Execution leaves the `try` at the moment of the throw and never comes back to it."},
        {"type": "quiz", "id": "exc-unchecked",
         "question": "`EmptyCollectionException extends RuntimeException`. What does that mean for code that calls `pop()`?",
         "choices": ["It must always be inside a try-catch", "It's unchecked: the compiler doesn't require a `catch` or a `throws`, though you may still catch it", "The exception can never be thrown", "The method must be `static`"],
         "answer": 1,
         "explain": "Only checked exceptions (such as `InterruptedException`) force you to catch or declare them. Runtime exceptions usually point at a mistake to fix."},
        {"type": "quiz", "id": "exc-finally",
         "question": "When does a `finally` block run?",
         "choices": ["Only if an exception was thrown", "Only if no exception was thrown", "Never, unless it's called", "Whether or not an exception was thrown"],
         "answer": 3,
         "explain": "That makes it the place for clean-up that has to happen either way."},
        {"type": "quiz", "id": "exc-two-ways",
         "question": "A method might be given a `null` reference. Which statement about the two ways of dealing with it is true?",
         "choices": ["An `if (x == null)` check avoids the exception; a try-catch lets it happen and then handles the `NullPointerException`", "Only the `if` check works", "Only try-catch works", "Neither works: `null` always ends the program"],
         "answer": 0,
         "explain": "Both dodge the null. The exam guide's phrase for the second is catching null \"in a different way\"."},
    ],
    "sources": [EXCEPTIONS_TUT, CATCH_TUT, THROWS_TUT, UNCHECKED_TUT, NPE],
}
