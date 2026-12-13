from sources import ALGS4_32, ALGS4_33, OPENDSA_TRAV, QUEUE_TUT
from ds_code import TREE_FILES, TREE_HIDE, NODE, main_class, lines

CAPACITY = """public class Capacity {
    public static void main(String[] args) {
        for (int h = 0; h <= 20; h += 4) {
            long fullTree = 1;
            for (int level = 0; level <= h; level++) {
                fullTree *= 2;
            }
            fullTree = fullTree - 1;
            System.out.println("height " + h + ": a list holds " + (h + 1) + " nodes, a full binary tree holds " + fullTree);
        }
    }
}
"""
INSERTS = """import java.util.ArrayDeque;
import java.util.Queue;

public class Inserts {
    // Unbalanced: always go left until there's a free spot.
    public static TreeNode insertLeft(TreeNode root, int value) {
        TreeNode node = new TreeNode(value);
        if (root == null) {
            return node;
        }
        TreeNode current = root;
        while (current.getLeft() != null) {
            current = current.getLeft();
        }
        current.setLeft(node);
        return root;
    }

    // Balanced: fill the tree level by level, left to right. A queue visits
    // the nodes in that order; the first one with a free child slot gets the new node.
    public static TreeNode insertLevelOrder(TreeNode root, int value) {
        TreeNode node = new TreeNode(value);
        if (root == null) {
            return node;
        }
        Queue<TreeNode> toVisit = new ArrayDeque<>();
        toVisit.add(root);
        while (true) {
            TreeNode current = toVisit.remove();
            if (current.getLeft() == null) {
                current.setLeft(node);
                return root;
            }
            if (current.getRight() == null) {
                current.setRight(node);
                return root;
            }
            toVisit.add(current.getLeft());
            toVisit.add(current.getRight());
        }
    }

    public static void main(String[] args) {
        TreeNode chain = null;
        TreeNode filled = null;
        for (int v = 1; v <= 6; v++) {
            chain = insertLeft(chain, v);
            filled = insertLevelOrder(filled, v);
        }
        System.out.println(TreeShow.shape(chain));
        System.out.println(TreeShow.shape(filled));
    }
}
"""
T1 = main_class("LevelTrace", lines(
    'TreeNode root = null;',
    'for (int v : new int[] {9, 4, 7, 2, 8}) {',
    '    root = Inserts.insertLevelOrder(root, v);',
    '}',
    'System.out.println(TreeShow.shape(root));',
))
T2 = main_class("NextSpot", lines(
    'TreeNode root = new TreeNode(1);',
    'root.setLeft(new TreeNode(2));',
    'root.setRight(new TreeNode(3));',
    'root.getLeft().setLeft(new TreeNode(4));',
    'root.getLeft().setRight(new TreeNode(5));',
    'root = Inserts.insertLevelOrder(root, 6);',
    'System.out.println(TreeShow.shape(root));',
))
FILES = {**TREE_FILES, "Inserts.java": INSERTS}
HIDE = TREE_HIDE + ["Inserts.java"]

