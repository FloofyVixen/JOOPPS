from sources import OBJECT_TOSTRING, OBJECT_TUT, OVERRIDE_TUT, HEL_4_1

SONG_NO_TS = """// This version of Song has no toString method.
public class Song {
    public String title;
    public String artist;
    public int seconds;

    public Song(String title, String artist, int seconds) {
        this.title = title;
        this.artist = artist;
        this.seconds = seconds;
    }
}
"""

TESTER = """public class SongTester {
    public static void main(String[] args) {
        Song first = new Song("Blue Hour", "The Lanterns", 214);
        // Printing an object calls its toString. Song has none of its own yet, so
        // Java's built-
        // in one runs.
        System.out.println(first);
    }
}
"""

SONG_TS = """public class Song {
    public String title;
    public String artist;
    public int seconds;

    public Song(String title, String artist, int seconds) {
        this.title = title;
        this.artist = artist;
        this.seconds = seconds;
    }

    // toString builds a description and returns it. It doesn't print anything itself.
    @Override
    public String toString() {
        return title + " by " + artist + " (" + seconds + "s)";
    }
}
"""

TESTER2 = """public class SongTester {
    public static void main(String[] args) {
        Song first = new Song("Blue Hour", "The Lanterns", 214);
        Song second = new Song("Low Tide", "Mira Holt", 187);

        // println calls toString for you...
        System.out.println(first);
        // ...and so does joining an object to text with +.
        System.out.println("Up next: " + second);

        // You can also call it yourself. What comes back is an ordinary String.
        String label = first.toString();
        System.out.println(label.length() + " characters");
    }
}
"""

