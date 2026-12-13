"""Write-it-yourself tasks for unit 24, tree operations. Compiled and run by build.py."""
from tasks_classes import task
from tasks_stacks import given
from ds_code import SAMPLE_FILES, GTREE_FILES, TREE_FILES

S_NOTE = "`TreeNode`, `TreeShow` and `Sample` (whose `build()` returns the example tree rooted at 8) are already in the editor."
G_NOTE = "`GTreeNode` and `GShow` are already in the editor."

TRAV = [
    given(task("w-trav-prelist", "Preorder into a list",
         "Write `Pre` with `public static ArrayList<Integer> preorder(TreeNode root)`, returning the preorder traversal as a list. Use a private recursive helper `preorder(TreeNode node, ArrayList<Integer> out)` that adds to the one list as it goes. `main` prints the list for the example tree. " + S_NOTE,
         {"Pre.java": """import java.util.ArrayList;

public class Pre {
    public static ArrayList<Integer> preorder(TreeNode root) {
        ArrayList<Integer> out = new ArrayList<>();
        preorder(root, out);
        return out;
    }

    private static void preorder(TreeNode node, ArrayList<Integer> out) {
        if (node == null) {
            return;
        }
        out.add(node.getData());
        preorder(node.getLeft(), out);
        preorder(node.getRight(), out);
    }

    public static void main(String[] args) {
        System.out.println(preorder(Sample.build()));
    }
}
"""}, "Pre", "[8, 3, 1, 6, 4, 7, 10, 14, 13]",
         tests={"CheckPre.java": """public class CheckPre {
    public static void main(String[] args) {
        TreeNode t = new TreeNode(2);
        t.setRight(new TreeNode(9));
        System.out.println(Pre.preorder(null) + " " + Pre.preorder(t));
    }
}
"""}, tests_run="CheckPre", tests_output="[] [2, 9]"), SAMPLE_FILES),

    given(task("w-trav-postlist", "Postorder into a list",
         "Write `Post` with `public static ArrayList<Integer> postorder(TreeNode root)`, the same way as preorder but adding each node **after** its two subtrees. `main` prints the list for the example tree. " + S_NOTE,
         {"Post.java": """import java.util.ArrayList;

public class Post {
    public static ArrayList<Integer> postorder(TreeNode root) {
        ArrayList<Integer> out = new ArrayList<>();
        postorder(root, out);
        return out;
    }

    private static void postorder(TreeNode node, ArrayList<Integer> out) {
        if (node == null) {
            return;
        }
        postorder(node.getLeft(), out);
        postorder(node.getRight(), out);
        out.add(node.getData());
    }

    public static void main(String[] args) {
        System.out.println(postorder(Sample.build()));
    }
}
"""}, "Post", "[1, 4, 7, 6, 3, 13, 14, 10, 8]"), SAMPLE_FILES),

    given(task("w-trav-level", "Level order with a queue",
         "Write `Levels` with `public static ArrayList<Integer> levelOrder(TreeNode root)`, using a `Queue<TreeNode>`: remove a node, add its value to the list, then add its non-null children to the queue. `main` prints the list for the example tree. " + S_NOTE,
         {"Levels.java": """import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Queue;

public class Levels {
    public static ArrayList<Integer> levelOrder(TreeNode root) {
        ArrayList<Integer> out = new ArrayList<>();
        Queue<TreeNode> toVisit = new ArrayDeque<>();
        if (root != null) {
            toVisit.add(root);
        }
        while (!toVisit.isEmpty()) {
            TreeNode node = toVisit.remove();
            out.add(node.getData());
            if (node.getLeft() != null) {
                toVisit.add(node.getLeft());
            }
            if (node.getRight() != null) {
                toVisit.add(node.getRight());
            }
        }
        return out;
    }

    public static void main(String[] args) {
        System.out.println(levelOrder(Sample.build()));
    }
}
"""}, "Levels", "[8, 3, 10, 1, 6, 14, 4, 7, 13]",
         tests={"CheckLevels.java": """public class CheckLevels {
    public static void main(String[] args) {
        System.out.println(Levels.levelOrder(null));
    }
}
"""}, tests_run="CheckLevels", tests_output="[]",
         checks=[{"pattern": r"Queue<TreeNode>", "message": "Use a `Queue<TreeNode>`."}]), SAMPLE_FILES),
]

