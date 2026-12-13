from sources import ALGS4_34, ALGS4_13
from ds_code import CHAIN_FILES, PROBE_FILES, NODE, CHAIN_TABLE, PROBE_TABLE, main_class, lines, doc

CH = main_class("Chains", lines(
    'ChainTable t = new ChainTable(5);',
    'for (int key : new int[] {12, 7, 22, 3, 17, 40}) {',
    '    t.add(key);',
    '}',
    '// One line per slot, showing that slot\'s chain from head to tail.',
    'System.out.println(t);',
    'System.out.println(t.contains(22) + " " + t.contains(32) + " " + t.size());'))
PR = main_class("Probing", lines(
    'ProbeTable t = new ProbeTable(7);',
    'for (int key : new int[] {10, 3, 17, 24, 6}) {',
    '    // The array is printed after each add. Every key here except 6 belongs in',
    '    // slot 3.',
    '    t.add(key);',
    '    System.out.println(t.arrayString());',
    '}',
    'System.out.println(t.contains(24) + " " + t.contains(31));'))
RING = main_class("Ring", lines(
    'ProbeTable t = new ProbeTable(8);',
    't.add(15);',
    't.add(23);',
    'System.out.println(t.arrayString());',
    'System.out.println(t.contains(23) + " " + t.contains(31));'))
FULL = main_class("Full", lines(
    'ProbeTable t = new ProbeTable(4);',
    'for (int key : new int[] {8, 5, 14, 3}) {',
    '    t.add(key);',
    '}',
    'System.out.println(t.arrayString());',
    'System.out.println(t.contains(12));  // checks every slot once, then gives up',
    't.add(12);  // there is no free slot anywhere, so add throws'))
ONE = main_class("SizeOne", lines(
    '// Only one slot, so every key hashes to index 0.',
    'ChainTable t = new ChainTable(1);',
    'for (int key : new int[] {12, 7, 22, 3}) {',
    '    t.add(key);',
    '}',
    'System.out.println(t);'))
T1 = main_class("ProbeTrace", lines(
    'ProbeTable t = new ProbeTable(8);',
    'for (int key : new int[] {9, 17, 4, 25, 12}) {',
    '    t.add(key);',
    '}',
    'System.out.println(t.arrayString());'))
A1 = main_class("ChainAnswer", lines(
    'ChainTable t = new ChainTable(4);',
    'for (int key : new int[] {5, 9, 2, 13, 6}) {',
    '    t.add(key);',
    '}',
    'System.out.println(t.toString().split("\\n")[1].substring(3));'))
ITEMS = [
    ("Looking up a key in a hash table with few keys per slot", "O(1)", "Compute the slot, then check a short chain or a few probes."),
    ("Looking up a key when every key has landed in the same slot", "O(n)", "The table has become one long linked list (or one long run of probes)."),
    ("Adding a key at the head of its slot's chain (after checking it isn't there)", "O(1)", "On average; the duplicate check walks one short chain."),
    ("Resizing the table and re-inserting every key", "O(n)", "Every key is hashed again into the new array."),
    ("Finding the smallest key in a hash table", "O(n)", "Hashing scatters keys with no order, so you must look at all of them."),
]

