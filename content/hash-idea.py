from sources import ALGS4_34, STRING_API, OBJECT_API, JLS_REM
from ds_code import main_class, lines

DIRECT = """public class DirectTable {
    public static void main(String[] args) {
        // One slot for every possible 7-digit card number: 0 to 9,999,999.
        String[] holders = new String[10_000_000];
        holders[5551342] = "Rosa";
        holders[2317673] = "Sam";
        System.out.println(holders[5551342] + " " + holders[2317673] + " " + holders[4000000]);
        System.out.println(holders.length + " slots for 2 cards");
    }
}
"""
FIRST3 = main_class("FirstThree", lines(
    'int[] cards = {5551342, 5550977, 5551203, 5550369, 2317673};',
    'for (int card : cards) {',
    '    // Integer division by 10000 chops off the last four digits, leaving the',
    '    // first',
    '    // three.',
    '    System.out.println(card + " -> " + card / 10000);',
    '}'))
DIV = main_class("Division", lines(
    'int size = 1009;',
    'int[] cards = {5551342, 5550977, 5551203, 5550369, 2317673};',
    'for (int card : cards) {',
    '    // The remainder after dividing by the table size is always from 0 to size -',
    '    // 1, so',
    '    // it is always a valid index.',
    '    System.out.println(card + " -> " + card % size);',
    '}'))
PRIME = main_class("WhyPrime", lines(
    'int[] keys = {1000, 3000, 4000, 7000, 9000, 12000};',
    'String round = "";',
    'String prime = "";',
    '// The same keys, hashed into a table of 1,000 slots and into a table of 1,009.',
    'for (int key : keys) {',
    '    round += key % 1000 + " ";',
    '    prime += key % 1009 + " ";',
    '}',
    'System.out.println("size 1000: " + round.trim());',
    'System.out.println("size 1009: " + prime.trim());'))
FOLD = """public class Folding {
    // Breaks a 9-digit key into three 3-digit pieces and adds them.
    public static int fold(int key) {
        int first = key / 1000000;
        int middle = key / 1000 % 1000;
        int last = key % 1000;
        return first + middle + last;
    }

    public static void main(String[] args) {
        int key = 271828183;
        int sum = fold(key);
        System.out.println(sum + " " + sum % 1009);
    }
}
"""
FOLDQ = """public class FoldAnswer {
    public static void main(String[] args) {
        int key = 314159265;
        int sum = key / 1000000 + key / 1000 % 1000 + key % 1000;
        System.out.println(sum + " " + sum % 101);
    }
}
"""
STR = main_class("StringHash", lines(
    'int capacity = 11;',
    'for (String word : new String[] {"cat", "dog", "act", "tac"}) {',
    '    // hashCode turns the String into an int. floorMod then turns that into a',
    '    // slot from',
    '    // 0 to 10.',
    '    int hash = word.hashCode();',
    '    System.out.println(word + " " + hash + " slot " + Math.floorMod(hash, capacity));',
    '}'))
BYHAND = main_class("ByHand", lines(
    'String s = "cat";',
    'int h = 0;',
    'for (int i = 0; i < s.length(); i++) {',
    '    // Multiply what there is so far by 31, then add the next character\'s code.',
    '    h = 31 * h + s.charAt(i);',
    '}',
    'System.out.println(h + " " + s.hashCode());'))
POINT = """public class Point {
    private int x;
    private int y;

    public Point(int x, int y) {
        this.x = x;
        this.y = y;
    }

    @Override
    public boolean equals(Object other) {
        if (!(other instanceof Point)) {
            return false;
        }
        Point p = (Point) other;
        return x == p.x && y == p.y;
    }

    // Equal points must have equal hash codes.
    @Override
    public int hashCode() {
        return 31 * x + y;
    }
}
"""
PT = main_class("PointTester", lines(
    'Point a = new Point(2, 3);',
    'Point b = new Point(2, 3);',
    '// Two different objects with equal values, and so with equal hash codes.',
    'System.out.println((a == b) + " " + a.equals(b) + " " + (a.hashCode() == b.hashCode()));'))
SLOTS = main_class("Slots", lines(
    'int[] keys = {24, 31, 9, 64, 12};',
    'String out = "";',
    'for (int key : keys) {',
    '    out += key % 7 + " ";',
    '}',
    'System.out.println(out.trim());'))

