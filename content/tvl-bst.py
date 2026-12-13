from sources import ALGS4_32, ALGS4_33, OPENDSA_TRAV, ALGS4_14
from ds_code import TREE_FILES, TREE_HIDE, main_class, lines

BST = """public class BST {
    // Insert value into the binary search tree rooted at node; returns the root.
    public static TreeNode<Integer> insert(TreeNode<Integer> node, int value) {
        if (node == null) {
            return new TreeNode<>(value);
        }
        if (value < node.getElement()) {
            node.setLeft(insert(node.getLeft(), value));
        } else if (value > node.getElement()) {
            node.setRight(insert(node.getRight(), value));
        }
        // An equal value is already in the tree: nothing to add.
        return node;
    }

    // True if the target is met on the way down; false if we run out of descendants.
    public static boolean contains(TreeNode<Integer> node, int target) {
        if (node == null) {
            return false;
        }
        if (target == node.getElement()) {
            return true;
        }
        if (target < node.getElement()) {
            return contains(node.getLeft(), target);
        }
        return contains(node.getRight(), target);
    }

    public static TreeNode<Integer> build(int... values) {
        TreeNode<Integer> root = null;
        for (int v : values) {
            root = insert(root, v);
        }
        return root;
    }
}
"""
FILES = {**TREE_FILES, "BST.java": BST}
HIDE = TREE_HIDE + ["BST.java"]
DEMO = main_class("BSTDemo", lines(
    'TreeNode<Integer> root = BST.build(8, 3, 10, 1, 6, 14, 4, 7, 13);',
    'System.out.println(TreeShow.shape(root));',
    '// 7 is found. The search for 5 runs out of tree.',
    'System.out.println(BST.contains(root, 7) + " " + BST.contains(root, 5));',
    '// 6 is already in the tree, so this insert changes nothing.',
    'root = BST.insert(root, 6);',
    'System.out.println(TreeShow.shape(root));',
))
SORTED = main_class("SortedOrder", lines(
    '// The same seven values in two different orders give two very different shapes.',
    'TreeNode<Integer> sorted = BST.build(1, 2, 3, 4, 5, 6, 7);',
    'TreeNode<Integer> mixed = BST.build(4, 2, 6, 1, 3, 5, 7);',
    'System.out.println(TreeShow.shape(sorted));',
    'System.out.println(TreeShow.shape(mixed));',
))
PATH = """public class SearchPath {
    public static void main(String[] args) {
        TreeNode<Integer> current = BST.build(8, 3, 10, 1, 6, 14, 4, 7, 13);
        int target = 7;
        String path = "";
        while (current != null) {
            path += current.getElement() + " ";
            if (target == current.getElement()) {
                break;
            }
            current = target < current.getElement() ? current.getLeft() : current.getRight();
        }
        System.out.println(path.trim());
    }
}
"""
T1 = main_class("BSTTrace", lines(
    'TreeNode<Integer> root = BST.build(50, 30, 70, 40, 20, 60, 35);',
    'System.out.println(TreeShow.shape(root));',
))
BL = BST.replace("""        if (value < node.getElement()) {
            node.setLeft(insert(node.getLeft(), value));
        } else if (value > node.getElement()) {""", """        if ([[cmp]]) {
            node.setLeft(insert([[leftchild]], value));
        } else if (value > node.getElement()) {""").replace("""        if (node == null) {
            return new TreeNode<>(value);
        }""", """        if (node == null) {
            return [[newnode]];
        }""")
BLT = main_class("BSTTester", lines(
    'System.out.println(TreeShow.shape(BST.build(5, 2, 8, 6)));',
))

