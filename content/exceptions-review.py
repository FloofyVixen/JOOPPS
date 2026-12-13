from sources import EXCEPTIONS_TUT, CATCH_TUT, THROWS_TUT, UNCHECKED_TUT, NPE
from ds_code import EMPTY_COLLECTION, main_class, lines

UNHANDLED = """public class Unhandled {
    public static int third(int[] values) {
        return values[2];
    }

    public static void main(String[] args) {
        System.out.println("start");
        System.out.println(third(new int[] {4, 5}));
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
        try {
            System.out.println(third(new int[] {4, 5}));
            System.out.println("this line is skipped");
        } catch (ArrayIndexOutOfBoundsException e) {
            System.out.println("caught: " + e.getMessage());
        } finally {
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
        if (s == null) {
            return 0;
        }
        return s.length();
    }

    public static int lengthOrZeroCatch(String s) {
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
    public static void pause() {
        Thread.sleep(10);
    }

    public static void main(String[] args) {
        pause();
    }
}
"""
CHECKED_FIX = """public class Checked {
    public static void pause() throws InterruptedException {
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
CAUSES = [
    ("Calling a method on a variable that holds `null`", "NullPointerException"),
    ("Reading `values[5]` from an array of length 5", "ArrayIndexOutOfBoundsException"),
    ("Popping a textbook-style stack that holds nothing", "EmptyCollectionException"),
    ("A recursive method with no base case", "StackOverflowError"),
    ("Dividing an `int` by zero", "ArithmeticException"),
]

LESSON = {
    "id": "exceptions-review",
    "title": "Exceptions review",
    "summary": "What an exception is, what happens when one isn't handled and when it is, and the four names the final exam guide asks about: try-catch, throws, EmptyCollectionException and NullPointerException.",
    "goals": [
        "Explain what an exception is, and what handled and unhandled exceptions do, and why",
        "Tell an exception from a true crash",
        "Describe try-catch(-finally) and the `throws` clause",
        "Say what `EmptyCollectionException` and `NullPointerException` are for",
    ],
    "cos225": "The final exam guide asks general questions, without code, on exceptions: what one is, what unhandled and handled exceptions do and why, how an exception differs from a true crash, and try-catch, throws, EmptyCollectionException and NullPointerException. The code here is to make the answers concrete.",
    "blocks": [
        {"type": "h", "text": "What an exception is"},
        {"type": "p", "text": "An **exception** is an event that disrupts the normal flow of a program, such as reading past the end of an array or calling a method on `null`. When it happens, Java creates an exception **object** describing the problem (its type, a message and the stack trace) and **throws** it: normal execution stops at that line, and Java looks back down the call stack for code that will handle it."},

        {"type": "h", "text": "Unhandled: the program crashes"},
        {"type": "p", "text": "If no method on the call stack catches the exception, it reaches the top, and Java ends the program, printing the exception and its stack trace. **Why**: nothing told Java how to continue, and carrying on with a missing or wrong value could do worse damage, so it stops."},
        {"type": "code", "files": {"Unhandled.java": UNHANDLED}, "run": "Unhandled", "expect": "runtime",
         "after": "`start` prints, then `third` throws, `main` doesn't catch it, and the program ends. `end` never prints."},

        {"type": "h", "text": "Handled: the program carries on"},
        {"type": "p", "text": "A `try` block marks code that might throw; a `catch` block for that exception type says what to do instead. If the exception is thrown, the rest of the `try` is skipped, the `catch` runs, and the program continues after it. **Why**: the exception was dealt with, so there's no reason to stop. A `finally` block runs either way, which makes it the place for clean-up."},
        {"type": "code", "files": {"Handled.java": HANDLED}, "run": "Handled"},

        {"type": "h", "text": "An exception isn't a true crash"},
        {"type": "p", "text": "When an unhandled exception ends a program, the problem was **detected**, described and reported: the crash is the result of nobody handling it, and the stack trace says exactly where it started. A true crash, such as the power failing or the process being killed, gives the program no chance to throw anything; it just stops. As the exam guide puts it: exceptions are detected, and a crash is the result."},

        {"type": "h", "text": "throws, and checked exceptions"},
        {"type": "p", "text": "Some exceptions are **checked**: the compiler insists that a method either catches them or declares them with `throws` in its header, passing the responsibility to its caller. Java's `Thread.sleep` can throw the checked `InterruptedException`:"},
        {"type": "code", "files": {"Checked.java": CHECKED}, "expect": "compile"},
        {"type": "code", "files": {"Checked.java": CHECKED_FIX}, "run": "Checked",
         "after": "`pause` declares `throws InterruptedException`, so its caller, `main`, must catch it (or declare it too)."},
        {"type": "p", "text": "Exceptions that extend `RuntimeException`, such as `NullPointerException`, `ArrayIndexOutOfBoundsException` and the course's `EmptyCollectionException`, are **unchecked**: no `throws` or `catch` is required, because they usually signal a programming mistake that should be fixed rather than expected."},

        {"type": "h", "text": "EmptyCollectionException"},
        {"type": "p", "text": "The course textbook's data structures throw an `EmptyCollectionException` whenever an operation needs an element and the structure is **empty**: popping or peeking an empty stack, dequeueing an empty queue, removing from an empty heap. It isn't part of Java; it's a small class of the textbook's own:"},
        {"type": "code", "files": {"EmptyCollectionException.java": EMPTY_COLLECTION}, "show": False},
        {"type": "code", "files": {"EmptyCollectionException.java": EMPTY_COLLECTION, "TinyStack.java": STACK, "EmptyDemo.java": EMPTY},
         "run": "EmptyDemo", "hide": ["EmptyCollectionException.java"]},
        {"type": "p", "text": "Earlier units used Java's built-in equivalents for the same job (`EmptyStackException` for stacks, `NoSuchElementException` for queues). Any of them answers the same question: what should happen when someone asks an empty structure for an element?"},

        {"type": "h", "text": "NullPointerException"},
        {"type": "p", "text": "A `NullPointerException` is thrown when code uses a reference that is `null` as if it referred to an object: calling a method on it, reading a field, or taking its length. Linked lists and trees are full of `null`s (the end of a list, a missing child). You can guard against them with an `if (x == null)` check, or catch the exception, which handles `null` in a different way. The check is usually clearer; both work:"},
        {"type": "code", "files": {"Nulls.java": NULLS}, "run": "Nulls"},

        {"type": "h", "text": "Practice"},
        {"type": "predict", "id": "exc-flow", "prompt": "The loop goes one index too far. What does it print?",
         "files": {"Flow.java": P1}, "run": "Flow",
         "choices": ["1 2 3 oops", "1 2 3", "oops", "The program crashes after 1 2 3"],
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
    ],
    "sources": [EXCEPTIONS_TUT, CATCH_TUT, THROWS_TUT, UNCHECKED_TUT, NPE],
}
