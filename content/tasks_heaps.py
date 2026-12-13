"""Write-it-yourself tasks for unit 25, heap trees. Compiled and run by build.py."""
from tasks_classes import task
from tasks_stacks import given
from ds_code import TREE_FILES

T_NOTE = "`TreeNode` and `TreeShow` are already in the editor."

WHAT = [
    given(task("w-heap-ordertree", "Heap order on linked nodes",
         "Write `Order` with a recursive `public static boolean heapOrder(TreeNode<Integer> node)`: `true` if every node's value is at least each of its children's. An empty tree is `true`. Check this node against each non-null child, then both subtrees. `main` builds `90(70(20,60),80)` and prints the result, then changes 20 to a node holding 75 (`root.getLeft().setLeft(new TreeNode<>(75))`) and prints it again. " + T_NOTE,
         {"Order.java": """public class Order {
    public static boolean heapOrder(TreeNode<Integer> node) {
        if (node == null) {
            return true;
        }
        if (node.getLeft() != null && node.getLeft().getElement() > node.getElement()) {
            return false;
        }
        if (node.getRight() != null && node.getRight().getElement() > node.getElement()) {
            return false;
        }
        return heapOrder(node.getLeft()) && heapOrder(node.getRight());
    }

    public static void main(String[] args) {
        TreeNode<Integer> root = new TreeNode<>(90);
        root.setLeft(new TreeNode<>(70));
        root.setRight(new TreeNode<>(80));
        root.getLeft().setLeft(new TreeNode<>(20));
        root.getLeft().setRight(new TreeNode<>(60));
        System.out.println(heapOrder(root));
        root.getLeft().setLeft(new TreeNode<>(75));
        System.out.println(heapOrder(root));
    }
}
"""}, "Order", "true\nfalse",
         tests={"CheckOrder.java": """public class CheckOrder {
    public static void main(String[] args) {
        TreeNode<Integer> t = new TreeNode<>(5);
        t.setRight(new TreeNode<>(5));
        System.out.println(Order.heapOrder(null) + " " + Order.heapOrder(t));
    }
}
"""}, tests_run="CheckOrder", tests_output="true true"), TREE_FILES),

    task("w-heap-isminheap", "A min heap check",
         "In a **min heap**, every value is at least its parent's, so the smallest is at the root. Write `MinCheck` with `public static boolean isMinHeap(int[] a)`, comparing each `a[i]` (from index 1) with its parent `a[(i - 1) / 2]`. `main` prints it for `{1, 3, 2, 7, 4}` and `{1, 3, 2, 0}`.",
         {"MinCheck.java": """public class MinCheck {
    public static boolean isMinHeap(int[] a) {
        for (int i = 1; i < a.length; i++) {
            if (a[i] < a[(i - 1) / 2]) {
                return false;
            }
        }
        return true;
    }

    public static void main(String[] args) {
        System.out.println(isMinHeap(new int[] {1, 3, 2, 7, 4}));
        System.out.println(isMinHeap(new int[] {1, 3, 2, 0}));
    }
}
"""}, "MinCheck", "true\nfalse",
         tests={"CheckMin.java": """public class CheckMin {
    public static void main(String[] args) {
        System.out.println(MinCheck.isMinHeap(new int[] {}) + " " + MinCheck.isMinHeap(new int[] {4, 4, 5, 9, 4}));
    }
}
"""}, tests_run="CheckMin", tests_output="true true"),
]

ARRAY = [
    given(task("w-harr-totree", "From array to tree",
         "Write `ToTree` with a recursive `public static TreeNode<Integer> build(int[] a, int i)`: the node for index `i`, with its left child built from index `2 * i + 1` and its right from `2 * i + 2`; an index past the end gives `null`. `main` prints `TreeShow.shape(build(a, 0))` for `{90, 70, 80, 20, 60, 50}`. " + T_NOTE,
         {"ToTree.java": """public class ToTree {
    public static TreeNode<Integer> build(int[] a, int i) {
        if (i >= a.length) {
            return null;
        }
        TreeNode<Integer> node = new TreeNode<>(a[i]);
        node.setLeft(build(a, 2 * i + 1));
        node.setRight(build(a, 2 * i + 2));
        return node;
    }

    public static void main(String[] args) {
        int[] a = {90, 70, 80, 20, 60, 50};
        System.out.println(TreeShow.shape(build(a, 0)));
    }
}
"""}, "ToTree", "90(70(20,60),80(50,))",
         tests={"CheckToTree.java": """public class CheckToTree {
    public static void main(String[] args) {
        System.out.println(TreeShow.shape(ToTree.build(new int[] {}, 0)) + " " + TreeShow.shape(ToTree.build(new int[] {3, 1}, 0)));
    }
}
"""}, tests_run="CheckToTree", tests_output="empty 3(1,)"), TREE_FILES),

    task("w-harr-leaves", "Which indexes are leaves?",
         "In a heap array of `size` values, index `i` is a leaf when it has no left child: `2 * i + 1 >= size`. Write `HeapLeaves` with `public static int firstLeaf(int size)`, the smallest leaf index (loop up from 0 until you find one), and `public static String leaves(int[] a)`, the leaf values separated by spaces. `main` prints `firstLeaf(10)` and `leaves` of `{95, 81, 77, 63, 70, 40, 12, 9, 50, 33}`.",
         {"HeapLeaves.java": """public class HeapLeaves {
    public static int firstLeaf(int size) {
        int i = 0;
        while (2 * i + 1 < size) {
            i++;
        }
        return i;
    }

    public static String leaves(int[] a) {
        String result = "";
        for (int i = firstLeaf(a.length); i < a.length; i++) {
            result += a[i] + " ";
        }
        return result.trim();
    }

    public static void main(String[] args) {
        System.out.println(firstLeaf(10));
        System.out.println(leaves(new int[] {95, 81, 77, 63, 70, 40, 12, 9, 50, 33}));
    }
}
"""}, "HeapLeaves", "5\n40 12 9 50 33",
         tests={"CheckLeaves.java": """public class CheckLeaves {
    public static void main(String[] args) {
        System.out.println(HeapLeaves.firstLeaf(1) + " " + HeapLeaves.firstLeaf(7) + " [" + HeapLeaves.leaves(new int[] {8, 3}) + "]");
    }
}
"""}, tests_run="CheckLeaves", tests_output="0 3 [3]",
         hints=["The leaves are always the second half of the array, from index `size / 2` on."]),
]

TASKS = {"heap-what": WHAT, "heap-array": ARRAY}
