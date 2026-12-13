from sources import ALGS4_32, ALGS4_33, OPENDSA_TRAV, QUEUE_TUT
from ds_code import TREE_FILES, TREE_HIDE, TREE_NODE_LECTURE, main_class, lines

CAPACITY = """public class Capacity {
    public static void main(String[] args) {
        for (int h = 0; h <= 20; h += 4) {
            long fullTree = 1;
            // A full binary tree doubles at every level: 1 + 2 + 4 + ... nodes, which
            // comes to
            // 2^(h+1) - 1.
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
    // Simple insert: doesn't look at the tree's shape. Always goes left until there's a
    // free
    // spot.
    public static TreeNode<Integer> insertSimple(TreeNode<Integer> root, int value) {
        TreeNode<Integer> node = new TreeNode<>(value);
        if (root == null) {
            return node;
        }
        TreeNode<Integer> current = root;
        while (current.getLeft() != null) {
            current = current.getLeft();
        }
        current.setLeft(node);
        return root;
    }

    public static int height(TreeNode<Integer> node) {
        if (node == null) {
            return -1;
        }
        return 1 + Math.max(height(node.getLeft()), height(node.getRight()));
    }

    // Balanced insert: returns the root of the tree after inserting.
    public static TreeNode<Integer> insertBalanced(TreeNode<Integer> node, int value) {
        if (node == null) {
            return new TreeNode<>(value);                       // 1. empty tree: the new node is the root
        }
        if (node.getLeft() == null) {
            node.setLeft(new TreeNode<>(value));                // 2. no left child: insert on the left
        } else if (node.getRight() == null) {
            node.setRight(new TreeNode<>(value));               // 3. a left child only: insert on the right
        } else if (height(node.getLeft()) <= height(node.getRight())) {
            insertBalanced(node.getLeft(), value);              // 4. two children: go down the lower side,
        } else {                                                //    choosing left on a tie
            insertBalanced(node.getRight(), value);
        }
        return node;
    }

    // Complete insert: fill the tree level by level, left to right. A queue visits
    // the nodes in that order; the first one with a free child slot gets the new node.
    public static TreeNode<Integer> insertLevelOrder(TreeNode<Integer> root, int value) {
        TreeNode<Integer> node = new TreeNode<>(value);
        if (root == null) {
            return node;
        }
        Queue<TreeNode<Integer>> toVisit = new ArrayDeque<>();
        toVisit.add(root);
        while (true) {
            TreeNode<Integer> current = toVisit.remove();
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
}
"""
FILES = {**TREE_FILES, "Inserts.java": INSERTS}
HIDE = TREE_HIDE + ["Inserts.java"]

SIMPLE = main_class("SimpleDemo", lines(
    'TreeNode<Integer> root = null;',
    'for (int v = 1; v <= 6; v++) {',
    '    // Every value goes down the left side, so the tree turns into a chain.',
    '    root = Inserts.insertSimple(root, v);',
    '}',
    'System.out.println(TreeShow.shape(root) + " height " + Inserts.height(root));',
))
BAL = main_class("BalancedDemo", lines(
    'TreeNode<Integer> root = null;',
    'for (int v = 1; v <= 7; v++) {',
    '    // The tree is printed after each insert, to show where the rule sends each',
    '    // new',
    '    // value.',
    '    root = Inserts.insertBalanced(root, v);',
    '    System.out.println(TreeShow.shape(root));',
    '}',
))
LECTURE = main_class("LectureStyle", lines(
    'TreeNode<Integer> root = new TreeNode<>(1);',
    'for (int v = 2; v <= 7; v++) {',
    '    // The same rule as an instance method: the root node does the inserting',
    '    // itself.',
    '    root.insert(v);',
    '}',
    'System.out.println(TreeShow.shape(root));',
    'System.out.println("height " + root.height() + ", balanced " + root.isBalanced());',
))
LEVEL = main_class("LevelDemo", lines(
    'TreeNode<Integer> root = null;',
    'for (int v = 1; v <= 7; v++) {',
    '    root = Inserts.insertLevelOrder(root, v);',
    '}',
    'System.out.println(TreeShow.shape(root));',
))
T1 = main_class("BalancedTrace", lines(
    'TreeNode<Integer> root = null;',
    'for (int v : new int[] {9, 4, 7, 2, 8}) {',
    '    root = Inserts.insertBalanced(root, v);',
    '}',
    'System.out.println(TreeShow.shape(root));',
))
T2 = main_class("NextSpot", lines(
    'TreeNode<Integer> root = new TreeNode<>(1);',
    'root.setLeft(new TreeNode<>(2));',
    'root.setRight(new TreeNode<>(3));',
    'root.getLeft().setLeft(new TreeNode<>(4));',
    'root.getLeft().setRight(new TreeNode<>(5));',
    'root = Inserts.insertBalanced(root, 6);',
    'System.out.println(TreeShow.shape(root));',
))
T3 = main_class("TieTrace", lines(
    'TreeNode<Integer> root = null;',
    'for (int v : new int[] {50, 20, 80, 10, 60, 30, 5}) {',
    '    root = Inserts.insertBalanced(root, v);',
    '}',
    'System.out.println(TreeShow.shape(root));',
))
T4 = main_class("LevelTrace", lines(
    'TreeNode<Integer> root = null;',
    'for (int v : new int[] {9, 4, 7, 2, 8}) {',
    '    root = Inserts.insertLevelOrder(root, v);',
    '}',
    'System.out.println(TreeShow.shape(root));',
))

