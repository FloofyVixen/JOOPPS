"""Write-it-yourself tasks for unit 27, Huffman codes. Compiled and run by build.py."""
from tasks_classes import task
from tasks_stacks import given
from ds_code import HUFF_NODE, HUFF_FILES

N_NOTE = "`HuffNode` from the lessons is already in the editor."
H_NOTE = "`HuffNode` and `Huffman` (with `count`, `build`, `shape`, `printCodes` and `decode`) are already in the editor."

HAND_TREE = """        // a = 0, b = 10, c = 11
        HuffNode root = new HuffNode(new HuffNode('a', 3), new HuffNode(new HuffNode('b', 1), new HuffNode('c', 1)));
"""

DECODER_START = """public class Decoder {
    public static String decode(HuffNode root, String bits) {
        String result = "";
        // walk the tree here
        return result;
    }

    public static void main(String[] args) {
""" + HAND_TREE + """        System.out.println(decode(root, "0101100"));
    }
}
"""

IDEA = [
    given(task("w-huff-decode", "Decode bits",
         "`Decoder` is in the editor with its `main` already written: it builds the code tree for a = 0, b = 10, c = 11 by hand and decodes `0101100`. Write the body of `decode(HuffNode root, String bits)`: start at the root; for each bit go left on `'0'` and right on `'1'`; whenever you reach a leaf, add its symbol to the result and go back to the root. " + N_NOTE,
         {"Decoder.java": """public class Decoder {
    public static String decode(HuffNode root, String bits) {
        String result = "";
        HuffNode current = root;
        for (int i = 0; i < bits.length(); i++) {
            if (bits.charAt(i) == '0') {
                current = current.getLeft();
            } else {
                current = current.getRight();
            }
            if (current.isLeaf()) {
                result += current.getSymbol();
                current = root;
            }
        }
        return result;
    }

    public static void main(String[] args) {
""" + HAND_TREE + """        System.out.println(decode(root, "0101100"));
    }
}
"""}, "Decoder", "abcaa",
         tests={"CheckDecoder.java": """public class CheckDecoder {
    public static void main(String[] args) {
        HuffNode root = new HuffNode(new HuffNode('x', 1), new HuffNode('y', 1));
        System.out.println("[" + Decoder.decode(root, "") + "] " + Decoder.decode(root, "1101"));
    }
}
"""}, tests_run="CheckDecoder", tests_output="[] yyxy"), {"HuffNode.java": HUFF_NODE, "Decoder.java": DECODER_START}),

    task("w-huff-prefixfree", "Check the prefix rule",
         "Write `Prefix` with `public static boolean isPrefixFree(String[] codes)`: `false` if any code is the start of a **different** code (use `startsWith`, and skip comparing a code with itself), otherwise `true`. Compare every pair, O(n²). `main` prints it for `{\"0\", \"10\", \"11\"}` and `{\"0\", \"01\", \"11\"}`.",
         {"Prefix.java": """public class Prefix {
    public static boolean isPrefixFree(String[] codes) {
        for (int i = 0; i < codes.length; i++) {
            for (int j = 0; j < codes.length; j++) {
                if (i != j && codes[j].startsWith(codes[i])) {
                    return false;
                }
            }
        }
        return true;
    }

    public static void main(String[] args) {
        System.out.println(isPrefixFree(new String[] {"0", "10", "11"}));
        System.out.println(isPrefixFree(new String[] {"0", "01", "11"}));
    }
}
"""}, "Prefix", "true\nfalse",
         tests={"CheckPrefix.java": """public class CheckPrefix {
    public static void main(String[] args) {
        System.out.println(Prefix.isPrefixFree(new String[] {"110", "11"}) + " " + Prefix.isPrefixFree(new String[] {"1"}));
    }
}
"""}, tests_run="CheckPrefix", tests_output="false true",
         hints=["Check both directions: in the test, the longer code comes first."]),
]