LESSON = {
    "id": "tvl-compare",
    "title": "Nodes with one link versus two",
    "summary": "A second link lets a tree hold many more nodes within the same height, but only if it stays bushy. Where you insert new nodes decides whether it does.",
    "goals": [
        "Compare the height of a linked list and a binary tree holding the same number of nodes",
        "Insert into an unbalanced binary tree, and see how it can turn into a list",
        "Insert into a balanced binary tree by filling it level by level",
        "Explain why height matters for big O",
    ],
    "cos225": "The final exam guide asks how to insert into an unbalanced binary tree and into a balanced one, and wants you to interpret the big O of all things trees. Both depend on height, which is this lesson's theme.",
    "blocks": [
        {"type": "h", "text": "Why height matters"},
        {"type": "p", "text": "To reach a node, you start at the head or root and follow links down. The longest trip is the height, so the height sets the worst-case cost of reaching a node. A list of n nodes has height n − 1. A binary tree can be much shorter, because each level can hold twice as many nodes as the one above it:"},
        {"type": "code", "files": {"Capacity.java": CAPACITY}, "run": "Capacity",
         "after": "A full binary tree of height h has 2<sup>h+1</sup> − 1 nodes. Turned around: n nodes fit in a tree of height about log₂ n. A million nodes need a list of height 999,999, but a well-shaped tree of height only 19."},
        {"type": "p", "text": "That's only true for well-shaped trees. A tree whose nodes each have one child is a list in disguise, with all of a list's height. So the real question is where new nodes go."},

        {"type": "h", "text": "Inserting into an unbalanced tree"},
        {"type": "p", "text": "In a plain binary tree with no rule about order, a new node can go in any free child slot. The simplest method picks a spot without looking at the tree's shape, for example by always going left until there's room. It's quick to write and doesn't care how tall the tree gets. Here it is next to a balanced version, each inserting 1 to 6:"},
        {"type": "code", "files": FILES, "run": "Inserts", "hide": TREE_HIDE},
        {"type": "diagram", "kind": "tree", "state": "1(2(3(4(5(6,),),),),)",
         "files": FILES, "run": "Inserts", "line": 0,
         "caption": "Always going left: six nodes, height 5. It's a linked list using `left` as `next`."},

        {"type": "h", "text": "Inserting into a balanced tree"},
        {"type": "p", "text": "A tree is **balanced** when, at every node, the left and right subtrees have about the same height (the usual rule is: differing by at most 1). One way to keep it that way while inserting is to fill the tree **level by level, left to right**: the new node goes in the shallowest free spot, as far left as possible. `insertLevelOrder` finds that spot with a queue, visiting nodes level by level exactly as the breadth-first search in unit 20 visited rooms."},
        {"type": "diagram", "kind": "tree", "state": "1(2(4,5),3(6,))",
         "files": FILES, "run": "Inserts", "line": 1,
         "caption": "Filling level by level: the same six values, height 2."},
        {"type": "p", "text": "A tree filled this way is called **complete**: every level is full except perhaps the last, which is filled from the left. Complete trees have the smallest possible height, about log₂ n. You'll meet them again as heaps, which must be complete."},
        {"type": "note", "label": "The cost of finding the spot", "text": "With linked nodes, the queue may visit every node before it finds the free spot, so this insert is O(n), even though it keeps the height at O(log n). Heaps (unit 25) store a complete tree in an array, where the next free spot is simply the next index: O(1) to find."},

        {"type": "h", "text": "Practice"},
        {"type": "trace", "id": "tvl-level-trace", "kind": "tree",
         "prompt": "`insertLevelOrder` is the method above. Insert 9, 4, 7, 2 and 8 in that order.",
         "files": {**FILES, "LevelTrace.java": T1}, "run": "LevelTrace", "hide": HIDE,
         "question": "Which drawing shows the tree?",
         "choices": ["9(4(2,8),7)", "9(4(2,),7(8,))", "2(4(8,9),7)", "9(4,7(2,8))"],
         "answer": 0,
         "explain": "9 is the root; 4 and 7 fill the next level; 2 and 8 go into the first free slots of the level below, which are both under 4."},
        {"type": "trace", "id": "tvl-next-spot", "kind": "tree",
         "prompt": "The tree `1(2(4,5),3)` gets one more node, 6, with `insertLevelOrder`.",
         "files": {**FILES, "NextSpot.java": T2}, "run": "NextSpot", "hide": HIDE,
         "question": "Where does 6 go?",
         "choices": ["1(2(4(6,),5),3)", "1(2(4,5),3(6,))", "1(2(4,5),3(,6))", "1(2(4,5(6,)),3)"],
         "answer": 1,
         "explain": "Level by level: 1, then 2 and 3, then 4, 5. 2's slots are full, 3's left slot is the first free one."},
        {"type": "quiz", "id": "tvl-height",
         "question": "About how tall must a binary tree with 1,000 nodes be, at the least?",
         "choices": ["About 10", "About 500", "About 999", "About 100"],
         "answer": 0,
         "explain": "Each level doubles the room, so 1,000 nodes fit in about log₂ 1000 ≈ 10 levels (height 9). A list of 1,000 has height 999."},
    ],
    "sources": [ALGS4_32, ALGS4_33, OPENDSA_TRAV, QUEUE_TUT],
}