LESSON = {
    "id": "hash-collisions",
    "title": "Collisions",
    "summary": "When two keys hash to the same slot, the table needs a plan for where the second one goes and how to find it again. Open addressing moves on to another slot; chaining keeps a linked list in each slot. Either way, the table stays fast only while collisions are rare.",
    "goals": [
        "Resolve collisions with open addressing and linear probing, and trace the table's array",
        "Say when a linear-probing search stops",
        "Resolve collisions with chaining, using linked nodes",
        "Name the three things a hash table's running time depends on",
    ],
    "cos225": "This follows the second half of your Hash tables slides: open addressing with linear probing (the table as a ring), clustering, chaining, and the three factors that decide the running time. Chaining is linked lists again (unit 16), and probing wraps around with `%` like unit 19's circular queue.",
    "blocks": [
        {"type": "h", "text": "Two questions"},
        {"type": "p", "text": "A good hash function makes collisions rare, but any table smaller than the set of possible keys will have some. So every hash table has to answer two questions about a key whose slot is already taken: **where do we insert it**, and **how do we find it later**?"},

        {"type": "h", "text": "Open addressing with linear probing"},
        {"type": "p", "text": "In **open addressing**, every key lives in the array itself, one per slot. If a key's own slot is taken, it goes in another one. **Linear probing** is the simplest rule for which: try the **next** slot, then the next, until a free one turns up."},
        {"type": "code", "files": PROBE_FILES, "show": False},
        {"type": "code", "files": {**PROBE_FILES, "Probing.java": PR}, "run": "Probing", "hide": ["ProbeTable.java"]},
        {"type": "diagram", "kind": "array", "state": "[6, _, _, 10, 3, 17, 24]", "files": {**PROBE_FILES, "Probing.java": PR}, "run": "Probing", "line": -2,
         "caption": "10, 3, 17 and 24 all belong in slot 3, so each takes the next free slot after it, ending with 24 in slot 6. Then 6 finds its own slot, 6, taken, and wraps around to slot 0."},
        {"type": "p", "text": "The last step shows the table being treated as a **ring**: the slot after the last one is slot 0. That's `(i + 1) % SIZE`, the same arithmetic as the circular queue in unit 19. A smaller example, with 8 slots: 15 goes in slot 7, and 23, which also hashes to 7, wraps around."},
        {"type": "diagram", "kind": "array", "state": "[23, _, _, _, _, _, _, 15]", "files": {**PROBE_FILES, "Ring.java": RING}, "run": "Ring", "line": 0,
         "caption": "23 % 8 is 7, which is taken, so 23 goes in (7 + 1) % 8 = 0."},

        {"type": "h", "text": "Finding a key again"},
        {"type": "p", "text": "A search follows the same path the insertion took: start at the key's own slot and move forward one slot at a time. It stops when one of three things happens:"},
        {"type": "list", "items": [
            "it **finds the key**;",
            "it reaches an **empty slot**: the key would have been put there, so it isn't in the table;",
            "it has **circled the entire table** and is back where it started: the table is full, and the key isn't in it.",
        ]},
        {"type": "snippet", "file": "ProbeTable.java", "code": """    public boolean contains(int key) {
        int i = Math.floorMod(key, slots.length);
        for (int tries = 0; tries < slots.length; tries++) {
            if (slots[i] == null) {
                return false;
            }
            if (slots[i] == key) {
                return true;
            }
            i = (i + 1) % slots.length;
        }
        return false;
    }"""},
        {"type": "p", "text": "The third stop matters when the table is completely full. Without it, a search for a missing key would go round forever. Here a table of 4 is filled, searched for 12, and then asked to take a fifth key:"},
        {"type": "code", "files": {**PROBE_FILES, "Full.java": FULL}, "run": "Full", "hide": ["ProbeTable.java"], "expect": "runtime",
         "after": "The search looked at all four slots and gave up with `false`. The insert found no free slot anywhere, so `add` threw an exception. That exception isn't handled, so the program ended there."},

        {"type": "h", "text": "Clustering"},
        {"type": "p", "text": "Linear probing has a weakness. Keys that collide pile up next to each other in a run, a **cluster**, and every key that hashes anywhere into the cluster has to walk to its end, which makes the cluster one longer. The fuller the table, the longer the clusters, and the closer each search gets to O(n). (Removing keys is awkward too: emptying a slot would cut a run short and hide the keys after it, which is why this simple table doesn't support removal.)"},

        {"type": "h", "text": "Chaining"},
        {"type": "p", "text": "The other plan is **chaining**: the table is an array of **linked lists**. A key always goes in its own slot's list, so colliding keys simply share a list. To look a key up, compute its slot and walk that one list."},
        {"type": "code", "files": doc(CHAIN_FILES), "hide": ["Node.java"], "show": False},
        {"type": "code", "files": {**CHAIN_FILES, "Chains.java": CH}, "run": "Chains", "hide": ["Node.java", "ChainTable.java"],
         "after": "12, 7, 22 and 17 all have remainder 2 when divided by 5, so they share slot 2's chain, newest first. Looking up 32 checks only slot 2's four nodes, not the whole table."},
        {"type": "p", "text": "A chained table never fills up, and there's no clustering. But walking a chain is a sequential traversal, so chaining also costs the table its O(1) access when chains get long."},

        {"type": "h", "text": "What the running time depends on"},
        {"type": "p", "text": "Your slides name three factors:"},
        {"type": "list", "items": [
            "**The quality of the hash function.** Real data isn't random, and a function that sends patterned keys to the same few slots (last lesson's first three digits) makes collisions the normal case.",
            "**The collision resolution technique.** Probing suffers from clustering; chaining from long chains.",
            "**The capacity of the table.** The fewer the slots, the more keys have to share them.",
        ]},
        {"type": "p", "text": "To see why capacity matters, consider a hash table of size 1. Every key hashes to slot 0:"},
        {"type": "code", "files": {**CHAIN_FILES, "SizeOne.java": ONE}, "run": "SizeOne", "hide": ["Node.java", "ChainTable.java"],
         "after": "The whole table is one linked list, and every lookup is a linear search: O(n). A hash table is only as fast as its chains (or its runs of probes) are short."},
        {"type": "h", "text": "Load factor and resizing"},
        {"type": "p", "text": "A little past the slides: how crowded a table is gets measured by its **load factor**, the number of keys divided by the number of slots. With chaining, that's the average chain length. To keep it low, real hash tables **resize**: when the load factor passes a limit, they make a bigger array and re-insert every key, because each key's slot depends on the table's size. That one step is O(n), but like a growable array it happens rarely, so the average stays O(1). Probing tables must resize well before they're full; Princeton's *Algorithms* keeps its linear-probing table at most half full."},

        {"type": "h", "text": "Big O"},
        {"type": "match", "id": "coll-bigo", "prompt": "Match each operation with its big O.",
         "options": ["O(1)", "O(n)"],
         "items": [{"text": t, "answer": a, "why": w} for t, a, w in ITEMS],
         "explain": "Hash tables are O(1) on average when keys are spread out and the load factor is kept low, and O(n) in the worst case. They give up any ordering of the keys."},

        {"type": "h", "text": "Practice"},
        {"type": "trace", "id": "coll-probe-trace", "kind": "array",
         "prompt": "A `ProbeTable` with 8 slots, using `key % 8` and linear probing. Add 9, 17, 4, 25 and 12.",
         "files": {**PROBE_FILES, "ProbeTrace.java": T1}, "run": "ProbeTrace", "hide": ["ProbeTable.java"],
         "question": "Which drawing shows the table's array at the end?",
         "choices": ["[_, 9, 17, 25, 4, 12, _, _]", "[_, 9, 17, 4, 25, 12, _, _]", "[_, 9, _, _, 4, 12, _, 17]", "[25, 9, 17, _, 4, 12, _, _]"],
         "answer": 0,
         "explain": "9, 17 and 25 all hash to 1. 9 takes slot 1 and 17 slot 2. 4 takes its own slot 4. 25 tries 1, 2, then 3. 12 hashes to 4, which is taken, so it goes to 5."},
        {"type": "quiz", "id": "coll-stop",
         "question": "A linear-probing search for a key starts at the key's own slot and moves forward. Which of these does **not** end the search?",
         "choices": ["Finding the key", "Reaching an empty slot", "Reaching a slot that holds a different key", "Arriving back at the slot where it started"],
         "answer": 2,
         "explain": "A different key just means keep going: the key being searched for may have been pushed further along by a collision. The search ends at the target, at an empty slot, or after circling the whole table."},
        {"type": "quiz", "id": "coll-size1",
         "question": "From your slides: consider a hash table of size 1 that uses chaining and holds n keys. What is the big O of looking up a key?",
         "choices": ["O(1), because it's a hash table", "O(log n)", "O(n): every key is in the same chain, so a lookup is a linear search of a linked list", "O(n²)"],
         "answer": 2,
         "explain": "With one slot, every key collides. Capacity is one of the three factors that decide how fast a hash table is."},
        {"type": "answer", "id": "coll-chain-answer",
         "prompt": "A `ChainTable` with 4 slots gets 5, 9, 2, 13 and 6, in that order. New keys go at the **head** of their slot's chain. Write the keys in slot 1's chain, from head to tail.",
         "files": {**CHAIN_FILES, "ChainAnswer.java": A1}, "run": "ChainAnswer", "hide": ["Node.java", "ChainTable.java", "ChainAnswer.java"],
         "label": "Slot 1", "show_output": False,
         "mistakes": [{"answer": "5 9 13", "why": "That's the order they were added. Each new key goes at the head, so the newest is first."}],
         "explain": "5, 9 and 13 all have remainder 1. Each new one goes in front: after 13 the chain is 13, 9, 5."},
        {"type": "quiz", "id": "coll-next-slot",
         "question": "With linear probing, a key hashes to slot 3 and slot 3 is taken. Which slot is tried next?",
         "choices": ["Slot 0", "Slot 2", "Slot 4", "A random slot"],
         "answer": 2,
         "explain": "Linear probing moves forward one slot at a time until it finds a free one."},
        {"type": "quiz", "id": "coll-wrap",
         "question": "The table has 8 slots (indexes 0 to 7). A key hashes to slot 7, which is taken. Where does linear probing look next?",
         "choices": ["Slot 8", "Slot 0: the table is treated as a ring", "Slot 6", "Nowhere: the key can't be stored"],
         "answer": 1,
         "explain": "(7 + 1) % 8 = 0. The slot after the last one is the first."},
        {"type": "quiz", "id": "coll-cluster",
         "question": "What is clustering?",
         "choices": ["Sorting the table", "Storing several keys in one slot", "Resizing the table", "Colliding keys piling up in a run of neighbouring slots, so later searches and inserts have to walk past more and more of them"],
         "answer": 3,
         "explain": "Every key that hashes anywhere into the run lengthens it, which pushes the table from O(1) towards O(n)."},
        {"type": "quiz", "id": "coll-chain-def",
         "question": "How does chaining handle two keys that hash to the same slot?",
         "choices": ["Both go into that slot's linked list", "The second key moves to the next slot", "The second key replaces the first", "The table is resized at once"],
         "answer": 0,
         "explain": "The table is an array of linked lists. A lookup hashes the key, then walks that one list."},
        {"type": "quiz", "id": "coll-three",
         "question": "According to your slides, which three things decide how fast a hash table is?",
         "choices": ["The key type, the value type and the language", "The quality of the hash function, the collision resolution technique, and the capacity of the table", "The number of loops, the recursion depth and the stack size", "Whether it's sorted, complete and balanced"],
         "answer": 1,
         "explain": "A poor hash function, a crowded table, or a technique that copes badly with collisions each drag lookups towards O(n)."},
        {"type": "quiz", "id": "coll-miss",
         "question": "A chained table is searched for a key that isn't there. How much of the table is examined?",
         "choices": ["Every slot", "Half the slots", "Only the chain in the slot the key hashes to", "Nothing"],
         "answer": 2,
         "explain": "If the key were in the table, it would be in that chain and no other, so the rest never needs looking at."},
    ],
    "sources": [ALGS4_34, ALGS4_13],
}
