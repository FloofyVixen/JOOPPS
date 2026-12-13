"""Write-it-yourself tasks for unit 22, Introduction to Trees. Compiled and run by build.py."""
from tasks_classes import task
from tasks_stacks import given
from ds_code import TREE_FILES, SAMPLE_FILES, NODE

T_NOTE = "`TreeNode` and `TreeShow` are already in the editor."
S_NOTE = "`TreeNode`, `TreeShow` and `Sample` (whose `build()` returns the example tree, rooted at 8) are already in the editor."

TERMS = [
    given(task("w-tree-kids", "Count a node's children",
         "Write `Kids` with `public static int countChildren(TreeNode<Integer> node)` (0, 1 or 2) and `public static boolean isLeaf(TreeNode<Integer> node)`. `main` prints `countChildren` and `isLeaf` for the example tree's nodes 8, 10 and 13 (reach them from `Sample.build()` with `getLeft()`/`getRight()`), one node per line. " + S_NOTE,
         {"Kids.java": """public class Kids {
    public static int countChildren(TreeNode<Integer> node) {
        int count = 0;
        if (node.getLeft() != null) {
            count++;
        }
        if (node.getRight() != null) {
            count++;
        }
        return count;
    }

    public static boolean isLeaf(TreeNode<Integer> node) {
        return countChildren(node) == 0;
    }

    public static void main(String[] args) {
        TreeNode<Integer> root = Sample.build();
        TreeNode<Integer> ten = root.getRight();
        TreeNode<Integer> thirteen = ten.getRight().getLeft();
        System.out.println(countChildren(root) + " " + isLeaf(root));
        System.out.println(countChildren(ten) + " " + isLeaf(ten));
        System.out.println(countChildren(thirteen) + " " + isLeaf(thirteen));
    }
}
"""}, "Kids", "2 false\n1 false\n0 true",
         tests={"CheckKids.java": """public class CheckKids {
    public static void main(String[] args) {
        TreeNode<Integer> n = new TreeNode<>(1);
        n.setRight(new TreeNode<>(2));
        System.out.println(Kids.countChildren(n) + " " + Kids.isLeaf(n.getRight()));
    }
}
"""}, tests_run="CheckKids", tests_output="1 true"), SAMPLE_FILES),

    given(task("w-tree-grandkids", "Count grandchildren",
         "Write `Grand` with `public static int grandchildren(TreeNode<Integer> node)`: how many children its children have in total (no recursion needed: check each child, then each of that child's children, minding `null`s). `main` prints it for the example tree's root (8) and for the node 3. " + S_NOTE,
         {"Grand.java": """public class Grand {
    public static int childCount(TreeNode<Integer> node) {
        if (node == null) {
            return 0;
        }
        int count = 0;
        if (node.getLeft() != null) {
            count++;
        }
        if (node.getRight() != null) {
            count++;
        }
        return count;
    }

    public static int grandchildren(TreeNode<Integer> node) {
        return childCount(node.getLeft()) + childCount(node.getRight());
    }

    public static void main(String[] args) {
        TreeNode<Integer> root = Sample.build();
        System.out.println(grandchildren(root));
        System.out.println(grandchildren(root.getLeft()));
    }
}
"""}, "Grand", "3\n2",
         tests={"CheckGrand.java": """public class CheckGrand {
    public static void main(String[] args) {
        System.out.println(Grand.grandchildren(new TreeNode<>(1)));
    }
}
"""}, tests_run="CheckGrand", tests_output="0",
         hints=["8's children are 3 and 10; 3 has two children and 10 has one."]), SAMPLE_FILES),
]

NODES = [
    given(task("w-tree-byhand", "Build a balanced tree",
         "Write `Seven`, whose `main` builds the tree `4(2(1,3),6(5,7))` (root 4; 2 and 6 below it; then 1, 3, 5 and 7) with `new`, `setLeft` and `setRight`, and prints `TreeShow.shape(root)`. " + T_NOTE,
         {"Seven.java": """public class Seven {
    public static void main(String[] args) {
        TreeNode<Integer> root = new TreeNode<>(4);
        TreeNode<Integer> two = new TreeNode<>(2);
        TreeNode<Integer> six = new TreeNode<>(6);
        root.setLeft(two);
        root.setRight(six);
        two.setLeft(new TreeNode<>(1));
        two.setRight(new TreeNode<>(3));
        six.setLeft(new TreeNode<>(5));
        six.setRight(new TreeNode<>(7));
        System.out.println(TreeShow.shape(root));
    }
}
"""}, "Seven", "4(2(1,3),6(5,7))"), TREE_FILES),

    task("w-tree-generic", "Write TreeNode from scratch",
         "Write the generic `TreeNode<T>` class yourself, as you might on the exam: a private `element`, `left` and `right`; a constructor taking the element; and `getElement`, `setElement`, `getLeft`, `setLeft`, `getRight` and `setRight`. Then write `Org`, whose `main` builds a small org chart of strings: `CEO` at the root, `CTO` as its left child and `CFO` as its right, and `Dev` as the `CTO`'s left child. It prints the root's element, then the root's two children, then the `CTO`'s left child, each on its own line.",
         {"TreeNode.java": TREE_FILES["TreeNode.java"], "Org.java": """public class Org {
    public static void main(String[] args) {
        TreeNode<String> root = new TreeNode<>("CEO");
        root.setLeft(new TreeNode<>("CTO"));
        root.setRight(new TreeNode<>("CFO"));
        root.getLeft().setLeft(new TreeNode<>("Dev"));
        System.out.println(root.getElement());
        System.out.println(root.getLeft().getElement() + " " + root.getRight().getElement());
        System.out.println(root.getLeft().getLeft().getElement());
    }
}
"""}, "Org", "CEO\nCTO CFO\nDev",
         tests={"CheckNode.java": """public class CheckNode {
    public static void main(String[] args) {
        TreeNode<Integer> n = new TreeNode<>(4);
        n.setElement(5);
        n.setRight(new TreeNode<>(9));
        System.out.println(n.getElement() + " " + (n.getLeft() == null) + " " + n.getRight().getElement());
    }
}
"""}, tests_run="CheckNode", tests_output="5 true 9",
         checks=[{"pattern": r"class\s+TreeNode<T>", "file": "TreeNode.java", "message": "`TreeNode` is generic: `class TreeNode<T>`."}]),
]

