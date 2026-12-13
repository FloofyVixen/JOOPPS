from sources import INTROCS_REC, OPENDSA_TRAV, ALGS4_32
from ds_code import (NODE, SAMPLE_FILES, SAMPLE_HIDE, SAMPLE_STATE, TREE_FILES, TREE_HIDE, TREE_NODE_LECTURE, SAMPLE,
                     main_class, lines)

COUNTDOWN = """public class Countdown {
    public static void countdown(int n) {
        // Base case: the simplest input, answered without another call.
        if (n == 0) {
            System.out.println("liftoff");
            return;
        }
        System.out.println(n);
        // Recursive case: do one step, then hand a smaller problem to the same method.
        countdown(n - 1);
    }

    public static void main(String[] args) {
        countdown(3);
    }
}
"""
LISTREC = """public class ListRecursion {
    // The size of the list starting at head: 0 for an empty list,
    // otherwise this node plus the size of the rest.
    public static int size(Node head) {
        if (head == null) {
            return 0;
        }
        return 1 + size(head.getNext());  // this node, plus the size of the rest of the list
    }

    public static int sum(Node head) {
        if (head == null) {
            return 0;
        }
        return head.getData() + sum(head.getNext());
    }

    public static void main(String[] args) {
        Node head = new Node(4);
        head.setNext(new Node(7));
        head.getNext().setNext(new Node(2));
        System.out.println(size(head) + " " + sum(head));
        System.out.println(size(null) + " " + sum(null));
    }
}
"""
TREEREC = """public class TreeRecursion {
    public static int size(TreeNode<Integer> node) {
        // Base case: an empty tree has no nodes.
        if (node == null) {
            return 0;
        }
        // This node, plus everything in its left subtree, plus everything in its right
        // subtree.
        return 1 + size(node.getLeft()) + size(node.getRight());
    }

    public static int sum(TreeNode<Integer> node) {
        if (node == null) {
            return 0;
        }
        return node.getElement() + sum(node.getLeft()) + sum(node.getRight());
    }

    // Height in edges: a single node has height 0, so an empty tree is -1.
    public static int height(TreeNode<Integer> node) {
        if (node == null) {
            return -1;
        }
        // One edge down to whichever subtree is taller.
        return 1 + Math.max(height(node.getLeft()), height(node.getRight()));
    }

    public static void main(String[] args) {
        TreeNode<Integer> root = Sample.build();
        System.out.println("size " + size(root) + ", sum " + sum(root) + ", height " + height(root));
        System.out.println("height of the subtree at 10: " + height(root.getRight()));
        System.out.println("height of a leaf: " + height(new TreeNode<>(5)));
    }
}
"""
NOBASE = """public class NoBase {
    // Meant to add n + (n - 1) + ... + 1, but nothing ever stops it.
    public static int sumTo(int n) {
        return n + sumTo(n - 1);  // calls itself with 2, 1, 0, -1, ... and never stops
    }

    public static void main(String[] args) {
        System.out.println(sumTo(3));
    }
}
"""
COUNTLEAVES_BL = """public class LeafCount {
    public static int leaves(TreeNode<Integer> node) {
        if (node == null) {
            return [[base]];
        }
        if ([[isleaf]]) {
            return 1;
        }
        return [[recurse]];
    }

    public static void main(String[] args) {
        System.out.println(leaves(Sample.build()));
        System.out.println(leaves(null));
        TreeNode<Integer> lopsided = new TreeNode<>(1);
        lopsided.setLeft(new TreeNode<>(2));
        lopsided.getLeft().setLeft(new TreeNode<>(3));
        lopsided.getLeft().setRight(new TreeNode<>(4));
        System.out.println(leaves(lopsided));
    }
}
"""
HT = main_class("Heights", lines(
    'TreeNode<Integer> root = Sample.build();',
    'System.out.println(TreeRecursion.height(root.getLeft()));',
))
MYST = """public class Mystery {
    public static int mystery(TreeNode<Integer> node) {
        if (node == null) {
            return 0;
        }
        int best = node.getElement();
        best = Math.max(best, mystery(node.getLeft()));
        best = Math.max(best, mystery(node.getRight()));
        return best;
    }

    public static void main(String[] args) {
        System.out.println(mystery(Sample.build()));
    }
}
"""

INSIDE = main_class("Inside", lines(
    'TreeNode<Integer> root = Sample.build();',
    '// The lecture\'s style: a node works these out about itself, so the call is',
    '// root.height(), not height(root).',
    'System.out.println(root.height() + " " + root.isLeaf());',
    'TreeNode<Integer> ten = root.getRight();',
    'System.out.println(ten.height() + " " + ten.getRight().getLeft().isLeaf());',
))

