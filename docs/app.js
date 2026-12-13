(function () {
  "use strict";

  var C = window.COURSE;
  var main = document.getElementById("main");
  var sidebar = document.getElementById("sidebar");

  // ---------- small helpers ----------
  var store = {
    get: function (key, fallback) {
      try {
        var v = window.localStorage.getItem("jos:" + key);
        return v === null ? fallback : JSON.parse(v);
      } catch (e) { return fallback; }
    },
    set: function (key, value) {
      try { window.localStorage.setItem("jos:" + key, JSON.stringify(value)); } catch (e) { /* storage unavailable */ }
    }
  };

  function esc(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  function el(tag, attrs, html) {
    var node = document.createElement(tag);
    if (attrs) {
      Object.keys(attrs).forEach(function (k) {
        if (k === "class") node.className = attrs[k];
        else node.setAttribute(k, attrs[k]);
      });
    }
    if (html !== undefined) node.innerHTML = html;
    return node;
  }

  // Same rules as norm() in build.py: collapse spaces, ignore spaces next to symbols.
  function norm(s, exact) {
    s = String(s).trim();
    if (exact) return s;
    s = s.replace(/\s+/g, " ");
    s = s.replace(/ ?([^A-Za-z0-9_ ]) ?/g, "$1");
    return s;
  }

  var ORDER = [];
  C.sections.forEach(function (s) {
    (s.lessons || []).forEach(function (id) { if (C.lessons[id]) ORDER.push(id); });
  });

  function sectionOf(id) {
    for (var i = 0; i < C.sections.length; i++) {
      if ((C.sections[i].lessons || []).indexOf(id) !== -1) return C.sections[i];
    }
    return null;
  }

  // Lessons that were renamed keep their "finished" mark under the new id.
  var RENAMED = { "tops-traversals": "tree-traversals", "exceptions-review": "coll-exceptions" };
  function finished() {
    return store.get("finished", []).map(function (id) { return RENAMED[id] || id; });
  }

  // ---------- code rendering ----------
  function highlight(code) {
    if (window.Prism && window.Prism.languages && window.Prism.languages.java) {
      try { return window.Prism.highlight(code, window.Prism.languages.java, "java"); } catch (e) { /* fall back */ }
    }
    // Without Prism (for example, when the CDN is blocked), still set comments apart.
    return code.split("\n").map(function (line) {
      var inString = false;
      for (var i = 0; i < line.length - 1; i++) {
        var ch = line.charAt(i);
        if (ch === "\\" && inString) { i++; continue; }
        if (ch === '"') inString = !inString;
        if (!inString && ch === "/" && line.charAt(i + 1) === "/") {
          return esc(line.slice(0, i)) + '<span class="token comment">' + esc(line.slice(i)) + "</span>";
        }
      }
      return esc(line);
    }).join("\n");
  }

  function linesHtml(html) {
    var lines = html.replace(/\n$/, "").split("\n");
    return lines.map(function (line, i) {
      return '<span class="ln" data-n="' + (i + 1) + '">' + (line || " ") + "</span>";
    }).join("");
  }

  // Renders one .java file. With `blanks`, [[id]] markers become text inputs.
  function codeFile(name, src, blanks, exId) {
    var wrap = el("div", { "class": "codefile" });
    var bar = el("div", { "class": "filename" }, "<span>" + esc(name) + "</span>");
    wrap.appendChild(bar);
    var counter = 0;
    var prepared = src.replace(/\[\[(\w+)\]\]/g, function (_, id) { return "__BLANK_" + id + "__"; });
    var html = linesHtml(highlight(prepared));
    html = html.replace(/__BLANK_(\w+?)__/g, function (_, id) {
      counter += 1;
      var spec = blanks && blanks[id];
      var w = Math.max(4, (spec ? spec.width : 6) + 2);
      return '<input class="blank" type="text" data-blank="' + esc(id) + '" id="' + esc(exId + "-" + id) +
        '" style="width:' + w + 'ch" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Blank in ' +
        esc(name) + '">';
    });
    var pre = el("pre", null, "<code>" + html + "</code>");
    wrap.appendChild(pre);
    if (!blanks) {
      var copy = el("button", { "class": "btn quiet", type: "button" }, "Copy");
      copy.addEventListener("click", function () { copyText(src, copy); });
      bar.appendChild(copy);
    }
    return wrap;
  }

  function snippet(code) {
    var wrap = el("div", { "class": "codefile snippet" });
    wrap.appendChild(el("pre", null, "<code>" + highlight(code) + "</code>"));
    return wrap;
  }

  function copyText(text, button) {
    var original = button.textContent;
    function done(msg) {
      button.textContent = msg;
      setTimeout(function () { button.textContent = original; }, 1800);
    }
    try {
      navigator.clipboard.writeText(text).then(function () { done("Copied"); }, function () { done("Copy failed"); });
    } catch (e) { done("Copy failed"); }
  }

  function javacCommand(fileNames) {
    return "javac " + fileNames.slice().sort().join(" ");
  }

  // A terminal panel showing what javac and java really printed.
  function terminal(result, fileNames, label) {
    var parts = [];
    var title;
    if (result.kind === "compile") {
      title = label || "Compiler output";
      parts.push('<span class="cmd">' + esc(result.command || javacCommand(fileNames)) + "</span>");
      parts.push('<span class="err">' + esc(result.text) + "</span>");
    } else {
      title = label || (result.kind === "runtime" ? "Output: the program ended with an exception" : "Output");
      parts.push('<span class="cmd">' + esc(javacCommand(fileNames)) + "</span>");
      if (result.command) parts.push('<span class="cmd">' + esc(result.command) + "</span>");
      if (result.stdout) parts.push(esc(result.stdout));
      if (result.kind === "runtime") parts.push('<span class="err">' + esc(result.text) + "</span>");
      if (result.kind === "ok" && !result.stdout) parts.push('<span class="quiet">(no output)</span>');
    }
    var t = el("div", { "class": "terminal" });
    t.appendChild(el("div", { "class": "bar" }, esc(title)));
    t.appendChild(el("pre", null, parts.join("\n")));
    return t;
  }

  function terminalSteps(steps) {
    var t = el("div", { "class": "terminal" });
    t.appendChild(el("div", { "class": "bar" }, "Terminal"));
    var parts = [];
    steps.forEach(function (s) {
      parts.push('<span class="cmd">' + esc(s.command) + "</span>");
      if (s.output) parts.push(s.code === 0 ? esc(s.output) : '<span class="err">' + esc(s.output) + "</span>");
    });
    t.appendChild(el("pre", null, parts.join("\n")));
    return t;
  }

  function plainOutput(text, label) {
    var t = el("div", { "class": "terminal" });
    t.appendChild(el("div", { "class": "bar" }, esc(label)));
    t.appendChild(el("pre", null, esc(text)));
    return t;
  }

  function names(files) { return files.map(function (f) { return f[0]; }); }

  function rawTerminal(text, command, isErr) {
    var t = el("div", { "class": "terminal" });
    t.appendChild(el("div", { "class": "bar" }, "Compiler output"));
    t.appendChild(el("pre", null, '<span class="cmd">' + esc(command) + "</span>\n" +
      (isErr ? '<span class="err">' + esc(text) + "</span>" : esc(text))));
    return t;
  }

  window.CourseUtil = {
    esc: esc, el: el, store: store, plain: plainOutput, codeFile: codeFile,
    copyText: copyText, rawTerminal: rawTerminal
  };

  // ---------- blocks ----------
  function renderBlock(b) {
    var frag = document.createDocumentFragment();
    switch (b.type) {
      case "h": frag.appendChild(el("h2", null, b.html)); break;
      case "p": frag.appendChild(el("p", null, b.html)); break;
      case "list":
        var ul = el("ul");
        b.items.forEach(function (it) { ul.appendChild(el("li", null, it)); });
        frag.appendChild(ul);
        break;
      case "note":
        frag.appendChild(el("div", { "class": "note" }, "<strong>" + esc(b.label) + "</strong>" + b.html));
        break;
      case "snippet":
        frag.appendChild(snippet(b.code));
        if (b.caption) frag.appendChild(el("p", { "class": "caption" }, b.caption));
        break;
      case "terminal":
        frag.appendChild(terminalSteps(b.steps));
        if (b.caption) frag.appendChild(el("p", { "class": "caption" }, b.caption));
        break;
      case "code":
        var holder = frag;
        if (b.collapsed) {
          var det = el("details", { "class": "solution" });
          det.appendChild(el("summary", null, b.caption || "Show code"));
          frag.appendChild(det);
          holder = det;
        }
        b.files.forEach(function (f) { holder.appendChild(codeFile(f[0], f[1])); });
        if (b.caption && !b.collapsed) holder.appendChild(el("p", { "class": "caption" }, b.caption));
        if (b.showResult) holder.appendChild(terminal(b.result, names(b.files)));
        if (b.after) holder.appendChild(el("p", { "class": "after" }, b.after));
        break;
      case "blanks": frag.appendChild(blanksExercise(b)); break;
      case "predict": frag.appendChild(choiceExercise(b, "Predict the output")); break;
      case "error": frag.appendChild(choiceExercise(b, "Read the error")); break;
      case "quiz": frag.appendChild(choiceExercise(b, "Check your understanding")); break;
      case "write": frag.appendChild(window.WriteTask.render(b)); break;
      case "diagram":
        var fig = el("figure", { "class": "diagram-figure" });
        fig.appendChild(drawState(b.kind, b.state, b.label));
        if (b.caption) fig.appendChild(el("figcaption", { "class": "caption" }, b.caption));
        frag.appendChild(fig);
        break;
      case "trace": frag.appendChild(traceExercise(b)); break;
      case "match": frag.appendChild(matchExercise(b)); break;
      case "answer": frag.appendChild(answerExercise(b)); break;
    }
    return frag;
  }

  function exerciseShell(kind, title, promptHtml) {
    var box = el("section", { "class": "exercise" });
    box.appendChild(el("p", { "class": "kind" }, esc(kind)));
    if (title) box.appendChild(el("h3", null, esc(title)));
    if (promptHtml) box.appendChild(el("p", null, promptHtml));
    return box;
  }

  function blanksExercise(ex) {
    var box = exerciseShell("Fill in the blanks", ex.title, ex.prompt);
    ex.files.forEach(function (f) { box.appendChild(codeFile(f[0], f[1], ex.blanks, ex.id)); });
    var inputs = Array.prototype.slice.call(box.querySelectorAll("input.blank"));
    var saved = store.get("ex:" + ex.id, {});
    inputs.forEach(function (inp, i) {
      inp.setAttribute("aria-label", "Blank " + (i + 1) + " of " + inputs.length);
      if (saved[inp.dataset.blank] !== undefined) inp.value = saved[inp.dataset.blank];
      inp.addEventListener("input", function () {
        inp.classList.remove("is-right", "is-wrong");
        var vals = store.get("ex:" + ex.id, {});
        vals[inp.dataset.blank] = inp.value;
        store.set("ex:" + ex.id, vals);
      });
      inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); check(); } });
    });

    var actions = el("div", { "class": "actions" });
    var checkBtn = el("button", { "class": "btn primary", type: "button" }, "Check");
    var hintBtn = el("button", { "class": "btn", type: "button" }, "Hint");
    var answerBtn = el("button", { "class": "btn", type: "button" }, "Show answer");
    var copyBtn = el("button", { "class": "btn quiet", type: "button" }, "Copy my code");
    [checkBtn, hintBtn, answerBtn, copyBtn].forEach(function (b) { actions.appendChild(b); });
    box.appendChild(actions);
    var hintBox = el("div");
    box.appendChild(hintBox);
    var fb = el("div", { "class": "feedback", "aria-live": "polite" });
    box.appendChild(fb);

    function filledFiles(useSolution) {
      return ex.files.map(function (f) {
        var src = f[1].replace(/\[\[(\w+)\]\]/g, function (_, id) {
          if (useSolution) return ex.blanks[id].solution;
          var inp = box.querySelector('input[data-blank="' + id + '"]');
          return inp ? inp.value : "";
        });
        return [f[0], src];
      });
    }

    function firstProblem(states) {
      for (var i = 0; i < states.length; i++) if (states[i].state !== "right") return i;
      return -1;
    }

    function evaluate() {
      return inputs.map(function (inp, i) {
        var spec = ex.blanks[inp.dataset.blank];
        var n = norm(inp.value, spec.exact);
        if (spec.accept.indexOf(n) !== -1) return { i: i, inp: inp, state: "right" };
        for (var k = 0; k < spec.wrong.length; k++) {
          if (spec.wrong[k].answer === n) return { i: i, inp: inp, state: "known", wrong: spec.wrong[k] };
        }
        if (inp.value.trim() === "") return { i: i, inp: inp, state: "empty" };
        return { i: i, inp: inp, state: "unknown", spec: spec };
      });
    }

    function showSuccess(revealed) {
      fb.innerHTML = "";
      var b = el("div", { "class": "box ok" });
      b.appendChild(el("p", { "class": "verdict ok" }, revealed ? "Here is the answer." : "Correct."));
      b.appendChild(terminal(ex.result, names(ex.files)));
      if (ex.explain) b.appendChild(el("p", null, ex.explain));
      fb.appendChild(b);
    }

    function check() {
      hintBox.innerHTML = "";
      var states = evaluate();
      states.forEach(function (s) {
        s.inp.classList.remove("is-right", "is-wrong");
        s.inp.removeAttribute("aria-invalid");
        if (s.state === "right") s.inp.classList.add("is-right");
        else if (s.state !== "empty") { s.inp.classList.add("is-wrong"); s.inp.setAttribute("aria-invalid", "true"); }
      });
      var idx = firstProblem(states);
      if (idx === -1) { showSuccess(false); return; }
      var p = states[idx];
      var label = "Blank " + (p.i + 1);
      var rightCount = states.filter(function (s) { return s.state === "right"; }).length;
      fb.innerHTML = "";
      var b = el("div", { "class": "box bad" });
      b.appendChild(el("p", { "class": "verdict bad" }, rightCount + " of " + states.length + " blanks are right."));
      if (p.state === "empty") {
        b.appendChild(el("p", null, label + " is empty. Fill it in, then check again."));
      } else if (p.state === "known") {
        var r = p.wrong.result;
        var shown = p.wrong.shown === "" ? "nothing" : "<code>" + esc(p.wrong.shown) + "</code>";
        if (r.kind === "ok") {
          b.appendChild(el("p", null, "With " + shown + " in " + label.toLowerCase() + ", the program compiles and runs, but prints something different:"));
          b.appendChild(plainOutput(r.stdout || "(no output)", "Your output"));
          b.appendChild(plainOutput(ex.result.stdout, "Expected output"));
        } else {
          b.appendChild(el("p", null, "This is what Java really prints with " + shown + " in " + label.toLowerCase() +
            " and the other blanks filled in correctly:"));
          b.appendChild(terminal(r, names(ex.files)));
        }
        b.appendChild(el("p", null, p.wrong.why));
      } else {
        b.appendChild(el("p", null, label + " isn't right yet. This exact answer hasn't been run through the compiler, so there's no real Java message to show for it."));
        if (p.spec.hint) b.appendChild(el("p", null, "<strong>Hint:</strong> " + p.spec.hint));
        b.appendChild(el("p", null, "To see what Java says about your version, use <strong>Copy my code</strong> and run it in VS Code."));
      }
      fb.appendChild(b);
    }

    checkBtn.addEventListener("click", check);
    hintBtn.addEventListener("click", function () {
      var states = evaluate();
      var idx = firstProblem(states);
      var target = idx === -1 ? states[0] : states[idx];
      var spec = ex.blanks[target.inp.dataset.blank];
      hintBox.innerHTML = "";
      hintBox.appendChild(el("div", { "class": "hint" }, "<strong>Blank " + (target.i + 1) + ":</strong> " +
        (spec.hint || "Read the lesson text above this exercise again.")));
      target.inp.focus();
    });
    answerBtn.addEventListener("click", function () {
      inputs.forEach(function (inp) {
        inp.value = ex.blanks[inp.dataset.blank].solution;
        inp.classList.remove("is-wrong");
        inp.classList.add("is-right");
      });
      hintBox.innerHTML = "";
      showSuccess(true);
    });
    copyBtn.addEventListener("click", function () {
      var text = filledFiles(false).map(function (f) {
        return "// ===== " + f[0] + " =====\n" + f[1];
      }).join("\n");
      copyText(text, copyBtn);
    });
    return box;
  }

  function choiceExercise(ex, kind) {
    var box = exerciseShell(kind, null, ex.prompt || null);
    if (ex.files) ex.files.forEach(function (f) { box.appendChild(codeFile(f[0], f[1])); });
    if (ex.type === "error") box.appendChild(terminal(ex.result, names(ex.files)));
    var fs = el("fieldset");
    var question = ex.type === "predict" ? "Choose the exact output." : ex.question;
    fs.appendChild(el("legend", null, question));
    var name = "q-" + ex.id;
    ex.choices.forEach(function (c, i) {
      var lab = el("label", { "class": "choice" });
      var radio = el("input", { type: "radio", name: name, value: String(i), id: name + "-" + i });
      lab.appendChild(radio);
      lab.appendChild(ex.type === "predict" ? el("pre", null, esc(c)) : el("span", null, c));
      fs.appendChild(lab);
    });
    box.appendChild(fs);
    var actions = el("div", { "class": "actions" });
    var checkBtn = el("button", { "class": "btn primary", type: "button" }, "Check");
    actions.appendChild(checkBtn);
    box.appendChild(actions);
    var fb = el("div", { "class": "feedback", "aria-live": "polite" });
    box.appendChild(fb);

    checkBtn.addEventListener("click", function () {
      var picked = box.querySelector('input[name="' + name + '"]:checked');
      fb.innerHTML = "";
      if (!picked) {
        fb.appendChild(el("p", null, "Pick an answer first."));
        return;
      }
      var right = Number(picked.value) === ex.answer;
      Array.prototype.forEach.call(fs.querySelectorAll(".choice"), function (lab, i) {
        lab.classList.toggle("is-answer", i === ex.answer);
      });
      var b = el("div", { "class": "box " + (right ? "ok" : "bad") });
      b.appendChild(el("p", { "class": "verdict " + (right ? "ok" : "bad") },
        right ? "Correct." : "Not quite. The right answer is outlined in green."));
      if (ex.type === "predict") {
        b.appendChild(el("p", null, "This is the program's real output:"));
        b.appendChild(terminal(ex.result, names(ex.files)));
      }
      b.appendChild(el("p", null, ex.explain));
      if (ex.type === "error") {
        var original = {};
        ex.files.forEach(function (f) { original[f[0]] = f[1]; });
        var changed = ex.fixedFiles.filter(function (f) { return original[f[0]] !== f[1]; });
        b.appendChild(el("p", null, "<strong>The fixed version</strong>"));
        changed.forEach(function (f) { b.appendChild(codeFile(f[0], f[1])); });
        b.appendChild(terminal(ex.fixedResult, names(ex.fixedFiles)));
      }
      fb.appendChild(b);
    });
    return box;
  }

  // ---------- structure diagrams ----------
  // The same text format build.py checks against real program output:
  //   stack  "bottom [7, 3] top"      queue "front [7, 3] rear"
  //   linked "head -> 7 -> 3 -> null" array "[7, 3, _, _] top=2"
  function listItems(inner) { return inner ? inner.split(", ") : []; }

  function cell(text, cls) {
    var c = el("span", { "class": "dg-cell" + (cls ? " " + cls : "") });
    c.textContent = text;
    return c;
  }

  function drawState(kind, state, label) {
    var box = el("div", { "class": "diagram dg-" + kind, role: "img",
      "aria-label": (label ? label + ": " : "") + kind + " diagram, " + state });
    var m, items;
    if (kind === "stack") {
      items = listItems(/^bottom \[(.*)\] top$/.exec(state)[1]);
      var col = el("div", { "class": "dg-stack" });
      if (!items.length) col.appendChild(cell("empty", "dg-empty"));
      items.slice().reverse().forEach(function (v, i) {
        var row = el("div", { "class": "dg-row" });
        row.appendChild(cell(v));
        row.appendChild(el("span", { "class": "dg-mark" }, i === 0 ? "&larr; top" : ""));
        col.appendChild(row);
      });
      col.appendChild(el("div", { "class": "dg-base" }, "bottom"));
      box.appendChild(col);
    } else if (kind === "queue") {
      items = listItems(/^front \[(.*)\] rear$/.exec(state)[1]);
      var rowq = el("div", { "class": "dg-queue" });
      if (!items.length) rowq.appendChild(cell("empty", "dg-empty"));
      items.forEach(function (v, i) {
        var slot = el("div", { "class": "dg-slot" });
        var tags = [];
        if (i === 0) tags.push("front");
        if (i === items.length - 1) tags.push("rear");
        slot.appendChild(el("span", { "class": "dg-tag" }, tags.join(" / ") || "&nbsp;"));
        slot.appendChild(cell(v));
        rowq.appendChild(slot);
      });
      box.appendChild(rowq);
    } else if (kind === "linked") {
      items = state.split(" -> ").slice(1, -1);
      var chain = el("div", { "class": "dg-chain" });
      chain.appendChild(el("span", { "class": "dg-ref" }, "head"));
      items.forEach(function (v) {
        chain.appendChild(el("span", { "class": "dg-arrow", "aria-hidden": "true" }, "&rarr;"));
        var node = el("span", { "class": "dg-node" });
        node.appendChild(cell(v, "dg-data"));
        node.appendChild(el("span", { "class": "dg-next" }, "next"));
        chain.appendChild(node);
      });
      chain.appendChild(el("span", { "class": "dg-arrow", "aria-hidden": "true" }, "&rarr;"));
      chain.appendChild(el("span", { "class": "dg-null" }, "null"));
      box.appendChild(chain);
    } else if (kind === "array") {
      m = /^\[(.*)\]((?: \w+=\d+)*)$/.exec(state);
      items = listItems(m[1]);
      var marks = {};
      m[2].trim().split(" ").filter(Boolean).forEach(function (pair) {
        var kv = pair.split("=");
        (marks[kv[1]] = marks[kv[1]] || []).push(kv[0]);
      });
      var cols = items.length + (marks[items.length] ? 1 : 0);
      var grid = el("div", { "class": "dg-array" });
      for (var i = 0; i < cols; i++) {
        var c = el("div", { "class": "dg-col" + (i >= items.length ? " dg-past" : "") });
        c.appendChild(i < items.length ? cell(items[i] === "_" ? "" : items[i], items[i] === "_" ? "dg-blank" : "")
                                       : cell("", "dg-ghost"));
        c.appendChild(el("span", { "class": "dg-index" }, i < items.length ? String(i) : "&nbsp;"));
        c.appendChild(el("span", { "class": "dg-pointer" },
          marks[i] ? "&uarr;<br>" + marks[i].map(esc).join("<br>") : "&nbsp;"));
        grid.appendChild(c);
      }
      box.appendChild(grid);
    } else if (kind === "tree" || kind === "gtree") {
      box.appendChild(state === "empty" ? cell("empty tree", "dg-empty") : drawTree(parseTree(state, kind === "tree"), kind === "tree"));
    } else if (kind === "heap") {
      items = listItems(/^heap \[(.*)\]$/.exec(state)[1]);
      box.appendChild(items.length ? drawTree(heapToTree(items, 0), true) : cell("empty heap", "dg-empty"));
      var row = el("div", { "class": "dg-array dg-heaparray" });
      items.forEach(function (v, i) {
        var c = el("div", { "class": "dg-col" });
        c.appendChild(cell(v));
        c.appendChild(el("span", { "class": "dg-index" }, String(i)));
        row.appendChild(c);
      });
      box.appendChild(row);
    }
    return box;
  }

  // Trees use the same text as build.py: 8(3(1,6),10(,14)). A binary node lists two
  // child slots (either may be empty); a general tree node lists any number of children.
  function parseTree(text, binary) {
    var pos = 0;
    function node() {
      var start = pos;
      while (pos < text.length && "(),".indexOf(text[pos]) < 0) pos++;
      var n = { value: text.slice(start, pos), kids: [] };
      if (text[pos] === "(") {
        pos++;
        for (;;) {
          if (binary && (text[pos] === "," || text[pos] === ")")) n.kids.push(null);
          else n.kids.push(node());
          if (text[pos] === ",") { pos++; continue; }
          pos++;
          break;
        }
      }
      return n;
    }
    return node();
  }

  function heapToTree(items, i) {
    if (i >= items.length) return null;
    var l = heapToTree(items, 2 * i + 1), r = heapToTree(items, 2 * i + 2);
    return { value: items[i], kids: l || r ? [l, r] : [] };
  }

  var SVGNS = "http://www.w3.org/2000/svg";
  function svgEl(tag, attrs) {
    var e = document.createElementNS(SVGNS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    return e;
  }

  function drawTree(root, binary) {
    // Binary trees: x is the node's inorder position, so left and right children are
    // always drawn to the correct side. General trees: leaves in order, parents centred.
    var next = 0, depthMax = 0, all = [];
    function placeBinary(n, d) {
      if (!n) return;
      placeBinary(n.kids[0], d + 1);
      n.x = next++; n.d = d; all.push(n);
      placeBinary(n.kids[1], d + 1);
      depthMax = Math.max(depthMax, d);
    }
    function placeGeneral(n, d) {
      n.d = d; all.push(n);
      depthMax = Math.max(depthMax, d);
      if (!n.kids.length) { n.x = next++; return; }
      n.kids.forEach(function (k) { placeGeneral(k, d + 1); });
      n.x = (n.kids[0].x + n.kids[n.kids.length - 1].x) / 2;
    }
    if (binary) placeBinary(root, 0); else placeGeneral(root, 0);
    var r = 17, pad = 22, gapY = 58;
    function nodeWidth(n) { return Math.max(2 * r, String(n.value).length * 8.6 + 16); }
    var widest = Math.max.apply(null, all.map(nodeWidth));
    var gapX = Math.max(44, widest + 8);
    var width = Math.max(1, next) * gapX + pad, height = depthMax * gapY + 2 * r + 14;
    var svg = svgEl("svg", { "class": "dg-tree", width: width, height: height, viewBox: "0 0 " + width + " " + height, "aria-hidden": "true" });
    function px(n) { return pad / 2 + n.x * gapX + gapX / 2; }
    function py(n) { return r + 7 + n.d * gapY; }
    all.forEach(function (n) {
      n.kids.forEach(function (k) {
        if (k) svg.appendChild(svgEl("line", { x1: px(n), y1: py(n), x2: px(k), y2: py(k), "class": "dg-edge" }));
      });
    });
    all.forEach(function (n) {
      var w = nodeWidth(n);
      if (w > 2 * r) svg.appendChild(svgEl("rect", { x: px(n) - w / 2, y: py(n) - r, width: w, height: 2 * r, rx: r, "class": "dg-tnode" }));
      else svg.appendChild(svgEl("circle", { cx: px(n), cy: py(n), r: r, "class": "dg-tnode" }));
      var t = svgEl("text", { x: px(n), y: py(n), "class": "dg-tlabel", "text-anchor": "middle", "dominant-baseline": "central" });
      t.textContent = n.value;
      svg.appendChild(t);
    });
    return svg;
  }

  function answerTokens(s) { return s.match(/-?[A-Za-z0-9_.]+/g) || []; }

  function answerExercise(ex) {
    var box = exerciseShell("Write the answer", null, ex.prompt);
    ex.files.forEach(function (f) { box.appendChild(codeFile(f[0], f[1])); });
    var id = "a-" + ex.id;
    var row = el("div", { "class": "answer-row" });
    row.appendChild(el("label", { "for": id }, esc(ex.label)));
    var input = el("input", { id: id, type: "text", autocomplete: "off", spellcheck: "false" });
    row.appendChild(input);
    box.appendChild(row);
    box.appendChild(el("p", { "class": "caption" }, "Separate values with spaces or commas."));
    var actions = el("div", { "class": "actions" });
    var checkBtn = el("button", { "class": "btn primary", type: "button" }, "Check");
    var showBtn = el("button", { "class": "btn", type: "button" }, "Show answer");
    actions.appendChild(checkBtn);
    actions.appendChild(showBtn);
    box.appendChild(actions);
    var fb = el("div", { "class": "feedback", "aria-live": "polite" });
    box.appendChild(fb);
    function same(a, b) { return a.length === b.length && a.every(function (x, i) { return x.toLowerCase() === b[i].toLowerCase(); }); }
    function reveal(ok, lead) {
      fb.innerHTML = "";
      var b = el("div", { "class": "box " + (ok ? "ok" : "bad") });
      b.appendChild(el("p", { "class": "verdict " + (ok ? "ok" : "bad") }, lead));
      b.appendChild(el("p", null, "Answer: <code>" + esc(ex.expected) + "</code>"));
      b.appendChild(el("p", null, ex.explain));
      if (ex.result) {
        b.appendChild(el("p", null, "The program prints it, so you can check:"));
        b.appendChild(terminal(ex.result, names(ex.files)));
      }
      fb.appendChild(b);
    }
    function check() {
      var got = answerTokens(input.value);
      fb.innerHTML = "";
      if (!got.length) { fb.appendChild(el("p", null, "Type your answer first.")); return; }
      if (same(got, ex.tokens)) { reveal(true, "Correct."); return; }
      var known = ex.mistakes.filter(function (m) { return same(got, m.tokens); })[0];
      var b = el("div", { "class": "box bad" });
      b.appendChild(el("p", { "class": "verdict bad" }, "Not quite."));
      if (known) b.appendChild(el("p", null, known.why));
      else if (got.length !== ex.tokens.length) b.appendChild(el("p", null, "You have " + got.length + " values; the answer has " + ex.tokens.length + "."));
      else {
        var at = 0; while (at < got.length && got[at].toLowerCase() === ex.tokens[at].toLowerCase()) at++;
        b.appendChild(el("p", null, "The first " + at + " value" + (at === 1 ? " is" : "s are") + " right. Check what comes next."));
      }
      fb.appendChild(b);
    }
    checkBtn.addEventListener("click", check);
    input.addEventListener("keydown", function (e) { if (e.key === "Enter") check(); });
    showBtn.addEventListener("click", function () { reveal(true, "Here's the answer."); });
    return box;
  }

  function traceExercise(ex) {
    var box = exerciseShell("Trace the code", null, ex.prompt);
    ex.files.forEach(function (f) { box.appendChild(codeFile(f[0], f[1])); });
    var fs = el("fieldset", { "class": "diagram-choices" + (ex.kind === "linked" || ex.kind === "array" || ex.kind === "heap" ? " dg-wide" : "") });
    fs.appendChild(el("legend", null, ex.question));
    var name = "q-" + ex.id;
    ex.choices.forEach(function (c, i) {
      var lab = el("label", { "class": "choice" });
      lab.appendChild(el("input", { type: "radio", name: name, value: String(i) }));
      lab.appendChild(drawState(ex.kind, c, "Choice " + String.fromCharCode(65 + i)));
      fs.appendChild(lab);
    });
    box.appendChild(fs);
    var actions = el("div", { "class": "actions" });
    var checkBtn = el("button", { "class": "btn primary", type: "button" }, "Check");
    actions.appendChild(checkBtn);
    box.appendChild(actions);
    var fb = el("div", { "class": "feedback", "aria-live": "polite" });
    box.appendChild(fb);
    checkBtn.addEventListener("click", function () {
      var picked = box.querySelector('input[name="' + name + '"]:checked');
      fb.innerHTML = "";
      if (!picked) { fb.appendChild(el("p", null, "Pick a diagram first.")); return; }
      var right = Number(picked.value) === ex.answer;
      Array.prototype.forEach.call(fs.querySelectorAll(".choice"), function (lab, i) {
        lab.classList.toggle("is-answer", i === ex.answer);
      });
      var b = el("div", { "class": "box " + (right ? "ok" : "bad") });
      b.appendChild(el("p", { "class": "verdict " + (right ? "ok" : "bad") },
        right ? "Correct." : "Not quite. The right diagram is outlined in green."));
      b.appendChild(el("p", null, ex.explain));
      b.appendChild(el("p", null, "The program prints the structure's final state, so you can check it:"));
      b.appendChild(terminal(ex.result, names(ex.files)));
      fb.appendChild(b);
    });
    return box;
  }

  function matchExercise(ex) {
    var box = exerciseShell("Match", null, ex.prompt);
    var list = el("ol", { "class": "match-list" });
    var selects = [];
    ex.items.forEach(function (it, i) {
      var li = el("li", { "class": "match-item" });
      var body = el("div", { "class": "match-body" });
      if (it.code) body.appendChild(snippet(it.code));
      else body.appendChild(el("span", null, it.html));
      li.appendChild(body);
      var id = "m-" + ex.id + "-" + i;
      var pick = el("div", { "class": "match-pick" });
      pick.appendChild(el("label", { "for": id, "class": "visually-hidden" }, "Answer for item " + (i + 1)));
      var sel = el("select", { id: id });
      sel.appendChild(el("option", { value: "" }, "Choose&hellip;"));
      ex.options.forEach(function (o, j) { sel.appendChild(el("option", { value: String(j) }, esc(o))); });
      pick.appendChild(sel);
      li.appendChild(pick);
      li.appendChild(el("div", { "class": "match-why" }));
      list.appendChild(li);
      selects.push(sel);
    });
    box.appendChild(list);
    var actions = el("div", { "class": "actions" });
    var checkBtn = el("button", { "class": "btn primary", type: "button" }, "Check");
    actions.appendChild(checkBtn);
    box.appendChild(actions);
    var fb = el("div", { "class": "feedback", "aria-live": "polite" });
    box.appendChild(fb);
    checkBtn.addEventListener("click", function () {
      fb.innerHTML = "";
      if (selects.some(function (s) { return s.value === ""; })) {
        fb.appendChild(el("p", null, "Choose an answer for every item first."));
        return;
      }
      var right = 0;
      ex.items.forEach(function (it, i) {
        var ok = Number(selects[i].value) === it.answer;
        if (ok) right += 1;
        var li = list.children[i];
        li.classList.toggle("is-right", ok);
        li.classList.toggle("is-wrong", !ok);
        var why = li.querySelector(".match-why");
        why.innerHTML = ok ? "" : "<strong>Answer: " + esc(ex.options[it.answer]) + ".</strong> " + (it.why || "");
      });
      var all = right === ex.items.length;
      var b = el("div", { "class": "box " + (all ? "ok" : "bad") });
      b.appendChild(el("p", { "class": "verdict " + (all ? "ok" : "bad") },
        all ? "All " + right + " correct." : right + " of " + ex.items.length + " correct. Each wrong one now shows its answer."));
      if (ex.explain) b.appendChild(el("p", null, ex.explain));
      fb.appendChild(b);
    });
    return box;
  }

  // ---------- pages ----------
  function renderSidebar(currentId) {
    var done = finished();
    var html = '<a class="home-link" href="#start"' + (currentId ? "" : ' aria-current="page"') + ">Course home</a>";
    var unitNo = 0;
    C.sections.forEach(function (s) {
      if (s.kind === "exam") html += '<h2 class="exam-head">' + esc(s.title) + "</h2>";
      else { unitNo += 1; html += "<h2>" + unitNo + ". " + esc(s.title) + "</h2>"; }
      if (s.lessons && s.lessons.length) {
        html += "<ol>";
        s.lessons.forEach(function (id) {
          var L = C.lessons[id];
          if (!L) return;
          var isDone = done.indexOf(id) !== -1;
          html += '<li><a href="#' + id + '"' + (id === currentId ? ' aria-current="page"' : "") + ">" +
            esc(L.title) + (isDone ? '<span class="done" aria-label="finished">✓</span>' : "") + "</a></li>";
        });
        html += "</ol>";
      } else {
        html += '<p class="planned">Planned</p>';
      }
    });
    sidebar.innerHTML = html;
  }

  function renderHome() {
    document.title = C.title;
    var page = el("div", { "class": "page home" });
    var lessonCount = ORDER.length;
    page.innerHTML =
      "<h1>Java objects, one step at a time</h1>" +
      '<p class="lead">A free course on object-oriented programming in Java for people with little or no experience. ' +
      "Short explanations, real programs, and fill-in-the-blank practice that shows you the same error messages you'll see in VS Code's terminal.</p>" +
      '<p><a class="btn primary" href="#' + ORDER[0] + '">Start with lesson 1</a></p>' +
      '<div class="facts">' +
      "<div><h2>Follows COS 225</h2><p>The " + C.sections.filter(function (x) { return x.kind !== "exam"; }).length + " units, with three exam-practice checkpoints along the way, follow the path of UMaine's COS 225 (Object-Oriented Design, Programming and Data Structures), from Introduction to Java to Introduction to Hashing. Where its materials aren't public, the University of Helsinki's Java MOOC and similar courses fill the gaps.</p></div>" +
      "<div><h2>Practice, not answers</h2><p>The projects have the same shape as COS 225 homework, with different subjects. Do the lesson, then write your assignment yourself.</p></div>" +
      "<div><h2>Every program is real</h2><p>All " + "code on this site was compiled and run with OpenJDK " + esc(C.java) + " on " + esc(C.built) +
      ". Every output and error message shown is exactly what Java printed. Each lesson lists the official documentation and university courses its explanations rely on.</p></div>" +
      "<div><h2>Not yet reviewed</h2><p>No instructor has reviewed this material yet. If something looks wrong, trust the linked sources and your instructor over this site.</p></div>" +
      "</div>" +
      "<h2>What's in the course</h2>" +
      "<p>" + lessonCount + " lessons" + (C.sections.some(function (x) { return x.planned && x.planned.length; })
        ? " are ready. The rest of the outline is planned and will be added unit by unit."
        : ", every unit from the first program to hashing, with a workshop in each and three exam-practice checkpoints.") + "</p>";
    var ol = el("ol", { "class": "outline" });
    var unitCount = 0;
    C.sections.forEach(function (s) {
      var li = el("li", s.kind === "exam" ? { "class": "exam" } : null);
      var label = s.kind === "exam" ? "Exam" : String(++unitCount);
      var inner = '<span class="num">' + label + '</span><div><h3>' + esc(s.title) + "</h3><p>" + esc(s.blurb) + "</p>";
      var ready = (s.lessons || []).filter(function (id) { return C.lessons[id]; });
      if (!ready.length) inner += '<p class="status">Planned</p>';
      inner += "<ol>" + ready.map(function (id) {
        return '<li><a href="#' + id + '">' + esc(C.lessons[id].title) + "</a></li>";
      }).join("") + (s.planned || []).map(function (t) {
        return '<li class="soon">' + esc(t) + (ready.length ? " (planned)" : "") + "</li>";
      }).join("") + "</ol>";
      li.innerHTML = inner + "</div>";
      ol.appendChild(li);
    });
    page.appendChild(ol);
    main.innerHTML = "";
    main.appendChild(page);
  }

  function renderLesson(id) {
    var L = C.lessons[id];
    var s = sectionOf(id);
    var inSection = s.lessons.filter(function (x) { return C.lessons[x]; });
    document.title = L.title + " · " + C.title;
    var page = el("article", { "class": "page" });
    page.appendChild(el("p", { "class": "crumb" }, '<a href="#start">Course</a> / ' + esc(s.title) +
      " / Lesson " + (inSection.indexOf(id) + 1) + " of " + inSection.length));
    page.appendChild(el("h1", null, esc(L.title)));
    page.appendChild(el("p", { "class": "summary" }, L.summary));
    if (L.goals && L.goals.length) {
      var g = el("div", { "class": "goals" });
      g.appendChild(el("h2", null, "In this lesson"));
      var ul = el("ul");
      L.goals.forEach(function (x) { ul.appendChild(el("li", null, x)); });
      g.appendChild(ul);
      page.appendChild(g);
    }
    if (L.cos225) page.appendChild(el("div", { "class": "cos" }, "<strong>How this connects to COS 225</strong>" + L.cos225));
    L.blocks.forEach(function (b) { page.appendChild(renderBlock(b)); });

    var src = el("section", { "class": "sources" });
    src.appendChild(el("h2", null, "Sources for this lesson"));
    var sl = el("ul");
    L.sources.forEach(function (x) {
      sl.appendChild(el("li", null, '<a href="' + esc(x.url) + '">' + esc(x.title) + '</a> <span class="org">' + esc(x.org) + "</span>" +
        (x.note ? '<span class="why">' + x.note + "</span>" : "")));
    });
    src.appendChild(sl);
    page.appendChild(src);

    var row = el("div", { "class": "complete-row" });
    var doneBtn = el("button", { "class": "btn", type: "button" });
    function paint() {
      var isDone = finished().indexOf(id) !== -1;
      doneBtn.textContent = isDone ? "Finished ✓ (click to undo)" : "Mark this lesson as finished";
      doneBtn.setAttribute("aria-pressed", isDone ? "true" : "false");
    }
    doneBtn.addEventListener("click", function () {
      var list = finished();
      var at = list.indexOf(id);
      if (at === -1) list.push(id); else list.splice(at, 1);
      store.set("finished", list);
      paint();
      renderSidebar(id);
    });
    paint();
    row.appendChild(doneBtn);
    page.appendChild(row);

    var i = ORDER.indexOf(id);
    var pager = el("nav", { "class": "pager", "aria-label": "Lesson navigation" });
    if (i > 0) pager.appendChild(el("a", { href: "#" + ORDER[i - 1] }, '<span class="dir">Previous</span>' + esc(C.lessons[ORDER[i - 1]].title)));
    if (i < ORDER.length - 1) pager.appendChild(el("a", { href: "#" + ORDER[i + 1], "class": "next" }, '<span class="dir">Next</span>' + esc(C.lessons[ORDER[i + 1]].title)));
    page.appendChild(pager);
    page.appendChild(el("p", { "class": "report" }, "Spotted a mistake? Note the lesson title and which exercise, and tell whoever shared this course with you."));

    main.innerHTML = "";
    main.appendChild(page);
  }

  function route() {
    var id = window.location.hash.replace(/^#/, "");
    sidebar.classList.remove("open");
    document.getElementById("menu-btn").setAttribute("aria-expanded", "false");
    if (C.lessons[id]) {
      renderSidebar(id);
      renderLesson(id);
    } else {
      renderSidebar(null);
      renderHome();
    }
    window.scrollTo(0, 0);
    main.focus({ preventScroll: true });
  }

  // ---------- theme ----------
  var themeBtn = document.getElementById("theme-btn");
  var THEMES = ["system", "light", "dark"];
  var hostTheme = document.documentElement.getAttribute("data-theme");
  function applyTheme(t) {
    if (t !== "system") document.documentElement.setAttribute("data-theme", t);
    else if (hostTheme) document.documentElement.setAttribute("data-theme", hostTheme);
    else document.documentElement.removeAttribute("data-theme");
    document.getElementById("theme-val").textContent = t.charAt(0).toUpperCase() + t.slice(1);
  }
  var theme = store.get("theme", "system");
  if (THEMES.indexOf(theme) === -1) theme = "system";
  applyTheme(theme);
  themeBtn.addEventListener("click", function () {
    theme = THEMES[(THEMES.indexOf(theme) + 1) % THEMES.length];
    store.set("theme", theme);
    applyTheme(theme);
  });

  var menuBtn = document.getElementById("menu-btn");
  menuBtn.addEventListener("click", function () {
    var open = sidebar.classList.toggle("open");
    menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
  });

  var skip = document.querySelector(".skip");
  if (skip) skip.addEventListener("click", function (e) { e.preventDefault(); main.focus(); });

  window.addEventListener("hashchange", route);
  route();
})();