BUILD = [
    task("w-huff-count", "Count the characters",
         "Write `Freq` with `public static int[] count(String text)`, which returns an `int[128]` where `counts[c]` is how many times character `c` appears (a `char` can be used directly as an array index). `main` counts `hello world` and, for each character that appears, in character order, prints the character in single quotes, a space, and its count. The space character comes first, as `' ' 1`.",
         {"Freq.java": """public class Freq {
    public static int[] count(String text) {
        int[] counts = new int[128];
        for (int i = 0; i < text.length(); i++) {
            counts[text.charAt(i)]++;
        }
        return counts;
    }

    public static void main(String[] args) {
        int[] counts = count("hello world");
        for (char c = 0; c < 128; c++) {
            if (counts[c] > 0) {
                System.out.println("'" + c + "' " + counts[c]);
            }
        }
    }
}
"""}, "Freq", "' ' 1\n'd' 1\n'e' 1\n'h' 1\n'l' 3\n'o' 2\n'r' 1\n'w' 1",
         tests={"CheckFreq.java": """public class CheckFreq {
    public static void main(String[] args) {
        int[] c = Freq.count("aAa");
        System.out.println(c['a'] + " " + c['A'] + " " + Freq.count("").length);
    }
}
"""}, tests_run="CheckFreq", tests_output="2 1 128"),

    given(task("w-huff-build", "Build the tree",
         "Write `Builder` with `public static HuffNode build(int[] counts)`: make a leaf `new HuffNode(c, counts[c])` for every character with a non-zero count (loop `c` from 0 to 127), put them all in a `PriorityQueue<HuffNode>`, then repeatedly poll two trees and add back `new HuffNode(first, second)` until one is left; return it. `main` builds the tree for the counts of `abracadabra` (count them yourself in `main`) and prints the root's weight and whether the root's left child is a leaf holding `a`. " + N_NOTE,
         {"Builder.java": """import java.util.PriorityQueue;

public class Builder {
    public static HuffNode build(int[] counts) {
        PriorityQueue<HuffNode> pq = new PriorityQueue<>();
        for (char c = 0; c < 128; c++) {
            if (counts[c] > 0) {
                pq.add(new HuffNode(c, counts[c]));
            }
        }
        while (pq.size() > 1) {
            HuffNode first = pq.poll();
            HuffNode second = pq.poll();
            pq.add(new HuffNode(first, second));
        }
        return pq.poll();
    }

    public static void main(String[] args) {
        int[] counts = new int[128];
        String text = "abracadabra";
        for (int i = 0; i < text.length(); i++) {
            counts[text.charAt(i)]++;
        }
        HuffNode root = build(counts);
        HuffNode left = root.getLeft();
        System.out.println(root.getWeight() + " " + (left.isLeaf() && left.getSymbol() == 'a'));
    }
}
"""}, "Builder", "11 true",
         tests={"CheckBuilder.java": """public class CheckBuilder {
    public static void main(String[] args) {
        int[] counts = new int[128];
        counts['z'] = 9;
        HuffNode one = Builder.build(counts);
        System.out.println(one.isLeaf() + " " + one.getSymbol() + " " + one.getWeight());
    }
}
"""}, tests_run="CheckBuilder", tests_output="true z 9",
         checks=[{"pattern": r"PriorityQueue<HuffNode>", "message": "Use a `PriorityQueue<HuffNode>`."}]), {"HuffNode.java": HUFF_NODE}),

    given(task("w-huff-bits", "Total encoded length",
         "Write `Length` with a recursive `public static int bits(HuffNode node, int depth)`: at a leaf, its weight times its depth (its code length); otherwise the sum for both children at `depth + 1`. `main` prints `bits(Huffman.build(text), 0)` for `abracadabra` and `mississippi`. " + H_NOTE,
         {"Length.java": """public class Length {
    public static int bits(HuffNode node, int depth) {
        if (node.isLeaf()) {
            return node.getWeight() * depth;
        }
        return bits(node.getLeft(), depth + 1) + bits(node.getRight(), depth + 1);
    }

    public static void main(String[] args) {
        System.out.println(bits(Huffman.build("abracadabra"), 0));
        System.out.println(bits(Huffman.build("mississippi"), 0));
    }
}
"""}, "Length", "23\n21"), HUFF_FILES),
]

TASKS = {"huff-idea": IDEA, "huff-build": BUILD}
