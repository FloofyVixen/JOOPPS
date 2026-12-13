from sources import ALGS4_24, OPENDSA_HEAPS, QUEUE_TUT
from wshelp import step, guided, workshop, task
from tasks_stacks import given
from ds_code import TREE_NODE, TREE_FILES

V1 = """public class Viewer {
    public static void describe(int[] heap, int i) {
        String line = heap[i] + " at " + i + ":";
        int left = 2 * i + 1;
        int right = 2 * i + 2;
        if (left < heap.length) {
            line += " left " + heap[left];
        }
        if (right < heap.length) {
            line += " right " + heap[right];
        }
        if (left >= heap.length) {
            line += " leaf";
        }
        System.out.println(line);
    }

    public static void main(String[] args) {
        int[] heap = {88, 72, 60, 41, 70, 13, 5, 30};
        describe(heap, 0);
        describe(heap, 3);
        describe(heap, 6);
    }
}
"""
V2 = V1.replace("""    public static void main""", """    public static String pathUp(int[] heap, int i) {
        String path = "" + heap[i];
        while (i > 0) {
            i = (i - 1) / 2;
            path += " " + heap[i];
        }
        return path;
    }

    public static void main""").replace("""        describe(heap, 6);""", """        describe(heap, 6);
        System.out.println(pathUp(heap, 7));""")
V3 = V2.replace("""    public static void main""", """    public static int depth(int i) {
        int d = 0;
        while (i > 0) {
            i = (i - 1) / 2;
            d++;
        }
        return d;
    }

    public static void main""").replace("""        System.out.println(pathUp(heap, 7));""", """        System.out.println(pathUp(heap, 7));
        System.out.println("height " + depth(heap.length - 1));""")

L1 = """public class LinkedHeap {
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
        TreeNode<Integer> good = new TreeNode<>(9);
        good.setLeft(new TreeNode<>(5));
        good.setRight(new TreeNode<>(8));
        good.getLeft().setLeft(new TreeNode<>(3));
        TreeNode<Integer> gap = new TreeNode<>(9);
        gap.setLeft(new TreeNode<>(5));
        gap.setRight(new TreeNode<>(8));
        gap.getRight().setLeft(new TreeNode<>(3));
        System.out.println(heapOrder(good) + " " + heapOrder(gap));
    }
}
"""
L2 = "import java.util.ArrayDeque;\nimport java.util.Queue;\n\n" + L1.replace("""    public static void main""", """    // Level order: once an empty slot has been seen, no more nodes may follow.
    public static boolean isComplete(TreeNode<Integer> root) {
        Queue<TreeNode<Integer>> toVisit = new ArrayDeque<>();
        toVisit.add(root);
        boolean seenGap = false;
        while (!toVisit.isEmpty()) {
            TreeNode<Integer> node = toVisit.remove();
            // Look at the left slot, then the right slot.
            for (int side = 0; side < 2; side++) {
                TreeNode<Integer> kid = (side == 0) ? node.getLeft() : node.getRight();
                if (kid == null) {
                    seenGap = true;
                } else {
                    if (seenGap) {
                        return false;
                    }
                    toVisit.add(kid);
                }
            }
        }
        return true;
    }

    public static void main""").replace("""        System.out.println(heapOrder(good) + " " + heapOrder(gap));""", """        System.out.println(heapOrder(good) + " " + heapOrder(gap));
        System.out.println(isComplete(good) + " " + isComplete(gap));""")
L3 = L2.replace("""    public static void main""", """    public static boolean isHeap(TreeNode<Integer> root) {
        return root == null || (heapOrder(root) && isComplete(root));
    }

    public static void main""").replace("""        System.out.println(isComplete(good) + " " + isComplete(gap));""", """        System.out.println(isComplete(good) + " " + isComplete(gap));
        System.out.println(isHeap(good) + " " + isHeap(gap) + " " + isHeap(null));""")