LESSON = {
    "id": "tvl-compare",
    "title": "Nodes with one link versus two",
    "summary": "A second link lets a tree hold many more nodes within the same height, but only if it stays bushy. Where you insert new nodes decides whether it does.",
    "goals": [
        "Compare the height of a linked list and a binary tree holding the same number of nodes",
        "Insert with a simple rule that ignores the tree's shape, and see how it can turn a tree into a list",
        "Insert into a balanced binary tree the way your lecture does: by comparing heights",
        "Tell a balanced tree from a complete one",
    ],
    "cos225": "Your Trees organization slides list four possibilities for a balanced insert, ending with \"move down to the descendant with the lowest height; if equal, we'll still just pick left\". This lesson uses exactly that rule. The final exam guide asks how to insert into an unbalanced binary tree and into a balanced one, and wants you to interpret the big O of all things trees.",
    "blocks": [
        {"type": "h", "text": "Why height matters"},
        {"type": "p", "text": "To reach a node, you start at the head or root and follow links down. The longest trip is the height, so the height sets the worst-case cost of reaching a node. A list of n nodes has height n − 1. A binary tree can be much shorter, because each level can hold twice as many nodes as the one above it:"},
        {"type": "code", "files": {"Capacity.java": CAPACITY}, "run": "Capacity",
         "after": "A full binary tree of height h has 2<sup>h+1</sup> − 1 nodes. Turned around: n nodes fit in a tree of height about log₂ n. A million nodes need a list of height 999,999, but a well-shaped tree of height only 19."},
        {"type": "p", "text": "That's only true for well-shaped trees. A tree whose nodes each have one child is a list in disguise, with all of a list's height. So the real question is where new nodes go."},

        {"type": "h", "text": "Simple insertion"},
        {"type": "p", "text": "In a plain binary tree with no rule about order, a new node can go in any free child slot. A **simple insert** picks a spot without considering the structure of the tree, for example by always going left until there's room. It's quick to write and doesn't care how tall the tree gets:"},
        {"type": "code", "files": {**FILES, "SimpleDemo.java": SIMPLE}, "run": "SimpleDemo", "hide": TREE_HIDE},
        {"type": "diagram", "kind": "tree", "state": "1(2(3(4(5(6,),),),),)",
         "files": {**FILES, "ShowSimple.java": main_class("ShowSimple", lines('TreeNode<Integer> root = null;', 'for (int v = 1; v <= 6; v++) {', '    root = Inserts.insertSimple(root, v);', '}', 'System.out.println(TreeShow.shape(root));'))},
         "run": "ShowSimple", "caption": "Always going left: six nodes, height 5. It's a linked list using `left` as `next`. This is an **unbalanced** tree."},

        {"type": "h", "text": "Balanced insertion"},
        {"type": "p", "text": "A tree is **balanced** when, at every node, the heights of the left and right subtrees are within one of each other. To keep a tree balanced while inserting, look at the heights before choosing a side. There are four possibilities, and `insertBalanced` above handles them in order:"},
        {"type": "list", "items": [
            "**The tree is empty.** The new node is the root.",
            "**The node has no children.** Insert as its left child. (Right would work too; what matters is staying consistent.)",
            "**The node has only a left child.** Insert as its right child. Without this step you'd have the simple insert again.",
            "**The node has two children.** Move down to the child whose subtree has the **lower height**, and repeat from there. If the heights are equal, pick **left**.",
        ]},
        {"type": "p", "text": "Inserting 1 to 7 this way, printing the tree after each insert:"},
        {"type": "code", "files": {**FILES, "BalancedDemo.java": BAL}, "run": "BalancedDemo", "hide": HIDE},
        {"type": "diagram", "kind": "tree", "state": "1(2(4(7,),6),3(5,))",
         "files": {**FILES, "BalancedDemo.java": BAL}, "run": "BalancedDemo", "line": -1,
         "caption": "After inserting 1 to 7. Every node's two sides differ in height by at most 1, so the tree is balanced."},
        {"type": "list", "items": [
            "4 arrives when both sides have height 0: a tie, so it goes left, under 2.",
            "5 finds the left side taller (1 against 0), so it goes right, under 3.",
            "6 and 7 both find a tie at the root (1 against 1) and go left. 7 meets another tie at 2 and goes left again, under 4.",
        ]},
        {"type": "p", "text": "Notice where 7 ended up: one level deeper than it needed to be, since 3 still had a free slot. The tree is still balanced, because the rule only promises that heights stay within one of each other, not that every level fills up first."},
        {"type": "p", "text": "In lecture this method lives inside `TreeNode` as `insert(element)`, calling `height()` on its own children. Here's that version, with `isLeaf`, `height` and `isBalanced` beside it. It builds the same tree:"},
        {"type": "code", "files": {"TreeNode.java": TREE_NODE_LECTURE, "TreeShow.java": TREE_FILES["TreeShow.java"], "LectureStyle.java": LECTURE},
         "run": "LectureStyle", "hide": ["TreeShow.java"]},
        {"type": "note", "label": "Pay attention to big O", "text": "Each insert follows one short path down, but at every step it calls `height` on both children, and `height` visits every node below it. So this insert costs O(n), not O(log n). The balance it buys is what makes later searches fast."},

        {"type": "h", "text": "Complete trees: a stricter shape"},
        {"type": "p", "text": "A **complete** tree fills every level before starting the next, and fills the last level from the left. Every complete tree is balanced, but not every balanced tree is complete: the 7-node tree above is balanced and not complete. Inserting to keep a tree complete means always using the shallowest, leftmost free spot. `insertLevelOrder` finds that spot with a queue, visiting nodes level by level as the breadth-first search in unit 20 visited rooms:"},
        {"type": "diagram", "kind": "tree", "state": "1(2(4,5),3(6,7))",
         "files": {**FILES, "LevelDemo.java": LEVEL}, "run": "LevelDemo",
         "caption": "1 to 7 inserted level by level: height 2, the smallest possible for seven nodes."},
        {"type": "p", "text": "Completeness is what heaps require (unit 25): similar to balancing, but insertions must happen left to right. Heaps keep their complete tree in an array, where the next free spot is simply the next index, so they don't need the queue."},

        {"type": "h", "text": "Practice"},
        {"type": "trace", "id": "tvl-balanced-trace", "kind": "tree",
         "prompt": "Insert 9, 4, 7, 2 and 8, in that order, with the balanced rule: a free slot first (left before right), otherwise the side with the lower height, left on a tie.",
         "files": {**FILES, "BalancedTrace.java": T1}, "run": "BalancedTrace", "hide": HIDE,
         "question": "Which drawing shows the tree?",
         "choices": ["9(4(2,8),7)", "9(4(2,),7(8,))", "9(4(2,),7(,8))", "9(4,7(2,8))"],
         "answer": 1,
         "explain": "9 is the root; 4 goes left and 7 right. For 2, both sides have height 0, so it goes left, under 4. For 8, the left side now has height 1 and the right 0, so it goes right and becomes 7's left child. (Filling level by level would have put 8 under 4 instead.)"},
        {"type": "trace", "id": "tvl-next-spot", "kind": "tree",
         "prompt": "The tree `1(2(4,5),3)` gets one more node, 6, with the balanced rule.",
         "files": {**FILES, "NextSpot.java": T2}, "run": "NextSpot", "hide": HIDE,
         "question": "Where does 6 go?",
         "choices": ["1(2(4(6,),5),3)", "1(2(4,5),3(6,))", "1(2(4,5),3(,6))", "1(2(4,5(6,)),3)"],
         "answer": 1,
         "explain": "At the root, the left side has height 1 and the right side height 0, so go right. 3 has no children, so 6 becomes its left child."},
        {"type": "trace", "id": "tvl-tie-trace", "kind": "tree",
         "prompt": "Insert 50, 20, 80, 10, 60, 30 and 5 with the balanced rule. Watch the ties.",
         "files": {**FILES, "TieTrace.java": T3}, "run": "TieTrace", "hide": HIDE,
         "question": "Which drawing shows the tree?",
         "choices": ["50(20(10(5,),30),80(60,))", "50(20(10,30),80(60,5))", "50(20(10,30),80(60,))", "50(20(10,30(5,)),80(60,))"],
         "answer": 0,
         "explain": "10 goes under 20 (tie, left). 60 goes right (left is taller) and becomes 80's left child. 30: tie at the root, so left; 20 has only a left child, so 30 is its right child. 5: tie again, left; 20 has two children with equal heights, so left again; 10 has no children, so 5 is its left child."},
        {"type": "trace", "id": "tvl-level-trace", "kind": "tree",
         "prompt": "Now the complete rule: `insertLevelOrder` puts each value in the shallowest, leftmost free spot. Insert 9, 4, 7, 2 and 8.",
         "files": {**FILES, "LevelTrace.java": T4}, "run": "LevelTrace", "hide": HIDE,
         "question": "Which drawing shows the tree?",
         "choices": ["9(4(2,8),7)", "9(4(2,),7(8,))", "2(4(8,9),7)", "9(4,7(2,8))"],
         "answer": 0,
         "explain": "9 is the root; 4 and 7 fill the next level; 2 and 8 go into the first free slots of the level below, which are both under 4."},
        {"type": "quiz", "id": "tvl-height",
         "question": "About how tall must a binary tree with 1,000 nodes be, at the least?",
         "choices": ["About 10", "About 500", "About 999", "About 100"],
         "answer": 0,
         "explain": "Each level doubles the room, so 1,000 nodes fit in about log₂ 1000 ≈ 10 levels (height 9). A list of 1,000 has height 999."},
        {"type": "quiz", "id": "tvl-list-height",
         "question": "A linked list and a balanced binary tree each hold 1,000 nodes. Roughly how many links lie between the first node and the farthest one?",
         "choices": ["About 10 in both", "999 in the list; about 10 in the tree", "999 in both", "About 10 in the list; 999 in the tree"],
         "answer": 1,
         "explain": "A list is a tree where every node has one child, so its height is n − 1. A balanced tree's height is about log₂ n."},
        {"type": "quiz", "id": "tvl-simple-shape",
         "question": "What shape does the simple insert (always go left) give after many inserts?",
         "choices": ["A chain: every node has only a left child, so the tree is really a linked list", "A complete tree", "A balanced tree", "A tree with only right children"],
         "answer": 0,
         "explain": "It never looks at the tree's shape, so nothing stops one side from growing forever."},
        {"type": "quiz", "id": "tvl-rule-two",
         "question": "In your class's balanced insert, the current node already has two children. Where does the new value go?",
         "choices": ["It becomes the new root", "Always down the left side", "Always down the right side", "Down into the child whose subtree has the lower height, choosing the left one on a tie"],
         "answer": 3,
         "explain": "A free child slot is used first. Only when both are taken does the insert move down, and it moves towards the shorter side."},
        {"type": "quiz", "id": "tvl-rule-left-only",
         "question": "And if the current node has a left child but no right child?",
         "choices": ["The new value goes under the left child", "The left child is replaced", "The new value becomes the right child", "The insert fails"],
         "answer": 2,
         "explain": "The four cases, in order: empty tree, no left child, no right child, two children."},
        {"type": "quiz", "id": "tvl-complete-vs",
         "question": "How are balanced and complete trees related?",
         "choices": ["Every balanced tree is complete", "Every complete tree is balanced, but a balanced tree needn't be complete", "They're the same thing", "A complete tree is never balanced"],
         "answer": 1,
         "explain": "Complete is stricter: every level full except the last, which fills from the left. Balanced only asks for heights within one of each other at every node."},
    ],
    "sources": [ALGS4_32, ALGS4_33, OPENDSA_TRAV, QUEUE_TUT],
}