REC = [
    given(task("w-rec-listmax", "Largest value, recursively",
         "Write `ListMax` with a **recursive** `public static int max(Node head)` for a non-empty list: if `head` is the last node, its data is the answer; otherwise it's the larger of `head`'s data and `max(head.getNext())`. No loops. `main` builds 3 → 9 → 4 and prints `max`. `Node` is already in the editor.",
         {"ListMax.java": """public class ListMax {
    public static int max(Node head) {
        if (head.getNext() == null) {
            return head.getData();
        }
        return Math.max(head.getData(), max(head.getNext()));
    }

    public static void main(String[] args) {
        Node head = new Node(3);
        head.setNext(new Node(9));
        head.getNext().setNext(new Node(4));
        System.out.println(max(head));
    }
}
"""}, "ListMax", "9",
         tests={"CheckListMax.java": """public class CheckListMax {
    public static void main(String[] args) {
        Node a = new Node(-5);
        System.out.println(ListMax.max(a));
        a.setNext(new Node(-2));
        System.out.println(ListMax.max(a));
    }
}
"""}, tests_run="CheckListMax", tests_output="-5\n-2",
         checks=[{"pattern": r"^(?![\s\S]*\b(for|while)\b)", "file": "ListMax.java", "message": "Use recursion, not a loop."}]), {"Node.java": NODE}),

    given(task("w-rec-greater", "Count values above a limit",
         "Write `Above` with a recursive `public static int countGreater(TreeNode<Integer> node, int limit)`: how many nodes in the tree hold a value greater than `limit`. `main` prints it for the example tree with limits 6 and 100. " + S_NOTE,
         {"Above.java": """public class Above {
    public static int countGreater(TreeNode<Integer> node, int limit) {
        if (node == null) {
            return 0;
        }
        int here = 0;
        if (node.getElement() > limit) {
            here = 1;
        }
        return here + countGreater(node.getLeft(), limit) + countGreater(node.getRight(), limit);
    }

    public static void main(String[] args) {
        TreeNode<Integer> root = Sample.build();
        System.out.println(countGreater(root, 6));
        System.out.println(countGreater(root, 100));
    }
}
"""}, "Above", "5\n0",
         tests={"CheckAbove.java": """public class CheckAbove {
    public static void main(String[] args) {
        System.out.println(Above.countGreater(null, 0) + " " + Above.countGreater(new TreeNode<>(1), 0));
    }
}
"""}, tests_run="CheckAbove", tests_output="0 1"), SAMPLE_FILES),

    given(task("w-rec-depth", "How deep is a value?",
         "Write `Depth` with a recursive `public static int depthOf(TreeNode<Integer> node, int target)`: the depth of the first node holding `target` (the root is depth 0), or -1 if it isn't in the tree. Check the node itself; otherwise search the left subtree, then the right; a result found below is one deeper than it is from the child. `main` prints `depthOf` 8, 6, 13 and 99 in the example tree, on one line. " + S_NOTE,
         {"Depth.java": """public class Depth {
    public static int depthOf(TreeNode<Integer> node, int target) {
        if (node == null) {
            return -1;
        }
        if (node.getElement() == target) {
            return 0;
        }
        int left = depthOf(node.getLeft(), target);
        if (left != -1) {
            return left + 1;
        }
        int right = depthOf(node.getRight(), target);
        if (right != -1) {
            return right + 1;
        }
        return -1;
    }

    public static void main(String[] args) {
        TreeNode<Integer> root = Sample.build();
        System.out.println(depthOf(root, 8) + " " + depthOf(root, 6) + " " + depthOf(root, 13) + " " + depthOf(root, 99));
    }
}
"""}, "Depth", "0 2 3 -1",
         hints=["Don't add 1 to -1: check whether the child's search found the target before adding."]), SAMPLE_FILES),
]

TASKS = {"tree-terms": TERMS, "tree-node": NODES, "tree-recursion": REC}