LESSON = {
    "id": "classes-tostring",
    "title": "toString: printing objects",
    "summary": "Teach your class how to describe itself as text, so `println` shows something useful.",
    "goals": [
        "Explain the odd text `println` shows for an object without `toString`",
        "Write a `toString` method that returns a description",
        "Know that `toString` returns text and doesn't print it",
    ],
    "cos225": "COS 225 homework often asks you to \"implement a toString() method\" with an exact format, and checks your program's output line by line. Getting `toString` right is usually what makes that output match.",
    "blocks": [
        {"type": "h", "text": "Printing an object"},
        {"type": "code", "files": {"Song.java": SONG_NO_TS, "SongTester.java": TESTER}, "run": "SongTester",
         "after": "Your output will show different characters after the `@`. They change from run to run."},
        {"type": "p", "text": "Every Java class automatically comes with a `toString` method, inherited from Java's built-in `Object` class. You'll learn exactly how that works in the inheritance units. The built-in version returns the class name, an `@`, and a number in hexadecimal. That's rarely what you want to see."},

        {"type": "h", "text": "Writing your own toString"},
        {"type": "p", "text": "To replace it, write a method with exactly this header: `public String toString()`. It must **return** a `String`. `println` calls it for you whenever you print the object, and so does `+` when you join an object to text."},
        {"type": "code", "files": {"Song.java": SONG_TS, "SongTester.java": TESTER2}, "run": "SongTester"},
        {"type": "list", "items": [
            "`@Override` tells the compiler \"this replaces an inherited method\". It's optional, but if you misspell the method name, it turns a silent bug into a compile error.",
            "`\"Up next: \" + second` calls `second.toString()` automatically.",
            "You can also call `toString()` yourself. It's an ordinary method that returns a `String`.",
        ]},
        {"type": "note", "label": "Return, don't print",
         "text": "`toString` builds the text and hands it back. Whoever called it decides what to do with it, such as print it, store it, or join it to other text. Putting `System.out.println` inside `toString` is a common mistake."},
        {"type": "error", "id": "tostring-void",
         "prompt": "This `toString` prints instead of returning.",
         "files": {"Song.java": """public class Song {
    public String title;
    public String artist;

    public Song(String title, String artist) {
        this.title = title;
        this.artist = artist;
    }

    public void toString() {
        System.out.println(title + " by " + artist);
    }
}
""", "SongTester.java": """public class SongTester {
    public static void main(String[] args) {
        System.out.println(new Song("Blue Hour", "The Lanterns"));
    }
}
"""},
         "run": "SongTester", "expect": "compile",
         "question": "What does the message say is wrong?",
         "choices": ["`toString` must be `private`",
                     "The return type `void` doesn't match the inherited `toString`, which returns `String`",
                     "`println` can't be used inside a class",
                     "A class can't have both a constructor and `toString`"],
         "answer": 1,
         "explain": "To replace the inherited `toString`, your version must return a `String`. Change `void` to `String`, and change the `println` to a `return`.",
         "fix": [["Song.java", "public void toString() {\n        System.out.println(title + \" by \" + artist);",
                  "public String toString() {\n        return title + \" by \" + artist;"]],
         "fixed_output": "Blue Hour by The Lanterns"},

        {"type": "h", "text": "Practice"},
        {"type": "blanks", "id": "tostring-recipe", "title": "Describe a recipe",
         "prompt": "Write `toString` so a `Recipe` prints as `Tomato soup (serves 4)`.",
         "files": {"Recipe.java": """public class Recipe {
    public String name;
    public int servings;

    public Recipe(String name, int servings) {
        this.name = name;
        this.servings = servings;
    }

    @Override
    public [[rtype]] toString() {
        [[kw]] name + " (serves " + [[field]] + ")";
    }
}
""", "RecipeTester.java": """public class RecipeTester {
    public static void main(String[] args) {
        Recipe soup = new Recipe("Tomato soup", 4);
        Recipe bread = new Recipe("Flatbread", 6);
        System.out.println(soup);
        System.out.println(bread);
    }
}
"""},
         "run": "RecipeTester", "output": "Tomato soup (serves 4)\nFlatbread (serves 6)",
         "blanks": {
             "rtype": {"accept": ["String"], "hint": "What type of value does `toString` hand back?",
                       "wrong": [{"answer": "void", "why": "The inherited `toString` returns a `String`, so yours must too. `@Override` makes the compiler point this out right away."},
                                 {"answer": "string", "why": "The type is `String`, with a capital S."}]},
             "kw": {"accept": ["return"], "hint": "Send the text back to the caller.",
                    "wrong": [{"answer": "System.out.println(", "why": "That would print instead of returning, and the parentheses wouldn't match. `toString` must `return` its text."}]},
             "field": {"accept": ["servings", "this.servings"], "hint": "Which field holds the number of servings?",
                       "wrong": [{"answer": "\"servings\"", "why": "In quotes, `\"servings\"` is the word itself, so every recipe would print \"(serves servings)\". Without quotes, it's the field's value."}]},
         },
         "explain": "`println(soup)` calls `soup.toString()`, which returns the text, and `println` prints it."},
        {"type": "quiz", "id": "tostring-when-called",
         "question": "`Song s = new Song(\"Low Tide\", \"Mira Holt\", 187);` Which line does not call `s.toString()`?",
         "choices": ["`System.out.println(s);`", "`String t = \"Song: \" + s;`", "`System.out.println(s.title);`", "`String u = s.toString();`"],
         "answer": 2,
         "explain": "`s.title` is already a `String` field, so it's printed directly. The other three need `s` as text: printing it, joining it with `+`, or calling the method yourself."},
        {"type": "quiz", "id": "tostring-default",
         "question": "A class has no `toString` method. What does `System.out.println(song);` show?",
         "choices": ["Nothing", "The values of all the fields", "The class name, an `@`, and a code, something like `Song@1b6d3586`", "A compile error"],
         "answer": 2,
         "explain": "Every object has a built-in `toString` that gives the class name and a hash code. It's rarely what you want, which is why classes write their own."},
        {"type": "quiz", "id": "tostring-header",
         "question": "Which header is right for `toString`?",
         "choices": ["`public String toString()`", "`public void toString()`", "`public String tostring()`", "`public static String toString(Song s)`"],
         "answer": 0,
         "explain": "It returns a `String`, takes no parameters, and is spelled with a capital S. Anything else is a different method that `println` won't use."},
        {"type": "predict", "id": "tostring-join",
         "prompt": "What does this print?",
         "files": {"Tea.java": """public class Tea {
    public String kind;
    public int minutes;

    public Tea(String kind, int minutes) {
        this.kind = kind;
        this.minutes = minutes;
    }

    @Override
    public String toString() {
        return kind + " (" + minutes + " min)";
    }
}
""", "TeaTester.java": """public class TeaTester {
    public static void main(String[] args) {
        Tea tea = new Tea("mint", 4);
        System.out.println("Brew: " + tea);
    }
}
"""},
         "run": "TeaTester",
         "choices": ["Brew: Tea", "Brew: mint (4 min)", "Brew: mint 4", "Brew: tea"],
         "answer": 1,
         "explain": "Joining an object to text with `+` calls its `toString`, and the text it returns is added to the line."},
        {"type": "quiz", "id": "tostring-override",
         "question": "What is `@Override` above `toString` for?",
         "choices": ["It makes the method run faster", "It prints the object automatically", "It's required, or the method won't compile", "It asks the compiler to check that this method really replaces an existing one, so a typo in the name is caught"],
         "answer": 3,
         "explain": "Without it, a misspelled `tostring()` compiles as a brand-new method and `println` goes on using the built-in one."},
    ],
    "sources": [OBJECT_TOSTRING, OBJECT_TUT, OVERRIDE_TUT, HEL_4_1],
}
