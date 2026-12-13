from sources import ALGS4_32, ALGS4_33, OPENDSA_TRAV, ALGS4_14
from ds_code import TREE_FILES, TREE_HIDE, main_class, lines

BST = """public class BST {
    // Insert value into the binary search tree rooted at node; returns the root.
    public static TreeNode insert(TreeNode node, int value) {
        if (node == null) {
            return new TreeNode(value);
        }
        if (value < node.getData()) {
            node.setLeft(insert(node.getLeft(), value));
        } else {
            node.setRight(insert(node.getRight(), value));
        }
        return node;
    }

    // Walk down from the root, going left or right at each node: O(height).
    public static boolean contains(TreeNode node, int value) {
        TreeNode current = node;
        while (current != null) {
            if (value == current.getData()) {
                return true;
            }
            if (value < current.getData()) {
                current = current.getLeft();
            } else {
                current = current.getRight();
            }
        }
        return false;
    }

    public static TreeNode build(int... values) {
        TreeNode root = null;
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
    'TreeNode root = BST.build(8, 3, 10, 1, 6, 14, 4, 7, 13);',
    'System.out.println(TreeShow.shape(root));',
    'System.out.println(BST.contains(root, 7) + " " + BST.contains(root, 5));',
))
SORTED = main_class("SortedOrder", lines(
    'TreeNode sorted = BST.build(1, 2, 3, 4, 5, 6, 7);',
    'TreeNode mixed = BST.build(4, 2, 6, 1, 3, 5, 7);',
    'System.out.println(TreeShow.shape(sorted));',
    'System.out.println(TreeShow.shape(mixed));',
))
PATH = """public class SearchPath {
    public static void main(String[] args) {
        TreeNode current = BST.build(8, 3, 10, 1, 6, 14, 4, 7, 13);
        int target = 7;
        String path = "";
        while (current != null) {
            path += current.getData() + " ";
            if (target == current.getData()) {
                break;
            }
            current = target < current.getData() ? current.getLeft() : current.getRight();
        }
        System.out.println(path.trim());
    }
}
"""
T1 = main_class("BSTTrace", lines(
    'TreeNode root = BST.build(50, 30, 70, 40, 20, 60, 35);',
    'System.out.println(TreeShow.shape(root));',
))
BL = BST.replace("""        if (value < node.getData()) {
            node.setLeft(insert(node.getLeft(), value));
        } else {
            node.setRight(insert(node.getRight(), value));
        }""", """        if ([[cmp]]) {
            node.setLeft(insert([[leftchild]], value));
        } else {
            node.setRight(insert(node.getRight(), value));
        }""").replace("""        if (node == null) {
            return new TreeNode(value);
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
        "Search a binary search tree, and trace the path a search takes",
        "Give the big O of search and insert for balanced and unbalanced trees",
    ],
    "cos225": "The final exam guide asks how to insert into a binary search tree, and to interpret the big O of trees. Insertion order and balance are the key to both.",
    "blocks": [
        {"type": "h", "text": "The ordering rule"},
        {"type": "p", "text": "A **binary search tree** (BST) is a binary tree where, at every node, all the values in the left subtree are smaller than the node's value and all the values in the right subtree are larger (this course sends equal values right). That rule lets you find a value the way you'd look up a word in a dictionary: compare, then discard half."},

        {"type": "h", "text": "Insert and search"},
        {"type": "p", "text": "Both start at the root and go down: left if the value is smaller, right if it's larger or equal. A search stops when it finds the value or falls off the tree; an insert keeps going until it falls off, and puts the new node in that empty spot. New nodes are always added as leaves."},
        {"type": "code", "files": {**TREE_FILES, "BST.java": BST}, "hide": TREE_HIDE, "show": False},
        {"type": "code", "files": {**FILES, "BSTDemo.java": DEMO}, "run": "BSTDemo", "hide": HIDE},
        {"type": "diagram", "kind": "tree", "state": "8(3(1,6(4,7)),10(,14(13,)))",
         "files": {**FILES, "BSTDemo.java": DEMO}, "run": "BSTDemo", "line": 0,
         "caption": "The example tree from unit 22 is a binary search tree: it's what you get inserting 8, 3, 10, 1, 6, 14, 4, 7, 13 in that order."},
        {"type": "list", "items": [
            "`insert` is recursive: it returns the root of the subtree after inserting, so `node.setLeft(insert(node.getLeft(), value))` both finds the spot and links in the new leaf.",
            "`contains` uses a loop: there's only ever one way down, so it doesn't need to explore both subtrees.",
            "A search for 7 visits 8, 3, 6, 7. A search for 5 visits 8, 3, 6, 4 and then falls off 4's right side: not found.",
        ]},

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
            "In a **balanced** BST, h is about log₂ n, so search and insert are **O(log n)**.",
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
             "newnode": {"accept": ["new TreeNode(value)"], "hint": "An empty spot is where the new leaf goes.",
                         "wrong": [{"answer": "null", "why": "Then nothing is ever added: every insert returns an empty tree for the empty spot."}]},
             "cmp": {"accept": ["value < node.getData()", "node.getData() > value"], "hint": "Smaller values go left.",
                     "wrong": [{"answer": "value > node.getData()", "why": "That puts larger values on the left: the tree is a mirror image and no longer a BST by this course's rule."}]},
             "leftchild": {"accept": ["node.getLeft()"], "hint": "Insert into the left subtree.",
                           "wrong": [{"answer": "node", "why": "That calls `insert` on the same node again and again, until Java runs out of stack."}]},
         },
         "explain": "Empty spot: make the leaf. Otherwise recurse into the side the value belongs on, and link the result back in."},
        {"type": "quiz", "id": "bst-bigo",
         "question": "You insert the values 1 to 1,000 into an empty BST in increasing order, then search for 1,000. How many nodes does the search visit?",
         "choices": ["About 10", "About 500", "1,000", "1"],
         "answer": 2,
         "explain": "Sorted insertion makes a chain of height 999, so the search walks every node: O(n). A balanced tree would need about 10."},
    ],
    "sources": [ALGS4_32, ALGS4_33, OPENDSA_TRAV, ALGS4_14],
}