GENERAL = [
    given(task("w-gen-leaves", "Leaves of a general tree",
         "Write `GLeaves` with a recursive `public static int countLeaves(GTreeNode node)`: a node with no children is one leaf; otherwise add up its children's counts. `main` builds `a(b(c,d),e,f(g))` with `addChild` and prints the count. " + G_NOTE,
         {"GLeaves.java": """public class GLeaves {
    public static int countLeaves(GTreeNode node) {
        if (node.getChildren().isEmpty()) {
            return 1;
        }
        int total = 0;
        for (GTreeNode child : node.getChildren()) {
            total += countLeaves(child);
        }
        return total;
    }

    public static void main(String[] args) {
        GTreeNode a = new GTreeNode("a");
        GTreeNode b = a.addChild("b");
        b.addChild("c");
        b.addChild("d");
        a.addChild("e");
        a.addChild("f").addChild("g");
        System.out.println(countLeaves(a));
    }
}
"""}, "GLeaves", "4",
         tests={"CheckGLeaves.java": """public class CheckGLeaves {
    public static void main(String[] args) {
        System.out.println(GLeaves.countLeaves(new GTreeNode("solo")));
    }
}
"""}, tests_run="CheckGLeaves", tests_output="1"), GTREE_FILES),

    given(task("w-gen-find", "Find a node and add under it",
         "Write `Find` with a recursive `public static GTreeNode find(GTreeNode node, String name)`: the first node in preorder whose name `equals` `name`, or `null`. Check the node itself, then search each child's subtree, returning as soon as one finds it. `main` builds `home(docs(cv),pics)`, finds `docs`, adds `notes` under it, and prints `GShow.shape`; then prints whether `find` returns `null` for `music`. " + G_NOTE,
         {"Find.java": """public class Find {
    public static GTreeNode find(GTreeNode node, String name) {
        if (node.getName().equals(name)) {
            return node;
        }
        for (GTreeNode child : node.getChildren()) {
            GTreeNode found = find(child, name);
            if (found != null) {
                return found;
            }
        }
        return null;
    }

    public static void main(String[] args) {
        GTreeNode home = new GTreeNode("home");
        home.addChild("docs").addChild("cv");
        home.addChild("pics");
        find(home, "docs").addChild("notes");
        System.out.println(GShow.shape(home));
        System.out.println(find(home, "music") == null);
    }
}
"""}, "Find", "home(docs(cv,notes),pics)\ntrue",
         hints=["Don't return the result of the first child's search straight away: if it's `null`, the other children still need searching."]), GTREE_FILES),
]

BAL = [
    given(task("w-bal-check", "Is it balanced?",
         "Write `Balanced` with `public static int height(TreeNode node)` (edges; empty is -1) and `public static boolean isBalanced(TreeNode node)`: at every node, the two subtrees' heights differ by at most 1. `main` prints `isBalanced` for the example tree, then for the example tree after removing 8's left subtree (`root.setLeft(null)`). " + S_NOTE,
         {"Balanced.java": """public class Balanced {
    public static int height(TreeNode node) {
        if (node == null) {
            return -1;
        }
        return 1 + Math.max(height(node.getLeft()), height(node.getRight()));
    }

    public static boolean isBalanced(TreeNode node) {
        if (node == null) {
            return true;
        }
        int difference = Math.abs(height(node.getLeft()) - height(node.getRight()));
        return difference <= 1 && isBalanced(node.getLeft()) && isBalanced(node.getRight());
    }

    public static void main(String[] args) {
        TreeNode root = Sample.build();
        System.out.println(isBalanced(root));
        root.setLeft(null);
        System.out.println(isBalanced(root));
    }
}
"""}, "Balanced", "false\nfalse",
         tests={"CheckBalanced.java": """public class CheckBalanced {
    public static void main(String[] args) {
        TreeNode t = new TreeNode(2);
        t.setLeft(new TreeNode(1));
        t.setRight(new TreeNode(3));
        System.out.println(Balanced.isBalanced(t) + " " + Balanced.isBalanced(null));
        t.getLeft().setLeft(new TreeNode(0));
        System.out.println(Balanced.isBalanced(t));
        t.getLeft().getLeft().setLeft(new TreeNode(-1));
        System.out.println(Balanced.isBalanced(t));
    }
}
"""}, tests_run="CheckBalanced", tests_output="true true\ntrue\nfalse",
         hints=["The example tree is unbalanced at 10: its left subtree is empty (−1) and its right has height 1."]), SAMPLE_FILES),

    given(task("w-bal-rebuild", "Rebuild a lopsided tree",
         "Write `Rebuild` with `public static TreeNode rebuild(TreeNode root)` for a binary search tree: collect its values with an inorder traversal into an `ArrayList<Integer>` (they come out sorted), then build a new balanced tree from the list, middle first, with a recursive helper `build(ArrayList<Integer> values, int low, int high)`. `main` builds the chain `1(,2(,3(,4(,5))))` by hand and prints `TreeShow.shape(rebuild(root))`. `TreeNode` and `TreeShow` are already in the editor.",
         {"Rebuild.java": """import java.util.ArrayList;

public class Rebuild {
    private static void inorder(TreeNode node, ArrayList<Integer> out) {
        if (node == null) {
            return;
        }
        inorder(node.getLeft(), out);
        out.add(node.getData());
        inorder(node.getRight(), out);
    }

    private static TreeNode build(ArrayList<Integer> values, int low, int high) {
        if (low > high) {
            return null;
        }
        int mid = (low + high) / 2;
        TreeNode node = new TreeNode(values.get(mid));
        node.setLeft(build(values, low, mid - 1));
        node.setRight(build(values, mid + 1, high));
        return node;
    }

    public static TreeNode rebuild(TreeNode root) {
        ArrayList<Integer> values = new ArrayList<>();
        inorder(root, values);
        return build(values, 0, values.size() - 1);
    }

    public static void main(String[] args) {
        TreeNode root = new TreeNode(1);
        TreeNode current = root;
        for (int v = 2; v <= 5; v++) {
            current.setRight(new TreeNode(v));
            current = current.getRight();
        }
        System.out.println(TreeShow.shape(rebuild(root)));
    }
}
"""}, "Rebuild", "3(1(,2),4(,5))",
         tests={"CheckRebuild.java": """public class CheckRebuild {
    public static void main(String[] args) {
        System.out.println(TreeShow.shape(Rebuild.rebuild(null)) + " " + TreeShow.shape(Rebuild.rebuild(new TreeNode(7))));
    }
}
"""}, tests_run="CheckRebuild", tests_output="empty 7"), TREE_FILES),
]

TASKS = {"tops-traversals": TRAV, "tops-general": GENERAL, "tops-balance": BAL}
