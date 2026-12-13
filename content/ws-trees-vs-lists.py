from sources import ALGS4_32, ALGS4_33, OPENDSA_TRAV
from wshelp import step, guided, workshop, task
from tasks_stacks import given
from tasks_tvl import BST_FILES
from ds_code import TREE_NODE, TREE_FILES

C1 = """public class IntBST {
    private TreeNode root;
    private int count;

    public void insert(int value) {
        root = insert(root, value);
        count++;
    }

    private TreeNode insert(TreeNode node, int value) {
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

    public int size() {
        return count;
    }
}
"""
C2 = C1.replace("""    public int size() {""", """    public boolean contains(int value) {
        TreeNode current = root;
        while (current != null) {
            if (value == current.getData()) {
                return true;
            }
            current = value < current.getData() ? current.getLeft() : current.getRight();
        }
        return false;
    }

    public int size() {""")
C3 = C2.replace("""    public int size() {
        return count;
    }
""", """    public int size() {
        return count;
    }

    public int height() {
        return height(root);
    }

    private int height(TreeNode node) {
        if (node == null) {
            return -1;
        }
        return 1 + Math.max(height(node.getLeft()), height(node.getRight()));
    }
""")
T1 = """public class BSTTester {
    public static void main(String[] args) {
        IntBST tree = new IntBST();
        for (int v : new int[] {40, 20, 60, 10, 30}) {
            tree.insert(v);
        }
        System.out.println(tree.size());
    }
}
"""
T2 = T1.replace("""        System.out.println(tree.size());""", """        System.out.println(tree.size() + " " + tree.contains(30) + " " + tree.contains(35));""")
T3 = """public class BSTTester {
    public static void main(String[] args) {
        IntBST sorted = new IntBST();
        IntBST mixed = new IntBST();
        int[] order = {8, 4, 12, 2, 6, 10, 14, 1, 3, 5, 7, 9, 11, 13, 15};
        for (int i = 0; i < order.length; i++) {
            sorted.insert(i + 1);
            mixed.insert(order[i]);
        }
        System.out.println("sorted order: size " + sorted.size() + ", height " + sorted.height());
        System.out.println("middle first: size " + mixed.size() + ", height " + mixed.height());
    }
}
"""