LESSON = {
    "id": "hash-idea",
    "title": "Hash tables and hash functions",
    "summary": "A hash table finds a value by computing where it should be, instead of searching. A hash function turns a key into an index of a modest-sized array, which makes lookups constant time when things go well.",
    "goals": [
        "Explain why using the key itself as an array index is fast but impractical",
        "Compute a slot with the division technique, `key % SIZE`, and say why SIZE is usually prime",
        "Hash a long key by folding",
        "Say what makes a good hash function, and how Java's `hashCode` fits in",
    ],
    "cos225": "This follows your Hash tables slides: constant-time lookup as the goal, a key used directly as an index, then a smaller table with a hash function, the division technique with a prime table size, and folding. The slides use phone numbers; this page uses library card numbers. The last section, on Java's `hashCode`, goes a little past the slides.",
    "blocks": [
        {"type": "h", "text": "The goal: constant time"},
        {"type": "p", "text": "Finding a value in an unsorted array or a linked list is O(n). A balanced search tree gets that down to O(log n). A **hash table** aims for a search and retrieval time that doesn't depend on how much data is stored at all: O(1). That's the ideal, and it's rarely achieved perfectly, but hash tables get close enough to be one of the most used structures in programming. A Python dictionary is one."},

        {"type": "h", "text": "The key as an index"},
        {"type": "p", "text": "Arrays already give constant-time access if you know the index. So here's the simplest idea: make the **key** the index. A library gives out seven-digit card numbers, so use an array with one slot for every possible number, from 0 to 9,999,999:"},
        {"type": "code", "files": {"DirectTable.java": DIRECT}, "run": "DirectTable",
         "after": "Looking up a card is a single array access, with no searching. But the library needed ten million slots to hold two cards. A real library might have a few hundred members, so almost all of the array would sit empty. This is fast, and impractical."},

        {"type": "h", "text": "A smaller table and a hash function"},
        {"type": "p", "text": "The fix is a much smaller array, say about 1,000 slots, and a **hash function**: a calculation that turns any key into an index of that array. To store a key, compute its index and put it there. To look it up, compute the index again and look there."},
        {"type": "p", "text": "What should the calculation be? A first attempt: use the first three digits of the card number, which is `key / 10000` in integer arithmetic. That gives an index from 0 to 999:"},
        {"type": "code", "files": {"FirstThree.java": FIRST3}, "run": "FirstThree",
         "after": "Four of the five cards get index 555. Card numbers are given out in blocks, so most of this library's cards start with the same three digits. Two keys wanting the same slot is called a **collision**, and this hash function causes them constantly."},

        {"type": "h", "text": "The division technique"},
        {"type": "p", "text": "A better calculation uses the remainder operator: `key % SIZE`, where SIZE is the size of the table. The remainder is always from 0 to SIZE − 1, so it's always a valid index, and it depends on all of the key's digits, not just the first few. Here it is with a table of 1,009 slots:"},
        {"type": "code", "files": {"Division.java": DIV}, "run": "Division",
         "after": "Five cards, five different slots, even though four of them start with 555."},
        {"type": "p", "text": "Why 1,009 and not a round 1,000? Because 1,009 is a **prime** number. Real keys aren't random: they often share a pattern, such as all ending in 000. A round table size can line up with the pattern and send many keys to the same slot. A prime size doesn't share factors with the pattern, so it spreads the same keys out:"},
        {"type": "code", "files": {"WhyPrime.java": PRIME}, "run": "WhyPrime",
         "after": "With 1,000 slots, every one of these keys collides in slot 0. With 1,009, each gets its own."},

        {"type": "h", "text": "Folding"},
        {"type": "p", "text": "Another technique for long keys is **folding**: break the key into pieces, add the pieces together, then use the division technique on the sum. For the nine-digit key 271-828-183, the pieces are 271, 828 and 183:"},
        {"type": "code", "files": {"Folding.java": FOLD}, "run": "Folding",
         "after": "271 + 828 + 183 = 1282, and 1282 % 1009 = 273, so this key goes in slot 273. Every digit of the key took part."},

        {"type": "h", "text": "Keys that aren't numbers"},
        {"type": "p", "text": "Keys such as names need turning into a number first. Every Java object has a `hashCode()` method for this. For a `String`, the documentation gives the formula: each character's code, combined as s[0]·31<sup>n−1</sup> + s[1]·31<sup>n−2</sup> + … + s[n−1]. That's the same as this loop:"},
        {"type": "code", "files": {"ByHand.java": BYHAND}, "run": "ByHand"},
        {"type": "p", "text": "Hash codes can be negative (and large ones overflow `int`), so `Math.floorMod(hash, capacity)` is safer than `%`, whose result takes the sign of the left operand:"},
        {"type": "code", "files": {"StringHash.java": STR}, "run": "StringHash",
         "after": "`cat`, `act` and `tac` have the same letters but different hash codes, because each character is weighted by its position. Even so, different keys can land in the same slot: here `dog` and `tac` both get slot 6. Collisions can be made rare, but not impossible, and the next lesson deals with them."},

        {"type": "h", "text": "What makes a good hash function"},
        {"type": "list", "items": [
            "**Consistent**: the same key always gives the same index, or you'd look in the wrong slot.",
            "**Spread out**: different keys should land in different slots as often as possible, even when the keys share a pattern.",
            "**Fast**: computing it must be cheap, or there's no point.",
            "**Equal keys, equal codes**: the `Object` documentation requires that if `a.equals(b)`, then `a.hashCode() == b.hashCode()`. If you override `equals`, override `hashCode` to match.",
        ]},
        {"type": "code", "files": {"Point.java": POINT, "PointTester.java": PT}, "run": "PointTester",
         "after": "`a` and `b` are different objects (`==` is false) but equal by value, and their hash codes match, so a hash table would treat them as the same key."},

        {"type": "h", "text": "Practice"},
        {"type": "answer", "id": "hash-slots",
         "prompt": "A table has 7 slots (a prime). Using the division technique, `key % 7`, which slot does each of the keys 24, 31, 9, 64 and 12 go to? Write the five slot numbers in order.",
         "files": {"Slots.java": SLOTS}, "run": "Slots", "hide": ["Slots.java"], "label": "Slots", "show_output": False,
         "explain": "24 = 3 × 7 + 3; 31 = 4 × 7 + 3; 9 = 7 + 2; 64 = 9 × 7 + 1; 12 = 7 + 5. Note that 24 and 31 collide in slot 3."},
        {"type": "answer", "id": "hash-fold",
         "prompt": "Fold the key 314-159-265 in three pieces, then use the division technique with a table of 101 slots. Write the sum of the pieces, then the slot.",
         "files": {"FoldAnswer.java": FOLDQ}, "run": "FoldAnswer", "hide": ["FoldAnswer.java"], "label": "Sum, then slot", "show_output": False,
         "explain": "314 + 159 + 265 = 738, and 738 = 7 × 101 + 31, so the slot is 31."},
        {"type": "quiz", "id": "hash-first3",
         "question": "A table uses the first three digits of a seven-digit card number as its hash function. Why does that work badly for a library whose cards are numbered 5550000, 5550001, 5550002, and so on?",
         "choices": ["Because the result isn't a valid index", "Because nearly every card starts with 555, so nearly every card collides in the same slot", "Because division is too slow", "Because card numbers are too long to divide"],
         "answer": 1,
         "explain": "The hash function only looks at the part of the key that the cards have in common. `key % SIZE` uses the digits that differ."},
        {"type": "quiz", "id": "hash-equals",
         "question": "A class overrides `equals` so two objects with the same id are equal, but doesn't override `hashCode`. What can go wrong in a hash table?",
         "choices": ["Nothing: `equals` is all a hash table uses", "Two equal objects can get different hash codes, land in different slots, and the table won't find one by looking up the other", "The class won't compile", "Every object lands in slot 0"],
         "answer": 1,
         "explain": "The table first uses the hash code to pick a slot, and only then compares with `equals`. If equal objects hash differently, the search looks in the wrong slot."},
        {"type": "quiz", "id": "hash-why",
         "question": "Why is looking up a key in a hash table O(1) on average?",
         "choices": ["Because the table is sorted", "Because the key's slot is computed directly, so the time doesn't depend on how many keys are stored", "Because it uses a binary search", "Because it only stores one key"],
         "answer": 1,
         "explain": "Computing `hash % capacity` costs the same whether the table holds ten keys or a million, as long as few keys share each slot."},
        {"type": "quiz", "id": "hash-direct",
         "question": "Using a seven-digit key directly as an array index gives instant lookups. Why isn't it done that way?",
         "choices": ["Arrays can't be that long", "The array needs a slot for every possible key, ten million of them, and almost all would sit empty", "Lookups would be O(n)", "Keys can't be numbers"],
         "answer": 1,
         "explain": "It trades an enormous amount of memory for speed. A hash function keeps the speed with a table sized for the keys you actually have."},
        {"type": "quiz", "id": "hash-range",
         "question": "A table has 1,009 slots. What indexes can `key % 1009` produce?",
         "choices": ["1 to 1,009", "0 to 1,009", "0 to 1,008", "Any whole number"],
         "answer": 2,
         "explain": "A remainder is always less than what you divide by, and it can be 0. That's exactly the range of valid indexes."},
        {"type": "quiz", "id": "hash-prime",
         "question": "Why is a prime number usually chosen for the table size?",
         "choices": ["Because real keys often share a pattern, and a prime size has no factors in common with it, so the keys spread out", "Prime numbers are faster to divide by", "Java requires it", "A prime table never has collisions"],
         "answer": 0,
         "explain": "With 1,000 slots, keys that all end in 000 all land in slot 0. With 1,009, they scatter. Collisions can still happen, just far less often."},
        {"type": "quiz", "id": "hash-fold-small",
         "question": "Fold the key 111-222-333 into three pieces and hash it into a table of 101 slots. Which slot?",
         "choices": ["666", "6", "65", "60"],
         "answer": 3,
         "explain": "111 + 222 + 333 = 666, and 666 = 6 × 101 + 60, so the remainder is 60."},
        {"type": "quiz", "id": "hash-collision-def",
         "question": "What is a collision?",
         "choices": ["Two different keys hashing to the same slot", "The same key being added twice", "A key that's too long to hash", "A table running out of memory"],
         "answer": 0,
         "explain": "Any table smaller than the set of possible keys must have some. A good hash function makes them rare; the next lesson deals with the ones that remain."},
    ],
    "sources": [ALGS4_34, STRING_API, OBJECT_API, JLS_REM],
}