LESSON = workshop(
    "ws-heaps", "Workshop: heap structure",
    "Explore a heap stored in an array with the index formulas, then check whether a linked tree is a heap by testing both rules.",
    ["Move between a heap's array and its tree with the index formulas",
     "Check heap order recursively and completeness with a queue",
     "Explain why a heap's height is about log₂ n"],
    guided("ws-u25-viewer", "A heap viewer", "Answer questions about a heap array using only arithmetic on indexes.", [
        step("Children", "In `Viewer`, write `describe(int[] heap, int i)`: print the value and index, then its left and right children if they exist, or `leaf` if it has none.",
             {"Viewer.java": V1}, "Viewer", "88 at 0: left 72 right 60\n41 at 3: left 30\n5 at 6: leaf"),
        step("Path to the root", "Write `pathUp(int[] heap, int i)`: the values from index `i` up to the root, following `(i - 1) / 2`. In a max heap these never decrease.",
             {"Viewer.java": V2}, "Viewer", "88 at 0: left 72 right 60\n41 at 3: left 30\n5 at 6: leaf\n30 41 72 88"),
        step("Height", "Write `depth(int i)`, counting the steps up to the root. The last index is always on the deepest level, so its depth is the heap's height: about log₂ n.",
             {"Viewer.java": V3}, "Viewer", "88 at 0: left 72 right 60\n41 at 3: left 30\n5 at 6: leaf\n30 41 72 88\nheight 3",
             hint="8 values: indexes 0 (depth 0), 1–2 (depth 1), 3–6 (depth 2), 7 (depth 3)."),
    ]),
    guided("ws-u25-isheap", "Is this linked tree a heap?", "Check both requirements separately, then together. Create `TreeNode` too.", [
        step("Heap order", "Write a recursive `heapOrder(TreeNode<Integer>)`. Test it on two trees that both satisfy heap order, one of which has a gap.",
             {"TreeNode.java": TREE_NODE, "LinkedHeap.java": L1}, "LinkedHeap", "true true"),
        step("Completeness", "Write `isComplete(TreeNode<Integer> root)` with a level-order walk: go through each node's left and then right child slot; after the first empty slot, any further node means the tree isn't complete.",
             {"TreeNode.java": TREE_NODE, "LinkedHeap.java": L2}, "LinkedHeap", "true true\ntrue false"),
        step("Both rules", "Write `isHeap`: an empty tree counts as a heap; otherwise both checks must pass.",
             {"TreeNode.java": TREE_NODE, "LinkedHeap.java": L3}, "LinkedHeap", "true true\ntrue false\ntrue false true"),
    ]),
    task("ws-u25-level", "One level of a heap",
         "Level `k` of a heap array holds indexes 2<sup>k</sup> − 1 up to 2<sup>k+1</sup> − 2 (or the end of the array). Write `HeapLevel` with `public static String level(int[] heap, int k)`: the values on that level separated by spaces, or an empty string if the level doesn't exist. Compute 2<sup>k</sup> with a loop. `main` prints levels 0 to 3 of `{88, 72, 60, 41, 70, 13, 5, 30}`, each in brackets.",
         {"HeapLevel.java": """public class HeapLevel {
    public static String level(int[] heap, int k) {
        int first = 1;
        for (int i = 0; i < k; i++) {
            first *= 2;
        }
        first = first - 1;
        String result = "";
        for (int i = first; i < heap.length && i <= 2 * first; i++) {
            result += heap[i] + " ";
        }
        return result.trim();
    }

    public static void main(String[] args) {
        int[] heap = {88, 72, 60, 41, 70, 13, 5, 30};
        for (int k = 0; k <= 3; k++) {
            System.out.println("[" + level(heap, k) + "]");
        }
    }
}
"""}, "HeapLevel", "[88]\n[72 60]\n[41 70 13 5]\n[30]",
         tests={"CheckLevel.java": """public class CheckLevel {
    public static void main(String[] args) {
        System.out.println("[" + HeapLevel.level(new int[] {1, 2}, 2) + "]");
    }
}
"""}, tests_run="CheckLevel", tests_output="[]",
         hints=["The last index on level k is 2<sup>k+1</sup> − 2, which is twice the first index."]),
    task("ws-u25-biggerchild", "The bigger child",
         "Removing from a heap (next unit) needs a node's **larger** child. Write `Bigger` with `public static int biggerChild(int[] heap, int size, int i)`: the index of `i`'s larger child, or -1 if it has none. Only the first `size` slots count. If only the left child exists, it's the answer. `main` prints it for indexes 0, 3 and 4 of `{88, 72, 60, 41, 70, 13, 5, 30}` with size 8.",
         {"Bigger.java": """public class Bigger {
    public static int biggerChild(int[] heap, int size, int i) {
        int left = 2 * i + 1;
        int right = 2 * i + 2;
        if (left >= size) {
            return -1;
        }
        if (right < size && heap[right] > heap[left]) {
            return right;
        }
        return left;
    }

    public static void main(String[] args) {
        int[] heap = {88, 72, 60, 41, 70, 13, 5, 30};
        System.out.println(biggerChild(heap, 8, 0) + " " + biggerChild(heap, 8, 3) + " " + biggerChild(heap, 8, 4));
    }
}
"""}, "Bigger", "1 7 -1",
         tests={"CheckBigger.java": """public class CheckBigger {
    public static void main(String[] args) {
        int[] h = {9, 4, 7, 1, 2};
        System.out.println(Bigger.biggerChild(h, 5, 0) + " " + Bigger.biggerChild(h, 3, 0) + " " + Bigger.biggerChild(h, 2, 0));
    }
}
"""}, tests_run="CheckBigger", tests_output="2 2 1"),
    [ALGS4_24, OPENDSA_HEAPS, QUEUE_TUT],
)