LESSON = workshop(
    "ws-trees-vs-lists", "Workshop: search trees",
    "Wrap a binary search tree in a class, measure how insertion order changes its height, and build balanced trees on purpose.",
    ["Keep a tree's root private inside a class, with public methods that hide the recursion",
     "Explain how insertion order decides a BST's height, and so its big O",
     "Build a balanced tree directly from sorted data"],
    guided("ws-u23-intbst", "A BST class", "Put the tree inside a class, as `SimpleLinkedList` did for nodes. Public methods take only values; private helpers do the recursion on nodes.", [
        step("Insert and size", "Create `TreeNode`. Write `IntBST` with a private `root` and `count`. The public `insert(int)` calls a private recursive `insert(TreeNode, int)` and stores the returned root.",
             {"TreeNode.java": TREE_NODE, "IntBST.java": C1, "BSTTester.java": T1}, "BSTTester", "5",
             hint="Two methods can share a name if their parameters differ: that's overloading."),
        step("Contains", "Add `contains(int)`, walking down from `root` with a loop.",
             {"TreeNode.java": TREE_NODE, "IntBST.java": C2, "BSTTester.java": T2}, "BSTTester", "5 true false"),
        step("Height, and insertion order", "Add `height()` (with a private recursive helper). Insert 1 to 15 in order into one tree, and the same numbers middle-first into another, and compare their heights.",
             {"TreeNode.java": TREE_NODE, "IntBST.java": C3, "BSTTester.java": T3}, "BSTTester",
             "sorted order: size 15, height 14\nmiddle first: size 15, height 3",
             hint="Height 14 means a search can visit all 15 nodes; height 3 means at most 4."),
    ]),
    guided("ws-u23-balance", "Build a balanced tree from sorted data", "If you already have the values sorted, you can build a perfectly balanced BST: the middle value is the root, the left half builds the left subtree, the right half the right.", [
        step("The middle is the root", "In `Balanced`, write `build(int[] sorted, int low, int high)`, which returns the root of a tree holding `sorted[low..high]`: if `low > high`, return `null`; otherwise make a node of the middle value and build its two subtrees recursively from the halves.",
             {"TreeNode.java": TREE_NODE, "TreeShow.java": TREE_FILES["TreeShow.java"], "Balanced.java": """public class Balanced {
    public static TreeNode build(int[] sorted, int low, int high) {
        if (low > high) {
            return null;
        }
        int mid = (low + high) / 2;
        TreeNode node = new TreeNode(sorted[mid]);
        node.setLeft(build(sorted, low, mid - 1));
        node.setRight(build(sorted, mid + 1, high));
        return node;
    }

    public static void main(String[] args) {
        int[] values = {1, 2, 3, 4, 5, 6, 7};
        System.out.println(TreeShow.shape(build(values, 0, values.length - 1)));
    }
}
"""}, "Balanced", "4(2(1,3),6(5,7))"),
        step("Any size", "Try 10 values. With an even count, `(low + high) / 2` picks the left of the two middles, and the tree is still balanced: subtree heights never differ by more than 1.",
             {"TreeNode.java": TREE_NODE, "TreeShow.java": TREE_FILES["TreeShow.java"], "Balanced.java": """public class Balanced {
    public static TreeNode build(int[] sorted, int low, int high) {
        if (low > high) {
            return null;
        }
        int mid = (low + high) / 2;
        TreeNode node = new TreeNode(sorted[mid]);
        node.setLeft(build(sorted, low, mid - 1));
        node.setRight(build(sorted, mid + 1, high));
        return node;
    }

    public static void main(String[] args) {
        int[] values = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10};
        System.out.println(TreeShow.shape(build(values, 0, values.length - 1)));
    }
}
"""}, "Balanced", "5(2(1,3(,4)),8(6(,7),9(,10)))"),
    ]),
    given(task("ws-u23-isbst", "Is it a BST?",
         "Checking each node against its own children isn't enough: every value in a left subtree must be smaller than the node, however deep. Write `Check` with `public static boolean isBST(TreeNode node, long low, long high)`: `null` is fine; otherwise the node's value must satisfy `low <= value < high`, and its left subtree must fit in `[low, value)` and its right in `[value, high)`. `main` prints `isBST(root, Long.MIN_VALUE, Long.MAX_VALUE)` for `BST.build(8, 3, 10, 1, 6)`, then for that tree after changing its root's left child to a node holding 9 (by `setLeft(new TreeNode(9))`). `TreeNode`, `TreeShow` and `BST` are already in the editor.",
         {"Check.java": """public class Check {
    public static boolean isBST(TreeNode node, long low, long high) {
        if (node == null) {
            return true;
        }
        int value = node.getData();
        if (value < low || value >= high) {
            return false;
        }
        return isBST(node.getLeft(), low, value) && isBST(node.getRight(), value, high);
    }

    public static void main(String[] args) {
        TreeNode root = BST.build(8, 3, 10, 1, 6);
        System.out.println(isBST(root, Long.MIN_VALUE, Long.MAX_VALUE));
        root.setLeft(new TreeNode(9));
        System.out.println(isBST(root, Long.MIN_VALUE, Long.MAX_VALUE));
    }
}
"""}, "Check", "true\nfalse",
         tests={"CheckCheck.java": """public class CheckCheck {
    public static void main(String[] args) {
        TreeNode root = BST.build(8, 3, 10);
        root.getLeft().setRight(new TreeNode(12));
        System.out.println(Check.isBST(root, Long.MIN_VALUE, Long.MAX_VALUE) + " " + Check.isBST(null, 0, 1));
    }
}
"""}, tests_run="CheckCheck", tests_output="false true",
         hints=["In the test, 12 is a valid right child of 3, but it's in 8's left subtree, so it must be less than 8."]), BST_FILES),
    given(task("ws-u23-range", "Count values in a range",
         "Write `Range` with a recursive `public static int countBetween(TreeNode node, int low, int high)`: how many values in the BST are between `low` and `high` inclusive. Use the BST rule to skip subtrees: if the node's value is below `low`, only the right subtree can have matches; if above `high`, only the left. `main` prints it for `BST.build(8, 3, 10, 1, 6, 14, 4, 7, 13)` with ranges 4–10 and 15–20. `TreeNode`, `TreeShow` and `BST` are already in the editor.",
         {"Range.java": """public class Range {
    public static int countBetween(TreeNode node, int low, int high) {
        if (node == null) {
            return 0;
        }
        int value = node.getData();
        if (value < low) {
            return countBetween(node.getRight(), low, high);
        }
        if (value > high) {
            return countBetween(node.getLeft(), low, high);
        }
        return 1 + countBetween(node.getLeft(), low, high) + countBetween(node.getRight(), low, high);
    }

    public static void main(String[] args) {
        TreeNode root = BST.build(8, 3, 10, 1, 6, 14, 4, 7, 13);
        System.out.println(countBetween(root, 4, 10));
        System.out.println(countBetween(root, 15, 20));
    }
}
"""}, "Range", "5\n0",
         tests={"CheckRange.java": """public class CheckRange {
    public static void main(String[] args) {
        System.out.println(Range.countBetween(BST.build(5, 5, 5), 5, 5));
    }
}
"""}, tests_run="CheckRange", tests_output="3"), BST_FILES),
    [ALGS4_32, ALGS4_33, OPENDSA_TRAV],
)