LESSON = {
    "id": "tvl-bst",
    "title": "Binary search trees",
    "summary": "A binary search tree keeps every smaller value to the left and every larger one to the right, so a search goes down a single path. It's fast when the tree is balanced, and as slow as a list when it isn't.",
    "goals": [
        "State the binary search tree property",
        "Insert into a binary search tree and draw the result",
        "Search a binary search tree recursively, and trace the path a search takes",
        "Give the big O of search and insert for balanced and unbalanced trees",
    ],
    "cos225": "This follows the second half of the Trees organization slides: the binary search tree as the first real organization rule, insert by comparing with each node, and a recursive true-or-false search. The final exam guide asks how to insert into a binary search tree, and to interpret the big O of trees.",
    "blocks": [
        {"type": "h", "text": "The ordering rule"},
        {"type": "p", "text": "So far a new node could go anywhere there was room. A **binary search tree** (BST) adds organization: each left child is less than its parent, and each right child is greater than its parent. Applied all the way down, that means everything in a node's left subtree is smaller than the node, and everything in its right subtree is larger."},
        {"type": "p", "text": "The point is searching. Binary search on a sorted array is O(log n) because each comparison throws away half of what's left. A binary search tree builds that halving into its shape: compare with a node, and you know which whole subtree to ignore."},

        {"type": "h", "text": "Inserting"},
        {"type": "p", "text": "The value has to end up in the right place, which makes the job easier than a balanced insert: the comparisons tell you where to go. The possibilities:"},
        {"type": "list", "items": [
            "**The tree is empty.** The new node is the root.",
            "**The value is less than this node.** Insert into the left subtree: if there's no left child, the new node becomes it; otherwise repeat from the left child.",
            "**The value is greater than this node.** The same on the right.",
        ]},
        {"type": "p", "text": "New nodes are always added as leaves. Your slides set duplicates aside at first; in this course's code, a value that's already in the tree is simply not added again."},
        {"type": "code", "files": {**TREE_FILES, "BST.java": BST}, "hide": TREE_HIDE, "show": False},
        {"type": "code", "files": {**FILES, "BSTDemo.java": DEMO}, "run": "BSTDemo", "hide": HIDE,
         "after": "Inserting 6 a second time changes nothing: the last line is the same tree."},
        {"type": "diagram", "kind": "tree", "state": "8(3(1,6(4,7)),10(,14(13,)))",
         "files": {**FILES, "BSTDemo.java": DEMO}, "run": "BSTDemo", "line": 0,
         "caption": "The example tree from the Trees intro is a binary search tree: it's what you get inserting 8, 3, 10, 1, 6, 14, 4, 7, 13 in that order."},
        {"type": "p", "text": "`insert` returns the root of the subtree after inserting, so `node.setLeft(insert(node.getLeft(), value))` both finds the spot and links in the new leaf."},

        {"type": "h", "text": "Searching"},
        {"type": "p", "text": "A tree has no indexes, so a search just answers `true` or `false`: `true` if the target is met on the way down, `false` if there are no more descendants to look at. It's recursive, like everything else on trees, but it only ever goes down **one** side:"},
        {"type": "list", "items": [
            "A search for 7 visits 8, 3, 6, 7: found.",
            "A search for 5 visits 8, 3, 6, 4 and then runs out of descendants on 4's right side: not found.",
        ]},
        {"type": "p", "text": "To avoid duplicates another way, call `contains` before inserting. And remember the pattern from the traversals lesson: an **inorder** traversal of a binary search tree lists its values in sorted order (here 1 3 4 6 7 8 10 13 14). That's a good way to check whether a tree really is a BST, and, as your slides say, great fodder for exam questions."},

        {"type": "h", "text": "Order of insertion decides the shape"},
        {"type": "p", "text": "The same values inserted in a different order give a different tree. Inserting them already sorted is the worst case: each new value is bigger than everything so far, so it always goes right, and the tree becomes a chain:"},
        {"type": "code", "files": {**FILES, "SortedOrder.java": SORTED}, "run": "SortedOrder", "hide": HIDE},
        {"type": "diagram", "kind": "tree", "state": "1(,2(,3(,4(,5(,6(,7))))))",
         "files": {**FILES, "SortedOrder.java": SORTED}, "run": "SortedOrder", "line": 0,
         "caption": "1 to 7 inserted in order: height 6, a list."},
        {"type": "diagram", "kind": "tree", "state": "4(2(1,3),6(5,7))",
         "files": {**FILES, "SortedOrder.java": SORTED}, "run": "SortedOrder", "line": 1,
         "caption": "The same values starting from the middle: height 2, perfectly balanced."},

        {"type": "h", "text": "Big O"},
        {"type": "list", "items": [
            "Search and insert follow one path from the root, so they're **O(h)**, where h is the height.",
            "In a **balanced** BST, h is about log₂ n, so search and insert are **O(log n)**. This is the answer your slides give for searching a binary search tree.",
            "In the **worst case** (a chain), h is n − 1, so they're **O(n)**, no better than a linked list.",
            "Balanced search trees, such as the red-black trees in Princeton's *Algorithms* (section 3.3), rearrange themselves on insert to stay balanced, guaranteeing O(log n). Unit 24 looks at balancing at a high level.",
        ]},

        {"type": "h", "text": "Practice"},
        {"type": "trace", "id": "bst-trace", "kind": "tree",
         "prompt": "Insert 50, 30, 70, 40, 20, 60 and 35, in that order, into an empty BST.",
         "files": {**FILES, "BSTTrace.java": T1}, "run": "BSTTrace", "hide": HIDE,
         "question": "Which drawing shows the tree?",
         "choices": ["50(30(20,40(35,)),70(60,))", "50(30(20,35(,40)),70(60,))", "50(30(20,40(,35)),70(60,))", "50(30(20,40),70(60,35))"],
         "answer": 0,
         "explain": "35 is less than 50 (go left), more than 30 (go right), less than 40 (go left): it becomes 40's left child."},
        {"type": "answer", "id": "bst-path",
         "prompt": "In the example tree above (root 8), list the values a search for 7 visits, in order.",
         "files": {**FILES, "SearchPath.java": PATH}, "run": "SearchPath", "hide": HIDE + ["SearchPath.java"],
         "label": "Path", "show_output": False,
         "mistakes": [{"answer": "8 10 14 13", "why": "7 is smaller than 8, so the search goes left, not right."},
                      {"answer": "8 3 1", "why": "7 is bigger than 3, so the search goes right at 3."}],
         "explain": "7 < 8, go left to 3; 7 > 3, go right to 6; 7 > 6, go right to 7: found."},
        {"type": "blanks", "id": "bst-blanks", "title": "Recursive insert",
         "prompt": "Fill in the blanks in `insert`.",
         "files": {**TREE_FILES, "BST.java": BL, "BSTTester.java": BLT}, "run": "BSTTester", "hide": TREE_HIDE,
         "output": "5(2,8(6,))",
         "blanks": {
             "newnode": {"accept": ["new TreeNode<>(value)"], "hint": "An empty spot is where the new leaf goes.",
                         "wrong": [{"answer": "null", "why": "Then nothing is ever added: every insert returns an empty tree for the empty spot."}]},
             "cmp": {"accept": ["value < node.getElement()", "node.getElement() > value"], "hint": "Smaller values go left.",
                     "wrong": [{"answer": "value > node.getElement()", "why": "That sends larger values to the left, and a smaller value now matches neither test, so it's never added: 2 and 6 are missing."}]},
             "leftchild": {"accept": ["node.getLeft()"], "hint": "Insert into the left subtree.",
                           "wrong": [{"answer": "node", "why": "That calls `insert` on the same node again and again, until Java runs out of stack."}]},
         },
         "explain": "Empty spot: make the leaf. Otherwise recurse into the side the value belongs on, and link the result back in."},
        {"type": "quiz", "id": "bst-bigo",
         "question": "You insert the values 1 to 1,000 into an empty BST in increasing order, then search for 1,000. How many nodes does the search visit?",
         "choices": ["About 10", "About 500", "1,000", "1"],
         "answer": 2,
         "explain": "Sorted insertion makes a chain of height 999, so the search walks every node: O(n). A balanced tree would need about 10."},
        {"type": "quiz", "id": "bst-property",
         "question": "What is the binary search tree rule?",
         "choices": ["Every parent is larger than both its children", "At every node, everything in the left subtree is smaller than the node and everything in the right subtree is larger", "The tree is complete", "Left children are even and right children are odd"],
         "answer": 1,
         "explain": "The rule applies at every node, not just the root. \"Parent larger than both children\" is the heap rule from unit 25."},
        {"type": "quiz", "id": "bst-where-5",
         "question": "A BST has root 8, with left child 3, whose children are 1 and 6. Where does 5 go when it's inserted?",
         "choices": ["As the left child of 6", "As the right child of 3", "As the right child of 1", "As the right child of 8"],
         "answer": 0,
         "explain": "5 < 8, so left to 3. 5 > 3, so right to 6. 5 < 6, and 6 has no left child, so that's the spot."},
        {"type": "quiz", "id": "bst-duplicate",
         "question": "In this course's BST, what happens when you insert a value that's already in the tree?",
         "choices": ["It goes to the left of the equal value", "It goes to the right of the equal value", "It replaces the root", "Nothing is added: duplicates are avoided"],
         "answer": 3,
         "explain": "The insert only moves left on less-than and right on greater-than. On an equal value it does neither."},
        {"type": "quiz", "id": "bst-search-cost",
         "question": "What is the big O of searching a **balanced** binary search tree of n values, and why?",
         "choices": ["O(n): every node is visited", "O(1): the value's position is computed", "O(log n): each comparison discards one whole subtree, so the search follows a single path down", "O(n²)"],
         "answer": 2,
         "explain": "It's the same idea as binary search on a sorted array. On a tree that has degenerated into a chain, the path is n long and the search is O(n)."},
        {"type": "quiz", "id": "bst-inorder",
         "question": "What does an inorder traversal of a binary search tree produce?",
         "choices": ["The values in the order they were inserted", "The values in sorted order", "The root first", "The leaves first"],
         "answer": 1,
         "explain": "Left subtree (smaller), node, right subtree (larger), at every node. Your slides call this great fodder for exam questions."},
    ],
    "sources": [ALGS4_32, ALGS4_33, OPENDSA_TRAV, ALGS4_14],
}
