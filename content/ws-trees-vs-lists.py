from sources import ALGS4_32, ALGS4_33, OPENDSA_TRAV
from wshelp import step, guided, workshop, task
from tasks_stacks import given
from tasks_tvl import BST_FILES
from ds_code import TREE_NODE, TREE_FILES

C1 = """public class IntBST {
    private TreeNode<Integer> root;
    private int count;

    public TreeNode<Integer> getRoot() {
        return root;
    }

    public void insert(int value) {
        root = insert(root, value);
        count++;
    }

    private TreeNode<Integer> insert(TreeNode<Integer> node, int value) {
        if (node == null) {
            return new TreeNode<>(value);
        }
        if (value < node.getElement()) {
            node.setLeft(insert(node.getLeft(), value));
        } else if (value > node.getElement()) {
            node.setRight(insert(node.getRight(), value));
        }
        return node;
    }

    public int size() {
        return count;
    }

    public boolean isEmpty() {
        return root == null;
    }
}
"""
C2 = C1.replace("""    public void insert(int value) {
        root = insert(root, value);
        count++;
    }
""", """    public void insert(int value) {
        if (contains(value)) {
            return;
        }
        root = insert(root, value);
        count++;
    }

    public boolean contains(int target) {
        return contains(root, target);
    }

    private boolean contains(TreeNode<Integer> node, int target) {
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
""")
C3 = C2.replace("""    public int size() {
        return count;
    }
""", """    public int size() {
        return count;
    }

    public int height() {
        return height(root);
    }

    private int height(TreeNode<Integer> node) {
        if (node == null) {
            return -1;
        }
        return 1 + Math.max(height(node.getLeft()), height(node.getRight()));
    }
""")
T1 = """public class BSTTester {
    public static void main(String[] args) {
        IntBST tree = new IntBST();
        System.out.println(tree.isEmpty() + " " + tree.size());
        for (int v : new int[] {40, 20, 60, 10, 30}) {
            tree.insert(v);
        }
        System.out.println(tree.isEmpty() + " " + tree.size() + " " + tree.getRoot().getElement());
    }
}
"""
T2 = """public class BSTTester {
    public static void main(String[] args) {
        IntBST tree = new IntBST();
        for (int v : new int[] {40, 20, 60, 10, 30, 20, 40}) {
            tree.insert(v);
        }
        System.out.println(tree.size() + " " + tree.contains(30) + " " + tree.contains(35));
    }
}
"""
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
    guided("ws-u23-intbst", "A BST class", "Your slides' to-do list for a tree class: a private root with a getter, insert, size, isEmpty, contains. Put the tree inside a class, as `SimpleLinkedList` did for nodes. Public methods take only values; private helpers do the recursion on nodes.", [
        step("Root, insert, size and isEmpty", "Create `TreeNode<T>`. Write `IntBST` with a private `root` (and a `getRoot()` getter) and a `count`. The public `insert(int)` calls a private recursive `insert(TreeNode<Integer>, int)` and stores the returned root. Add `size()` and `isEmpty()`.",
             {"TreeNode.java": TREE_NODE, "IntBST.java": C1, "BSTTester.java": T1}, "BSTTester", "true 0\nfalse 5 40",
             hint="Two methods can share a name if their parameters differ: that's overloading."),
        step("Contains, and no duplicates", "Add `contains(int)` with a private recursive helper: `false` at an empty spot, `true` on a match, otherwise search only the side the target could be on. Then make `insert` return early when the value is already there, so duplicates are neither added nor counted. The tester inserts 20 and 40 twice.",
             {"TreeNode.java": TREE_NODE, "IntBST.java": C2, "BSTTester.java": T2}, "BSTTester", "5 true false"),
        step("Height, and insertion order", "Add `height()` (with a private recursive helper). Insert 1 to 15 in order into one tree, and the same numbers middle-first into another, and compare their heights.",
             {"TreeNode.java": TREE_NODE, "IntBST.java": C3, "BSTTester.java": T3}, "BSTTester",
             "sorted order: size 15, height 14\nmiddle first: size 15, height 3",
             hint="Height 14 means a search can visit all 15 nodes; height 3 means at most 4."),
    ]),
    guided("ws-u23-balance", "Build a balanced tree from sorted data", "If you already have the values sorted, you can build a perfectly balanced BST: the middle value is the root, the left half builds the left subtree, the right half the right.", [
        step("The middle is the root", "In `Balanced`, write `build(int[] sorted, int low, int high)`, which returns the root of a tree holding `sorted[low..high]`: if `low > high`, return `null`; otherwise make a node of the middle value and build its two subtrees recursively from the halves.",
             {"TreeNode.java": TREE_NODE, "TreeShow.java": TREE_FILES["TreeShow.java"], "Balanced.java": """public class Balanced {
    public static TreeNode<Integer> build(int[] sorted, int low, int high) {
        if (low > high) {
            return null;
        }
        int mid = (low + high) / 2;
        TreeNode<Integer> node = new TreeNode<>(sorted[mid]);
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
    public static TreeNode<Integer> build(int[] sorted, int low, int high) {
        if (low > high) {
            return null;
        }
        int mid = (low + high) / 2;
        TreeNode<Integer> node = new TreeNode<>(sorted[mid]);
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
         "Checking each node against its own children isn't enough: every value in a left subtree must be smaller than the node, however deep. Write `Check` with `public static boolean isBST(TreeNode<Integer> node, long low, long high)`: `null` is fine; otherwise the node's value must be strictly between the bounds, `low < value < high`, its left subtree must fit between `low` and `value`, and its right subtree between `value` and `high`. `main` prints `isBST(root, Long.MIN_VALUE, Long.MAX_VALUE)` for `BST.build(8, 3, 10, 1, 6)`, then for that tree after changing its root's left child to a node holding 9 (by `setLeft(new TreeNode<>(9))`). `TreeNode`, `TreeShow` and `BST` are already in the editor.",
         {"Check.java": """public class Check {
    public static boolean isBST(TreeNode<Integer> node, long low, long high) {
        if (node == null) {
            return true;
        }
        int value = node.getElement();
        if (value <= low || value >= high) {
            return false;
        }
        return isBST(node.getLeft(), low, value) && isBST(node.getRight(), value, high);
    }

    public static void main(String[] args) {
        TreeNode<Integer> root = BST.build(8, 3, 10, 1, 6);
        System.out.println(isBST(root, Long.MIN_VALUE, Long.MAX_VALUE));
        root.setLeft(new TreeNode<>(9));
        System.out.println(isBST(root, Long.MIN_VALUE, Long.MAX_VALUE));
    }
}
"""}, "Check", "true\nfalse",
         tests={"CheckCheck.java": """public class CheckCheck {
    public static void main(String[] args) {
        TreeNode<Integer> root = BST.build(8, 3, 10);
        root.getLeft().setRight(new TreeNode<>(12));
        TreeNode<Integer> twin = new TreeNode<>(5);
        twin.setLeft(new TreeNode<>(5));
        System.out.println(Check.isBST(root, Long.MIN_VALUE, Long.MAX_VALUE) + " " + Check.isBST(null, 0, 1)
                + " " + Check.isBST(twin, Long.MIN_VALUE, Long.MAX_VALUE));
    }
}
"""}, tests_run="CheckCheck", tests_output="false true false",
         hints=["In the test, 12 is a valid right child of 3, but it's in 8's left subtree, so it must be less than 8.",
                "A duplicate isn't allowed either: the bounds are strict on both sides."]), BST_FILES),
    given(task("ws-u23-range", "Count values in a range",
         "Write `Range` with a recursive `public static int countBetween(TreeNode<Integer> node, int low, int high)`: how many values in the BST are between `low` and `high` inclusive. Use the BST rule to skip subtrees: if the node's value is below `low`, only the right subtree can have matches; if above `high`, only the left. `main` prints it for `BST.build(8, 3, 10, 1, 6, 14, 4, 7, 13)` with ranges 4–10 and 15–20. `TreeNode`, `TreeShow` and `BST` are already in the editor.",
         {"Range.java": """public class Range {
    public static int countBetween(TreeNode<Integer> node, int low, int high) {
        if (node == null) {
            return 0;
        }
        int value = node.getElement();
        if (value < low) {
            return countBetween(node.getRight(), low, high);
        }
        if (value > high) {
            return countBetween(node.getLeft(), low, high);
        }
        return 1 + countBetween(node.getLeft(), low, high) + countBetween(node.getRight(), low, high);
    }

    public static void main(String[] args) {
        TreeNode<Integer> root = BST.build(8, 3, 10, 1, 6, 14, 4, 7, 13);
        System.out.println(countBetween(root, 4, 10));
        System.out.println(countBetween(root, 15, 20));
    }
}
"""}, "Range", "5\n0",
         tests={"CheckRange.java": """public class CheckRange {
    public static void main(String[] args) {
        System.out.println(Range.countBetween(BST.build(5, 3, 8, 5), 3, 5) + " " + Range.countBetween(null, 0, 9));
    }
}
"""}, tests_run="CheckRange", tests_output="2 0"), BST_FILES),
    [ALGS4_32, ALGS4_33, OPENDSA_TRAV],
)