LESSON = {
    "id": "tree-recursion",
    "title": "Recursion: size, sum and height",
    "summary": "A tree is made of smaller trees, so the natural way to process one is a method that calls itself on each subtree. Recursion works on linked lists too.",
    "goals": [
        "Write a recursive method with a base case and a recursive case",
        "Process a linked list recursively",
        "Compute a tree's size, sum and height recursively",
        "Recognise the error a missing base case causes",
    ],
    "cos225": "The final exam guide lists recursion as a way to traverse a linked list, and asks how a tree's height is calculated. Your slides say all tree traversals should be done with recursion, because loops can't follow branches. This lesson sets that up; the next one does the three traversals.",
    "blocks": [
        {"type": "h", "text": "A method that calls itself"},
        {"type": "p", "text": "A **recursive** method solves a problem by calling itself on a smaller version of the same problem. It needs two parts:"},
        {"type": "list", "items": [
            "A **base case**: a version so small it's answered directly, without calling itself.",
            "A **recursive case**: handle one small piece, and let a call to the same method handle the rest, which must be closer to the base case.",
        ]},
        {"type": "code", "files": {"Countdown.java": COUNTDOWN}, "run": "Countdown",
         "after": "`countdown(3)` prints 3 and calls `countdown(2)`, which prints 2 and calls `countdown(1)`, and so on, until `countdown(0)` hits the base case. Each call waits on the call stack (unit 13) until the one it made returns."},

        {"type": "h", "text": "Recursion on a linked list"},
        {"type": "p", "text": "Unit 16 said every node on its own is a linked list. That's exactly the smaller problem recursion needs: a list is either empty (`null`, the base case) or a node followed by a shorter list, `head.getNext()`."},
        {"type": "code", "files": {"Node.java": NODE, "ListRecursion.java": LISTREC}, "run": "ListRecursion", "hide": ["Node.java"],
         "after": "`size(4 → 7 → 2)` is 1 + `size(7 → 2)` = 1 + 1 + `size(2)` = 1 + 1 + 1 + `size(null)` = 3. The loop version from unit 16 does the same work; recursion just describes it differently."},

        {"type": "h", "text": "Recursion on a tree"},
        {"type": "p", "text": "A tree is either empty or a root with a left subtree and a right subtree, each a smaller tree. So a tree method handles the root and makes two recursive calls, one per child:"},
        {"type": "code", "files": {**SAMPLE_FILES, "TreeRecursion.java": TREEREC}, "run": "TreeRecursion", "hide": SAMPLE_HIDE},
        {"type": "diagram", "kind": "tree", "state": SAMPLE_STATE,
         "files": {**SAMPLE_FILES, "TreeRecursion.java": TREEREC,
                   "ShowIt.java": main_class("ShowIt", lines('System.out.println(TreeShow.shape(Sample.build()));'))},
         "run": "ShowIt", "caption": "The example tree, for checking the numbers."},
        {"type": "list", "items": [
            "**size**: an empty tree has 0 nodes; otherwise 1 (the root) plus the sizes of the two subtrees.",
            "**height**: the root's height is one more edge than the taller of its two subtrees. A single node has height 0, so the empty tree is given −1, which makes 1 + max(−1, −1) = 0 come out right. These are the values your slides give: empty tree −1, single node 0.",
            "Each method visits every node once, so each is O(n).",
        ]},

        {"type": "h", "text": "The same methods inside the node"},
        {"type": "p", "text": "In lecture, methods like these are written inside the `TreeNode` class itself, so you call `root.height()` instead of `height(root)`. A method can't be called on `null`, so there's no base case for an empty tree. Instead, each method checks whether a child exists before asking it:"},
        {"type": "code", "files": {"TreeNode.java": TREE_NODE_LECTURE, "Sample.java": SAMPLE, "Inside.java": INSIDE}, "run": "Inside",
         "hide": ["TreeNode.java", "Sample.java"]},
        {"type": "snippet", "code": """    public boolean isLeaf() {
        return left == null && right == null;
    }

    // Height in edges: a leaf has height 0. A missing child counts as -1.
    public int height() {
        int leftHeight = (left == null) ? -1 : left.height();
        int rightHeight = (right == null) ? -1 : right.height();
        return 1 + Math.max(leftHeight, rightHeight);
    }""", "caption": "Inside `TreeNode<T>`"},
        {"type": "p", "text": "Both styles compute the same thing. The version that takes a node as a parameter handles the empty tree in one place; the version inside the class reads more naturally. On the exam, follow whichever the scaffolding uses."},

        {"type": "h", "text": "Forgetting the base case"},
        {"type": "p", "text": "Without a base case, the calls never stop. Each one adds a frame to the call stack until Java runs out of room and throws `StackOverflowError`:"},
        {"type": "code", "files": {"NoBase.java": NOBASE}, "run": "NoBase", "expect": "runtime",
         "after": "`sumTo(3)` calls `sumTo(2)`, `sumTo(1)`, `sumTo(0)`, `sumTo(-1)`, … and never stops. The trace is thousands of identical lines long. The fix is a base case, such as `if (n == 0) return 0;`. In a list or tree method, forgetting to stop at `null` fails even sooner: the next call does `null.getNext()` and throws a `NullPointerException`."},

        {"type": "h", "text": "Practice"},
        {"type": "blanks", "id": "rec-leaves", "title": "Count the leaves",
         "prompt": "Fill in `leaves` so it counts the leaves of a tree. The example tree has 4.",
         "files": {**SAMPLE_FILES, "LeafCount.java": COUNTLEAVES_BL}, "run": "LeafCount", "hide": SAMPLE_HIDE,
         "output": "4\n0\n2",
         "blanks": {
             "base": {"accept": ["0"], "hint": "An empty tree has no leaves."},
             "isleaf": {"accept": ["node.getLeft() == null && node.getRight() == null", "node.getRight() == null && node.getLeft() == null"],
                        "hint": "A leaf has no children at all.",
                        "wrong": [{"answer": "node.getLeft() == null || node.getRight() == null", "why": "That also counts nodes with one child as leaves, and stops before reaching the real leaves below them. In the last test tree, 1 has only a left child, so it's counted as a single leaf instead of finding 3 and 4."}]},
             "recurse": {"accept": ["leaves(node.getLeft()) + leaves(node.getRight())", "leaves(node.getRight()) + leaves(node.getLeft())"],
                         "hint": "An internal node isn't a leaf itself; add up the leaves of its two subtrees.",
                         "wrong": [{"answer": "1 + leaves(node.getLeft()) + leaves(node.getRight())", "why": "That counts the internal node too, so the answer becomes the number of nodes (9)."}]},
         },
         "explain": "Base case: an empty tree has 0 leaves. A leaf counts 1. Anything else: the leaves of its left subtree plus the leaves of its right."},
        {"type": "answer", "id": "rec-height3",
         "prompt": "Using the example tree and `height` from above, what does `height(root.getLeft())` return? (That's the subtree rooted at 3.)",
         "files": {**SAMPLE_FILES, "TreeRecursion.java": TREEREC, "Heights.java": HT}, "run": "Heights",
         "hide": SAMPLE_HIDE + ["TreeRecursion.java"], "label": "Height",
         "mistakes": [{"answer": "3", "why": "That's the height of the whole tree. The subtree at 3 is one level shorter."},
                      {"answer": "5", "why": "That's the number of nodes in the subtree, not its height."}],
         "explain": "The longest path down from 3 is 3, 6, 4 (or 3, 6, 7): two edges."},
        {"type": "predict", "id": "rec-mystery",
         "prompt": "What does `mystery` return for the example tree?",
         "files": {**SAMPLE_FILES, "Mystery.java": MYST}, "run": "Mystery", "hide": SAMPLE_HIDE,
         "choices": ["14", "8", "62", "13"],
         "answer": 0,
         "explain": "Each call returns the biggest of its node's value and the results for its two subtrees, so `mystery` finds the largest value in the tree: 14."},
        {"type": "quiz", "id": "rec-parts",
         "question": "What two parts does every working recursive method need?",
         "choices": ["A loop and a counter", "A base case that answers directly, and a recursive case that calls the method on a smaller problem", "Two parameters", "A `while` and a `return`"],
         "answer": 1,
         "explain": "The recursive case makes progress towards the base case. The base case is where the calls stop."},
        {"type": "quiz", "id": "rec-no-base",
         "question": "A recursive method has no base case. What happens when it runs?",
         "choices": ["It keeps calling itself until the call stack is full, then stops with a `StackOverflowError`", "It returns 0", "It doesn't compile", "It runs forever without any error"],
         "answer": 0,
         "explain": "Every call waits for the next one to return, and each waiting call takes up room on the call stack."},
        {"type": "quiz", "id": "rec-size-base",
         "question": "In the recursive `size` for a tree, what does the base case return, and for which input?",
         "choices": ["1, for a leaf", "−1, for an empty tree", "The root's element, for any tree", "0, for an empty tree (`node == null`)"],
         "answer": 3,
         "explain": "An empty tree has no nodes. Every other tree is 1, for the node itself, plus the sizes of its two subtrees."},
        {"type": "quiz", "id": "rec-height-base",
         "question": "Why does `height` return −1 for an empty tree?",
         "choices": ["It's an error code", "So that a leaf comes out as 1 + max(−1, −1) = 0", "Because trees can't be empty", "Because −1 is the default value of an `int`"],
         "answer": 1,
         "explain": "Height counts links. A leaf has none below it, and the formula only gives 0 for a leaf if the empty subtrees beneath it count as −1."},
        {"type": "predict", "id": "rec-sum-to",
         "prompt": "This version has its base case. What does it print?",
         "files": {"SumTo.java": """public class SumTo {
    public static int sumTo(int n) {
        if (n == 0) {
            return 0;
        }
        return n + sumTo(n - 1);
    }

    public static void main(String[] args) {
        System.out.println(sumTo(4));
    }
}
"""},
         "run": "SumTo",
         "choices": ["4", "0", "10", "24"],
         "answer": 2,
         "explain": "4 + sumTo(3) = 4 + 3 + sumTo(2), and so on down to sumTo(0), which is 0: 4 + 3 + 2 + 1 = 10."},
    ],
    "sources": [INTROCS_REC, OPENDSA_TRAV, ALGS4_32],
}
