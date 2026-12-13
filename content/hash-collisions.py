from sources import ALGS4_34, ALGS4_13
from ds_code import CHAIN_FILES, PROBE_FILES, NODE, CHAIN_TABLE, PROBE_TABLE, main_class, lines

CH = main_class("Chains", lines(
    'ChainTable t = new ChainTable(5);',
    'for (int key : new int[] {12, 7, 22, 3, 17, 40}) {',
    '    t.add(key);',
    '}',
    'System.out.println(t);',
    'System.out.println(t.contains(22) + " " + t.contains(32) + " " + t.size());'))
PR = main_class("Probing", lines(
    'ProbeTable t = new ProbeTable(7);',
    'for (int key : new int[] {10, 3, 17, 24, 6}) {',
    '    t.add(key);',
    '    System.out.println(t.arrayString());',
    '}',
    'System.out.println(t.contains(24) + " " + t.contains(31));'))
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
    "summary": "When two keys hash to the same slot, the table needs a plan. Separate chaining keeps a linked list in each slot; linear probing moves on to the next free slot. Either way, the table stays fast only while it isn't too full.",
    "goals": [
        "Store colliding keys with separate chaining, using linked nodes",
        "Store colliding keys with linear probing, and trace the table's array",
        "Explain the load factor and why tables are resized",
        "Give the average and worst-case big O of hash table operations",
    ],
    "cos225": "Chaining is linked lists again: unit 16's nodes, with add-at-head and traversal with `getNext()`. Probing is circular-array arithmetic like unit 19's queues. Expect diagram questions on both.",
    "blocks": [
        {"type": "h", "text": "Separate chaining"},
        {"type": "p", "text": "Make every slot the head of a **linked list**. A new key is added at the head of its slot's list (O(1), after checking the key isn't already there). To look a key up, compute its slot and walk that one list."},
        {"type": "code", "files": CHAIN_FILES, "hide": ["Node.java"], "show": False},
        {"type": "code", "files": {**CHAIN_FILES, "Chains.java": CH}, "run": "Chains", "hide": ["Node.java", "ChainTable.java"],
         "after": "12, 7, 22 and 17 all have remainder 2 when divided by 5, so they share slot 2's chain, newest first. Looking up 32 checks only slot 2's four nodes, not the whole table."},

        {"type": "h", "text": "Linear probing"},
        {"type": "p", "text": "Or keep one key per slot, and on a collision try the **next** slot, then the next, wrapping around the end with `%`, until a free one turns up. A lookup follows the same path, and stops at an empty slot: the key would have been put there if it existed."},
        {"type": "code", "files": PROBE_FILES, "show": False},
        {"type": "code", "files": {**PROBE_FILES, "Probing.java": PR}, "run": "Probing", "hide": ["ProbeTable.java"]},
        {"type": "diagram", "kind": "array", "state": "[6, _, _, 10, 3, 17, 24]", "files": {**PROBE_FILES, "Probing.java": PR}, "run": "Probing", "line": -2,
         "caption": "10, 3, 17 and 24 all belong in slot 3, so each takes the next free slot after it, ending with 24 in slot 6. Then 6 finds its own slot, 6, taken, and wraps around to slot 0."},
        {"type": "p", "text": "Probing causes **clustering**: keys pile up in runs, and every key that hashes into a run has to walk to its end. Removing keys is also awkward (an empty slot would cut a run short), which is why this simple table doesn't support it."},

        {"type": "h", "text": "Load factor and resizing"},
        {"type": "p", "text": "The **load factor** is the number of keys divided by the number of slots. With chaining, it's the average chain length. A fixed table gets slower as it fills: 10 slots holding a million keys means chains about 100,000 long, and lookups are O(n) again. So hash tables **resize**: when the load factor passes a limit, they make a bigger array and re-insert every key, because each key's slot depends on the capacity. That one step is O(n), but like a growable array it happens rarely, so the average stays O(1). Probing tables must resize well before they're full; Princeton's *Algorithms* keeps them between 1/8 and 1/2 full."},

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
        {"type": "answer", "id": "coll-chain-answer",
         "prompt": "A `ChainTable` with 4 slots gets 5, 9, 2, 13 and 6, in that order. New keys go at the **head** of their slot's chain. Write the keys in slot 1's chain, from head to tail.",
         "files": {**CHAIN_FILES, "ChainAnswer.java": A1}, "run": "ChainAnswer", "hide": ["Node.java", "ChainTable.java", "ChainAnswer.java"],
         "label": "Slot 1", "show_output": False,
         "mistakes": [{"answer": "5 9 13", "why": "That's the order they were added. Each new key goes at the head, so the newest is first."}],
         "explain": "5, 9 and 13 all have remainder 1. Each new one goes in front: after 13 the chain is 13, 9, 5."},
    ],
    "sources": [ALGS4_34, ALGS4_13],
}
