from sources import ALGS4_34, STRING_API, OBJECT_API, JLS_REM
from ds_code import main_class, lines

IDX = main_class("Index", lines(
    'int capacity = 10;',
    'for (int key : new int[] {42, 17, 93, 55, 8}) {',
    '    System.out.println(key + " goes in slot " + key % capacity);',
    '}'))
STR = main_class("StringHash", lines(
    'int capacity = 11;',
    'for (String word : new String[] {"cat", "dog", "act", "tac"}) {',
    '    int hash = word.hashCode();',
    '    System.out.println(word + " " + hash + " slot " + Math.floorMod(hash, capacity));',
    '}'))
BYHAND = main_class("ByHand", lines(
    'String s = "cat";',
    'int h = 0;',
    'for (int i = 0; i < s.length(); i++) {',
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
    "title": "Hash functions",
    "summary": "A hash table finds a value by computing where it should be, instead of searching. A hash function turns a key into a number, and the remainder after dividing by the table's size picks a slot: O(1) on average.",
    "goals": [
        "Explain how a hash table turns a key into an array index",
        "Compute slots with `key % capacity`, and use `hashCode` for strings",
        "Say what makes a good hash function",
        "Override `hashCode` along with `equals`",
    ],
    "cos225": "Hashing ends the course outline. It ties together arrays (the table), linked lists (next lesson's chains) and big O: the point is that a lookup doesn't depend on how many values are stored.",
    "blocks": [
        {"type": "h", "text": "Compute, don't search"},
        {"type": "p", "text": "Finding a value in an unsorted array is O(n); in a balanced search tree, O(log n). A **hash table** aims for O(1): it stores values in an array and uses the value itself to work out which slot it belongs in. To look a value up, compute the slot again and look there."},
        {"type": "p", "text": "For whole-number keys, the simplest hash function is the remainder after dividing by the table's capacity, `key % capacity`, which always gives a slot from 0 to capacity − 1:"},
        {"type": "code", "files": {"Index.java": IDX}, "run": "Index"},

        {"type": "h", "text": "Hash codes"},
        {"type": "p", "text": "Keys that aren't numbers need turning into one first. Every Java object has a `hashCode()` method for this. For a `String`, the documentation gives the formula: each character's code, combined as s[0]·31<sup>n−1</sup> + s[1]·31<sup>n−2</sup> + … + s[n−1]. That's the same as this loop:"},
        {"type": "code", "files": {"ByHand.java": BYHAND}, "run": "ByHand"},
        {"type": "p", "text": "Hash codes can be negative (and large ones overflow `int`), so `Math.floorMod(hash, capacity)` is safer than `%`, whose result takes the sign of the left operand:"},
        {"type": "code", "files": {"StringHash.java": STR}, "run": "StringHash",
         "after": "`cat`, `act` and `tac` have the same letters but different hash codes, because each character is weighted by its position. Even so, different keys can land in the same slot: here `dog` and `tac` both get slot 6. That's a **collision**, and the next lesson deals with it."},

        {"type": "h", "text": "What makes a good hash function"},
        {"type": "list", "items": [
            "**Consistent**: the same key always gives the same hash code, or you'd look in the wrong slot.",
            "**Spread out**: different keys should land in different slots as often as possible, so no slot gets crowded.",
            "**Fast**: computing it must be cheap, or there's no point.",
            "**Equal keys, equal codes**: the `Object` documentation requires that if `a.equals(b)`, then `a.hashCode() == b.hashCode()`. If you override `equals`, override `hashCode` to match.",
        ]},
        {"type": "code", "files": {"Point.java": POINT, "PointTester.java": PT}, "run": "PointTester",
         "after": "`a` and `b` are different objects (`==` is false) but equal by value, and their hash codes match, so a hash table would treat them as the same key."},

        {"type": "h", "text": "Practice"},
        {"type": "answer", "id": "hash-slots",
         "prompt": "A table has capacity 7. Using `key % 7`, which slot does each of the keys 24, 31, 9, 64 and 12 go to? Write the five slot numbers in order.",
         "files": {"Slots.java": SLOTS}, "run": "Slots", "hide": ["Slots.java"], "label": "Slots", "show_output": False,
         "explain": "24 = 3 × 7 + 3; 31 = 4 × 7 + 3; 9 = 7 + 2; 64 = 9 × 7 + 1; 12 = 7 + 5. Note that 24 and 31 collide in slot 3."},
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
    ],
    "sources": [ALGS4_34, STRING_API, OBJECT_API, JLS_REM],
}
