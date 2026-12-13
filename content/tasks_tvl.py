"""Write-it-yourself tasks for unit 23, Basic Trees vs Linked Lists. Compiled and run by build.py."""
import importlib.util
import os
from tasks_classes import task
from tasks_stacks import given
from ds_code import TREE_FILES

_spec = importlib.util.spec_from_file_location("tvl_bst", os.path.join(os.path.dirname(__file__), "tvl-bst.py"))
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
BST = _mod.BST
BST_FILES = {**TREE_FILES, "BST.java": BST}
T_NOTE = "`TreeNode` and `TreeShow` are already in the editor."
B_NOTE = "`TreeNode`, `TreeShow` and the lesson's `BST` (with `insert`, `contains` and `build`) are already in the editor."

COMPARE = [
    given(task("w-tvl-level", "Fill a tree level by level",
         "Write `Filler` with `public static TreeNode insertLevelOrder(TreeNode root, int value)`, which puts a new node in the shallowest, leftmost free child slot and returns the root (a new node if the tree was empty). Use a `Queue<TreeNode>` to visit nodes level by level. `main` inserts 1 to 7 and prints `TreeShow.shape`. " + T_NOTE,
         {"Filler.java": """import java.util.ArrayDeque;
import java.util.Queue;

public class Filler {
    public static TreeNode insertLevelOrder(TreeNode root, int value) {
        TreeNode node = new TreeNode(value);
        if (root == null) {
            return node;
        }
        Queue<TreeNode> toVisit = new ArrayDeque<>();
        toVisit.add(root);
        while (!toVisit.isEmpty()) {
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
        return root;
    }

    public static void main(String[] args) {
        TreeNode root = null;
        for (int v = 1; v <= 7; v++) {
            root = insertLevelOrder(root, v);
        }
        System.out.println(TreeShow.shape(root));
    }
}
"""}, "Filler", "1(2(4,5),3(6,7))",
         tests={"CheckFiller.java": """public class CheckFiller {
    public static void main(String[] args) {
        TreeNode root = null;
        for (int v = 10; v <= 13; v++) {
            root = Filler.insertLevelOrder(root, v);
        }
        System.out.println(TreeShow.shape(root));
    }
}
"""}, tests_run="CheckFiller", tests_output="10(11(13,),12)"), TREE_FILES),

    task("w-tvl-capacity", "How many fit?",
         "Write `Fit` with two methods: `public static long maxNodes(int height)`, the most nodes a binary tree of that height (in edges) can hold, 2<sup>height+1</sup> − 1, computed with a loop; and `public static int minHeight(long n)`, the smallest height that can hold `n` nodes (n ≥ 1): start at height 0 and go up until `maxNodes` is at least `n`. `main` prints `maxNodes(3)`, `minHeight(1000)` and `minHeight(1)` on one line.",
         {"Fit.java": """public class Fit {
    public static long maxNodes(int height) {
        long nodes = 1;
        for (int level = 0; level <= height; level++) {
            nodes *= 2;
        }
        return nodes - 1;
    }

    public static int minHeight(long n) {
        int height = 0;
        while (maxNodes(height) < n) {
            height++;
        }
        return height;
    }

    public static void main(String[] args) {
        System.out.println(maxNodes(3) + " " + minHeight(1000) + " " + minHeight(1));
    }
}
"""}, "Fit", "15 9 0",
         tests={"CheckFit.java": """public class CheckFit {
    public static void main(String[] args) {
        System.out.println(Fit.maxNodes(0) + " " + Fit.minHeight(15) + " " + Fit.minHeight(16) + " " + Fit.minHeight(1000000));
    }
}
"""}, tests_run="CheckFit", tests_output="1 3 4 19"),
]

BSTS = [
    given(task("w-bst-minmax", "Smallest and largest",
         "Write `Extremes` with `public static int min(TreeNode root)` and `public static int max(TreeNode root)` for a non-empty BST, using loops: the smallest value is as far left as you can go, the largest as far right. `main` builds `BST.build(8, 3, 10, 1, 6, 14, 4, 7, 13)` and prints both. " + B_NOTE,
         {"Extremes.java": """public class Extremes {
    public static int min(TreeNode root) {
        TreeNode current = root;
        while (current.getLeft() != null) {
            current = current.getLeft();
        }
        return current.getData();
    }

    public static int max(TreeNode root) {
        TreeNode current = root;
        while (current.getRight() != null) {
            current = current.getRight();
        }
        return current.getData();
    }

    public static void main(String[] args) {
        TreeNode root = BST.build(8, 3, 10, 1, 6, 14, 4, 7, 13);
        System.out.println(min(root) + " " + max(root));
    }
}
"""}, "Extremes", "1 14",
         tests={"CheckExtremes.java": """public class CheckExtremes {
    public static void main(String[] args) {
        System.out.println(Extremes.min(new TreeNode(5)) + " " + Extremes.max(BST.build(5, 9, 7)));
    }
}
"""}, tests_run="CheckExtremes", tests_output="5 9"), BST_FILES),

    given(task("w-bst-count", "Count the comparisons",
         "Write `Steps` with `public static int comparisons(TreeNode root, int target)`: search the BST with a loop and return how many nodes the search visits (whether or not it finds the target). `main` prints it for target 13 in `BST.build(8, 3, 10, 1, 6, 14, 4, 7, 13)` and in `BST.build(1, 3, 4, 6, 7, 8, 10, 13, 14)` (the same values, sorted). " + B_NOTE,
         {"Steps.java": """public class Steps {
    public static int comparisons(TreeNode root, int target) {
        int visited = 0;
        TreeNode current = root;
        while (current != null) {
            visited++;
            if (target == current.getData()) {
                return visited;
            }
            if (target < current.getData()) {
                current = current.getLeft();
            } else {
                current = current.getRight();
            }
        }
        return visited;
    }

    public static void main(String[] args) {
        System.out.println(comparisons(BST.build(8, 3, 10, 1, 6, 14, 4, 7, 13), 13));
        System.out.println(comparisons(BST.build(1, 3, 4, 6, 7, 8, 10, 13, 14), 13));
    }
}
"""}, "Steps", "4\n8",
         tests={"CheckSteps.java": """public class CheckSteps {
    public static void main(String[] args) {
        System.out.println(Steps.comparisons(null, 1) + " " + Steps.comparisons(BST.build(5, 2), 3));
    }
}
"""}, tests_run="CheckSteps", tests_output="0 2"), BST_FILES),
]

TASKS = {"tvl-compare": COMPARE, "tvl-bst": BSTS}
