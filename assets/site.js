/* The interactive parts of the course website.
 *
 * Every page carries its data in <script type="application/json" id="page-data">.
 * Python runs in the browser tab through Pyodide: in a module worker, so that a
 * runaway program can be stopped by ending the worker. Nothing is sent to a server.
 */
(function () {
  "use strict";

  const DATA = JSON.parse(document.getElementById("page-data").textContent);
  const PYTHON = window.COURSE_PYTHON || { harness: "", budget: "", sicp: "" };
  const GROUPS = ["basic", "general", "edge", "advanced"];
  const STORE = "i2p:";

  /* ------------------------------------------------------------- helpers */

  function h(tag, props, ...kids) {
    const node = document.createElement(tag);
    for (const [key, value] of Object.entries(props || {})) {
      if (value === null || value === undefined || value === false) continue;
      if (key === "class") node.className = value;
      else if (key === "text") node.textContent = value;
      else if (key === "html") node.innerHTML = value;
      else if (key === "style") node.style.cssText = value;
      else if (key.startsWith("on")) node.addEventListener(key.slice(2), value);
      else node.setAttribute(key, value === true ? "" : value);
    }
    for (const kid of kids.flat(2)) {
      if (kid !== null && kid !== undefined && kid !== false) node.append(kid);
    }
    return node;
  }

  /* The note of a figure that takes some of its functions as given: their calls are made
     without steps of their own. Returns null if there is no such function. */
  function givenNote(names, how) {
    if (!names || !names.length) return null;
    const parts = [];
    names.forEach((name, index) => {
      if (index > 0) parts.push(index === names.length - 1 ? (names.length > 2 ? ", and " : " and ") : ", ");
      parts.push(h("code", { text: name }));
    });
    return h("p", { class: "quiet given-note" }, "Taken as given: ", parts, ". ",
      (names.length > 1 ? "Their calls " : "Its calls ") + how);
  }

  function s(tag, attrs, text) {
    const node = document.createElementNS("http://www.w3.org/2000/svg", tag);
    for (const [key, value] of Object.entries(attrs || {})) node.setAttribute(key, value);
    if (text !== undefined) node.textContent = text;
    return node;
  }

  const escapeHtml = (text) => text.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  const clip = (text, limit) => (text.length <= limit ? text : text.slice(0, Math.max(1, limit - 1)) + "…");

  /* Text in which `...` marks code, as an array of nodes. */
  function codeText(text) {
    return text.split("`").map((part, index) => (index % 2 ? h("code", { text: part }) : part));
  }

  const Saved = {
    read(key) {
      try { return localStorage.getItem(STORE + key); } catch (error) { return null; }
    },
    write(key, value) {
      try { localStorage.setItem(STORE + key, value); } catch (error) { /* storage is optional */ }
    },
    clear() {
      try {
        const mine = [];
        for (let index = 0; index < localStorage.length; index += 1) {
          const key = localStorage.key(index);
          if (key && key.startsWith(STORE)) mine.push(key);
        }
        mine.forEach((key) => localStorage.removeItem(key));
        return mine.length;
      } catch (error) { return 0; }
    },
  };

  /* -------------------------------------------------------------- editor */

  function editorKey(area, event) {
    if (event.isComposing) return;
    const start = area.selectionStart;
    const end = area.selectionEnd;
    const value = area.value;
    const lineStart = value.lastIndexOf("\n", start - 1) + 1;
    const plain = !event.ctrlKey && !event.metaKey && !event.altKey;
    if (event.key === "Enter" && (event.ctrlKey || event.metaKey)) {
      event.preventDefault();
      area.dispatchEvent(new CustomEvent("run", { bubbles: true }));
    } else if (event.key === "Tab" && plain) {
      event.preventDefault();
      if (event.shiftKey) {
        const spaces = Math.min(4, value.slice(lineStart).match(/^ */)[0].length);
        if (spaces) area.setRangeText("", lineStart, lineStart + spaces, "preserve");
      } else {
        area.setRangeText(" ".repeat(4 - ((start - lineStart) % 4)), start, end, "end");
      }
      area.dispatchEvent(new Event("input", { bubbles: true }));
    } else if (event.key === "Enter" && plain && !event.shiftKey) {
      event.preventDefault();
      const line = value.slice(lineStart, start);
      let indent = line.match(/^ */)[0];
      if (/:\s*(#.*)?$/.test(line)) indent += "    ";
      area.setRangeText("\n" + indent, start, end, "end");
      area.dispatchEvent(new Event("input", { bubbles: true }));
    } else if (event.key === "Escape") {
      area.blur();
    }
  }

  function makeEditor(id, label, initial, savedKey) {
    const area = h("textarea", {
      id, class: "editor", spellcheck: "false", autocapitalize: "off", autocomplete: "off",
      autocorrect: "off", wrap: "off", "aria-label": label,
    });
    const saved = savedKey ? Saved.read(savedKey) : null;
    area.value = saved !== null ? saved : initial;
    const fit = () => { area.rows = Math.max(3, area.value.split("\n").length + 1); };
    let timer = null;
    area.addEventListener("input", () => {
      fit();
      if (savedKey) {
        clearTimeout(timer);
        timer = setTimeout(() => Saved.write(savedKey, area.value), 300);
      }
    });
    area.addEventListener("keydown", (event) => editorKey(area, event));
    area.addEventListener("focus", () => Runtime.warm(), { once: true });
    fit();
    return area;
  }

  function setCode(area, text) {
    area.value = text;
    area.dispatchEvent(new Event("input", { bubbles: true }));
  }

  /* ------------------------------------------------------------ listings */

  const TOKEN = /("""[\s\S]*?"""|'''[\s\S]*?'''|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')|(#[^\n]*)|\b(def|return|if|elif|else|while|for|in|not|and|or|import|from|as|pass|break|continue|lambda|class|assert|nonlocal|global|yield|try|except|raise|with|is|del|True|False|None)\b/g;

  function listingLines(source) {
    const lines = [[]];
    const push = (text, kind) => {
      text.split("\n").forEach((part, index) => {
        if (index) lines.push([]);
        if (part) lines[lines.length - 1].push(kind ? '<span class="' + kind + '">' + escapeHtml(part) + "</span>" : escapeHtml(part));
      });
    };
    let last = 0;
    for (const match of source.matchAll(TOKEN)) {
      push(source.slice(last, match.index), null);
      push(match[0], match[1] ? "tok-str" : match[2] ? "tok-com" : "tok-kw");
      last = match.index + match[0].length;
    }
    push(source.slice(last), null);
    return lines.map((parts) => parts.join(""));
  }

  function staticListing(source) {
    return h("ol", { class: "listing" },
      listingLines(source.replace(/\s+$/, "")).map((line) => h("li", { html: line || " " })));
  }

  /* --------------------------------------------- Python in a web worker */

  const WORKER = [
    "let harness = null;",
    "self.onmessage = async (event) => {",
    "  const msg = event.data;",
    "  if (msg.type === 'init') {",
    "    try {",
    "      const started = performance.now();",
    "      try { new WebAssembly.Module(new Uint8Array([0, 97, 115, 109, 1, 0, 0, 0])); }",
    "      catch (error) { throw new Error('WebAssembly is switched off in this browser'); }",
    "      const { loadPyodide } = await import(msg.base + 'pyodide.mjs');",
    "      const py = await loadPyodide({ indexURL: msg.base });",
    "      py.FS.mkdirTree('/course');",
    "      py.FS.writeFile('/course/budget.py', msg.budget);",
    "      py.FS.writeFile('/course/harness.py', msg.harness);",
    "      py.FS.writeFile('/course/sicp.py', msg.sicp || '');",
    "      py.runPython(\"import sys\\nsys.path.insert(0, '/course')\");",
    "      harness = py.pyimport('harness');",
    "      const python = py.runPython(\"import sys\\nsys.version.split()[0]\");",
    "      self.postMessage({ type: 'ready', python, ms: Math.round(performance.now() - started) });",
    "    } catch (error) {",
    "      self.postMessage({ type: 'failed', message: String((error && error.message) || error) });",
    "    }",
    "    return;",
    "  }",
    "  if (msg.type === 'call') {",
    "    try {",
    "      const text = harness.call_json(msg.fn, JSON.stringify(msg.args));",
    "      self.postMessage({ type: 'done', id: msg.id, result: JSON.parse(text) });",
    "    } catch (error) {",
    "      self.postMessage({ type: 'done', id: msg.id, failure: String((error && error.message) || error) });",
    "    }",
    "  }",
    "};",
  ].join("\n");

  const Runtime = (function () {
    const node = document.getElementById("runtime");
    const textNode = node ? node.querySelector(".runtime__text") : null;
    const startButton = document.getElementById("runtime-start");
    const base = DATA.runtime ? new URL(DATA.runtime.base, document.baseURI).href : "";
    let mode = new URLSearchParams(location.search).get("python") === "page" ? "page" : null;
    let worker = null;
    let inPage = null;
    let ready = null;
    let state = "idle";
    let detail = "";
    let boots = 0;
    let current = null;
    let nextId = 1;
    let chain = Promise.resolve();

    function show() {
      if (!node) return;
      node.dataset.state = state;
      if (state === "idle") {
        textNode.textContent = "Python starts when you first run something. It runs inside this tab; the first start downloads about 6 MB.";
      } else if (state === "starting") {
        textNode.textContent = boots > 1 ? "Python is restarting…" : "Python is starting. The first visit downloads about 6 MB…";
      } else if (state === "ready") {
        textNode.textContent = detail;
      } else if (state === "failed") {
        textNode.textContent = "Python could not start in this browser (" + detail + "). You can still read the pages and step through the figures; running code needs Python.";
      }
      if (startButton) {
        startButton.hidden = state !== "idle" && state !== "failed";
        startButton.textContent = state === "failed" ? "Try again" : "Start Python now";
      }
    }

    /* The normal way: Python in a module worker, which can be ended from outside. */
    function startWorker() {
      return new Promise((resolve) => {
        let mine = null;
        let patience = null;
        const fail = (message) => {
          if (worker !== mine) return;
          clearTimeout(patience);
          worker = null;
          if (mine) mine.terminate();
          resolve({ ok: false, message });
        };
        try {
          mine = new Worker(URL.createObjectURL(new Blob([WORKER], { type: "text/javascript" })), { type: "module" });
        } catch (error) {
          worker = mine;
          fail(String((error && error.message) || error));
          return;
        }
        worker = mine;
        patience = setTimeout(() => fail("no answer after 90 seconds"), 90000);
        mine.onmessage = (event) => {
          if (worker !== mine) return;
          const msg = event.data;
          if (msg.type === "ready") {
            clearTimeout(patience);
            resolve({ ok: true, info: msg });
          } else if (msg.type === "failed") {
            fail(msg.message);
          } else if (msg.type === "done" && current && current.id === msg.id) {
            current.finish(msg);
          }
        };
        mine.onerror = (event) => {
          if (event.preventDefault) event.preventDefault();
          if (worker === mine && current) current.finish({ failure: event.message || "the worker stopped" });
          else fail(event.message || "the worker could not be loaded");
        };
        mine.postMessage({ type: "init", base, harness: PYTHON.harness, budget: PYTHON.budget,
          sicp: PYTHON.sicp });
      });
    }

    /* The fallback: Python in the page itself. It cannot be ended from outside, so it watches the clock itself. */
    function loadScript(src) {
      return new Promise((resolve, reject) => {
        const tag = document.createElement("script");
        tag.src = src;
        tag.onload = resolve;
        tag.onerror = () => reject(new Error("the script " + src + " could not be loaded"));
        document.head.append(tag);
      });
    }

    async function startInPage() {
      try {
        const started = performance.now();
        /* Without WebAssembly the loader would wait for ever, so ask first. */
        try { new WebAssembly.Module(new Uint8Array([0, 97, 115, 109, 1, 0, 0, 0])); }
        catch (error) { throw new Error("WebAssembly is switched off in this browser"); }
        if (typeof window.loadPyodide !== "function") await loadScript(base + "pyodide.js");
        const py = await Promise.race([
          window.loadPyodide({ indexURL: base }),
          new Promise((resolve, reject) => setTimeout(() => reject(new Error("no answer after 90 seconds")), 90000)),
        ]);
        py.FS.mkdirTree("/course");
        py.FS.writeFile("/course/budget.py", PYTHON.budget);
        py.FS.writeFile("/course/harness.py", PYTHON.harness);
        py.FS.writeFile("/course/sicp.py", PYTHON.sicp || "");
        py.runPython("import sys\nsys.path.insert(0, '/course')");
        inPage = py.pyimport("harness");
        const python = py.runPython("import sys\nsys.version.split()[0]");
        return { ok: true, info: { python, ms: Math.round(performance.now() - started) } };
      } catch (error) {
        return { ok: false, message: String((error && error.message) || error) };
      }
    }

    function boot() {
      boots += 1;
      state = "starting";
      show();
      ready = (async () => {
        let first = "";
        let outcome = { ok: false, message: "" };
        if (mode !== "page") {
          outcome = await startWorker();
          if (outcome.ok) mode = "worker";
          else first = outcome.message;
        }
        if (!outcome.ok) {
          outcome = await startInPage();
          if (outcome.ok) mode = "page";
        }
        if (!outcome.ok) {
          state = "failed";
          detail = first && first !== outcome.message ? "in a worker: " + first + "; in the page: " + outcome.message : outcome.message;
          show();
          return false;
        }
        state = "ready";
        detail = "Python " + outcome.info.python + " is ready in this tab. It started in " +
          (outcome.info.ms / 1000).toFixed(1) + " s." +
          (mode === "page" ? " No background worker is available here, so the page may freeze for a few seconds while a long program runs." : "");
        if (node) node.dataset.mode = mode;
        show();
        return true;
      })();
      return ready;
    }

    /* Start Python ahead of the first run, for example when an editor gets the focus. */
    function warm() {
      if (DATA.runtime && state === "idle") boot();
    }

    /* What a caller is told when a call into Python threw. harness.py catches every error
       of a program, so a call that throws means that Python itself broke. The usual cause
       is a chain of values that is too deep to take apart in a web page. */
    function brokenText(why) {
      const first = String(why || "").split("\n")[0];
      return "Python itself stopped while it ran this program, and it has been started again. " +
        "A likely cause: in a web page Python cannot go as deep as on a computer. A chain " +
        "of several thousand lists inside lists, tuples inside tuples, or functions that hold " +
        "functions is too deep to take apart there, and so are several hundred generators " +
        "that take their items from each other. Try a smaller input, or run the program " +
        "on your computer." +
        (first ? " (" + (first.length > 100 ? first.slice(0, 97) + "..." : first) + ")" : "");
    }

    /* Run one function of harness.py. Resolves to {result}, {timeout: true} or {failure}.
       A failure with `broke` means that Python stopped during this call and was started again. */
    function call(fn, args, limitMs) {
      const job = chain.then(async () => {
        if (!DATA.runtime) return { failure: "this page has no Python" };
        if (state === "idle" || state === "failed") boot();
        const ok = await ready;
        if (!ok) return { failure: detail };
        if (mode === "page") {
          await new Promise((resolve) => setTimeout(resolve, 20));
          try {
            const result = JSON.parse(inPage.call_json(fn, JSON.stringify(args), limitMs / 1000));
            return result && result.out_of_time ? { timeout: true } : { result };
          } catch (error) {
            inPage = null;
            boot();
            return { failure: brokenText((error && error.message) || error), broke: true };
          }
        }
        return new Promise((resolve) => {
          const id = nextId;
          nextId += 1;
          const restart = () => {
            current = null;
            if (worker) worker.terminate();
            boot();
          };
          const timer = setTimeout(() => {
            restart();
            resolve({ timeout: true });
          }, limitMs);
          current = {
            id,
            finish(msg) {
              clearTimeout(timer);
              current = null;
              if (msg.failure) {
                restart();
                resolve({ failure: brokenText(msg.failure), broke: true });
              } else {
                resolve({ result: msg.result });
              }
            },
          };
          worker.postMessage({ type: "call", id, fn, args });
        });
      });
      chain = job.then(() => {}, () => {});
      return job;
    }

    if (startButton) startButton.addEventListener("click", () => { if (state === "idle" || state === "failed") boot(); });
    show();
    return { boot, call, warm };
  })();

  /* What to show for a reply {failure}: Python did not start, or it stopped during the call. */
  const failureText = (reply) => (reply.broke ? reply.failure : "Python is not available: " + reply.failure);
  const failureTitle = (reply) => (reply.broke ? "Python stopped and was started again." : "Python is not available.");

  const stoppedText = () =>
    "Python stopped your program because it ran for too long. A loop probably never ends: " +
    "check that its body changes something the condition depends on.";

  /* The code that the lecture has run before a given point of the page. */
  const contextOf = (count) => (count ? (DATA.chunks || []).slice(0, count) : []);

  /* ------------------------------------------------------ stepping bar */

  class Stepper {
    constructor(key, speed, onChange) {
      this.onChange = onChange;
      this.speed = speed;
      this.count = 1;
      this.pos = 0;
      this.timer = null;
      this.locked = false;
      const button = (label, title, action, extra) =>
        h("button", Object.assign({ type: "button", class: "btn", title, onclick: action }, extra || {}), label);
      this.first = button("First", "Go to the first step", () => this.go(0));
      this.back = button("Back", "One step back", () => this.go(this.pos - 1));
      this.forward = button("Forward", "One step forward", () => this.go(this.pos + 1), { class: "btn btn--primary" });
      this.last = button("Last", "Go to the last step", () => this.go(this.count - 1));
      this.playButton = button("Play", "Step automatically", () => this.togglePlay());
      this.slider = h("input", {
        type: "range", id: key + "-slider", min: "0", max: "0", value: "0", step: "1",
        "aria-label": "Step", oninput: () => this.go(Number(this.slider.value)),
      });
      this.counter = h("output", { class: "counter", for: key + "-slider" });
      this.bar = h("div", { class: "controls" },
        this.first, this.back, this.forward, this.last, this.playButton, this.slider, this.counter);
    }

    reset(count, position) {
      this.pause();
      this.count = Math.max(1, count);
      this.slider.max = String(this.count - 1);
      this.pos = Math.max(0, Math.min(this.count - 1, position));
      this.update();
    }

    lock(locked) {
      this.locked = locked;
      if (locked) this.pause();
      this.update();
    }

    update() {
      const atEnd = this.pos === this.count - 1;
      this.slider.value = String(this.pos);
      this.counter.textContent = "Step " + (this.pos + 1) + " of " + this.count;
      this.first.disabled = this.back.disabled = this.locked || this.pos === 0;
      this.forward.disabled = this.last.disabled = this.locked || atEnd;
      this.playButton.disabled = this.slider.disabled = this.locked || this.count < 2;
    }

    go(position) {
      this.pos = Math.max(0, Math.min(this.count - 1, position));
      if (this.pos === this.count - 1) this.pause();
      this.update();
      this.onChange();
    }

    togglePlay() {
      if (this.timer) {
        this.pause();
        return;
      }
      if (this.pos === this.count - 1) this.pos = 0;
      this.playButton.textContent = "Pause";
      this.update();
      this.onChange();
      this.timer = setInterval(() => this.go(this.pos + 1), this.speed);
    }

    pause() {
      if (this.timer) clearInterval(this.timer);
      this.timer = null;
      this.playButton.textContent = "Play";
    }
  }

  /* --------------------------------------------------------------- trees */

  /* Lay out a tree. Every node is {id, parent, label}; a parent sits above the middle of its children.
     A node may say in `second` the longest text that its second line will hold. */
  function layoutTree(items, limit) {
    const kids = items.map(() => []);
    const roots = [];
    items.forEach((node) => (node.parent === null ? roots : kids[node.parent]).push(node.id));
    const boxH = 40;
    const gapX = 10;
    const gapY = 26;
    const pad = 10;
    const chars = items.map((node) => Math.min(limit, Math.max(3, node.label.length, (node.second || "").length)));
    const own = chars.map((count) => Math.max(46, Math.round(18 + 7.3 * count)));
    const span = items.map(() => 0);
    const measure = (id) => {
      const inner = kids[id].reduce((sum, kid) => sum + measure(kid), 0) + gapX * Math.max(0, kids[id].length - 1);
      span[id] = Math.max(own[id], inner);
      return span[id];
    };
    const place = items.map(() => ({ cx: 0, depth: 0 }));
    let deepest = 0;
    const put = (id, left, depth) => {
      place[id] = { cx: left + span[id] / 2, depth };
      deepest = Math.max(deepest, depth);
      const inner = kids[id].reduce((sum, kid) => sum + span[kid], 0) + gapX * Math.max(0, kids[id].length - 1);
      let x = left + (span[id] - inner) / 2;
      kids[id].forEach((kid) => {
        put(kid, x, depth + 1);
        x += span[kid] + gapX;
      });
    };
    let x = pad;
    roots.forEach((root) => {
      measure(root);
      put(root, x, 0);
      x += span[root] + gapX;
    });
    return {
      boxH,
      width: Math.max(pad * 2 + 46, x - gapX + pad),
      height: pad * 2 + (deepest + 1) * boxH + deepest * gapY,
      nodes: items.map((node, index) => Object.assign({}, node, {
        cx: place[index].cx, y: pad + place[index].depth * (boxH + gapY), w: own[index], chars: chars[index],
      })),
    };
  }

  function drawTree(svg, layout, look) {
    svg.setAttribute("viewBox", "0 0 " + layout.width + " " + layout.height);
    svg.setAttribute("width", layout.width);
    svg.setAttribute("height", layout.height);
    const edges = [];
    const boxes = [];
    for (const node of layout.nodes) {
      const style = look(node);
      if (!style) continue;
      if (node.parent !== null) {
        const parent = layout.nodes[node.parent];
        edges.push(s("line", { class: "edge" + (style.faint ? " is-faint" : ""), x1: parent.cx, y1: parent.y + layout.boxH, x2: node.cx, y2: node.y }));
      }
      const group = s("g", {});
      group.append(s("title", {}, node.full || node.label));
      group.append(s("rect", {
        class: "node " + style.classes, x: node.cx - node.w / 2, y: node.y, width: node.w, height: layout.boxH, rx: 4,
      }));
      const single = style.second === null;
      group.append(s("text", { class: style.faint ? "node__faint" : "", x: node.cx, y: node.y + (single ? 25 : 16), "text-anchor": "middle" },
        clip(node.label, node.chars + 1)));
      if (!single) {
        group.append(s("text", { class: style.secondClass, x: node.cx, y: node.y + 32, "text-anchor": "middle" },
          clip(style.second, node.chars + 1)));
      }
      boxes.push(group);
    }
    svg.replaceChildren(...edges, ...boxes);
  }

  /* Scroll a box sideways, and only as far as needed, so that the part of its content from
     `left` to `right` is in view. The page itself does not move. */
  function keepInView(box, left, right) {
    if (!box || box.scrollWidth <= box.clientWidth) return;
    const margin = 14;
    if (left - margin < box.scrollLeft) {
      box.scrollLeft = Math.max(0, left - margin);
    } else if (right + margin > box.scrollLeft + box.clientWidth) {
      box.scrollLeft = Math.min(right + margin - box.clientWidth, Math.max(0, left - margin));
    }
  }

  /* ------------------------------------------------------ pairs as boxes */

  /* Lay out the pairs of one picture. Every pair is a box with two parts: the first part on
     the left, the rest on the right. A part that is a pair is a pointer: the rest of a pair is
     drawn to its right, its first part below. A pair that is already in the picture is not
     drawn again; a second pointer to it is a line to the same box. Such a line goes over the
     top if the box is in the same row. A rest that points to a box in a row above, further to
     the right, with no box in between, is a line with one corner: this is how a list looks
     that shares the end of another list. Every other line runs along the left edge of the
     picture, so that it crosses no other box.
     `heap` is {nodes: [[id, first, rest], ...], names: [[id, label], ...]}; a part is
     ["a", text] or ["p", id]. From Week 13 on a box may be a stream: `heap.streams` lists the
     ids of these boxes, and the rest of a stream that has not been computed yet is the part
     ["w", "promise"]. */
  function layoutPairs(heap) {
    const CELL_H = 28;
    const GAP_X = 30;
    const GAP_Y = 32;
    const PAD = 12;
    const byId = new Map(heap.nodes.map((node) => [node[0], node]));
    const streams = new Set(heap.streams || []);
    const labels = new Map();
    heap.names.forEach(([id, label]) => {
      if (byId.has(id)) labels.set(id, labels.has(id) ? labels.get(id) + ", " + label : label);
    });
    const pointedAt = new Set();
    heap.nodes.forEach((node) => node.slice(1).forEach((part) => { if (part[0] === "p") pointedAt.add(part[1]); }));
    const widthOf = (part) => (part[0] === "p" ? 30 : Math.max(30, Math.round(12 + 7.3 * Math.min(part[1].length, 12))));
    const place = new Map();
    const links = [];     // {from, part: 0 | 1, to, tree: bool}
    const put = (id, col, row, cameFrom) => {
      place.set(id, { col, row, cameFrom });
      const node = byId.get(id);
      let last = row;
      const rest = node[2];
      if (rest[0] === "p" && byId.has(rest[1])) {
        const fresh = !place.has(rest[1]);
        if (fresh) last = Math.max(last, put(rest[1], col + 1, row, "left"));
        links.push({ from: id, part: 1, to: rest[1], tree: fresh });
      }
      const first = node[1];
      if (first[0] === "p" && byId.has(first[1])) {
        const fresh = !place.has(first[1]);
        if (fresh) last = Math.max(last, put(first[1], col, last + 1, "above"));
        links.push({ from: id, part: 0, to: first[1], tree: fresh });
      }
      return last;
    };
    let nextRow = 0;
    const start = (id) => { if (!place.has(id)) nextRow = put(id, 0, nextRow, null) + 1; };
    heap.names.forEach(([id]) => { if (byId.has(id) && !pointedAt.has(id)) start(id); });
    heap.names.forEach(([id]) => { if (byId.has(id)) start(id); });      // pairs in a cycle
    heap.nodes.forEach((node) => start(node[0]));

    // The lines to boxes that were already there. One corner is enough for a rest that points
    // up and to the right, if every place that the line passes is empty; any other line to
    // another row gets a lane of its own on the left.
    const taken = new Set();
    place.forEach((spot) => taken.add(spot.col + "," + spot.row));
    const oneCorner = (link) => {
      const from = place.get(link.from);
      const to = place.get(link.to);
      if (link.part !== 1 || to.row >= from.row || to.col <= from.col) return false;
      for (let col = from.col + 1; col <= to.col; col += 1) if (taken.has(col + "," + from.row)) return false;
      for (let row = to.row + 1; row < from.row; row += 1) if (taken.has(to.col + "," + row)) return false;
      return true;
    };
    let lanes = 0;
    const entries = new Map();
    links.forEach((link) => {
      if (link.tree) return;
      if (place.get(link.from).row === place.get(link.to).row) {
        link.kind = "arc";
        return;
      }
      link.kind = oneCorner(link) ? "elbow" : "bus";
      if (link.kind === "bus") link.lane = lanes++;
      link.entry = entries.get(link.to) || 0;
      entries.set(link.to, link.entry + 1);
    });
    links.forEach((link) => { if (link.kind === "bus" || link.kind === "elbow") link.entries = entries.get(link.to); });
    const arcFromLeft = new Set(links.filter((link) => link.kind === "arc"
      && place.get(link.from).col < place.get(link.to).col).map((link) => link.to));

    // A column is as wide as its widest box, and wide enough for the names above its boxes:
    // a long name must end before the name of the next box in the row begins.
    const nameShift = (id, w1) => (place.get(id).cameFrom === "above" ? w1 / 2 + 7 : arcFromLeft.has(id) ? 18 : 0);
    const colW = [];
    place.forEach((spot, id) => {
      const node = byId.get(id);
      const width = widthOf(node[1]) + widthOf(node[2]);
      const name = labels.get(id) || "";
      const named = name ? nameShift(id, widthOf(node[1])) + 7.3 * name.length + 10 - GAP_X : 0;
      colW[spot.col] = Math.max(colW[spot.col] || 0, width, Math.round(named));
    });
    const colX = [];
    let x = PAD + (lanes ? 6 * lanes + 6 : 0);
    colW.forEach((width, col) => { colX[col] = x; x += width + GAP_X; });
    const boxes = new Map();
    place.forEach((spot, id) => {
      const node = byId.get(id);
      const w1 = widthOf(node[1]);
      const w2 = widthOf(node[2]);
      boxes.set(id, {
        id, x: colX[spot.col], y: PAD + 16 + spot.row * (CELL_H + GAP_Y), w1, w2, h: CELL_H,
        first: node[1], rest: node[2], label: labels.get(id) || "", cameFrom: spot.cameFrom, row: spot.row, col: spot.col,
        arcFromLeft: arcFromLeft.has(id), stream: streams.has(id),
      });
    });
    return {
      boxes, links,
      width: Math.max(120, x - GAP_X + PAD + 40),
      height: PAD * 2 + 16 + nextRow * CELL_H + Math.max(0, nextRow - 1) * GAP_Y,
    };
  }

  function drawPairs(svg, layout, markerId, isNew) {
    svg.setAttribute("viewBox", "0 0 " + layout.width + " " + layout.height);
    svg.setAttribute("width", layout.width);
    svg.setAttribute("height", layout.height);
    const defs = s("defs", {});
    const marker = s("marker", { id: markerId, viewBox: "0 0 10 10", refX: 9, refY: 5, markerWidth: 7, markerHeight: 7, orient: "auto-start-reverse" });
    marker.append(s("path", { class: "pairs__head", d: "M 0 0 L 10 5 L 0 10 z" }));
    defs.append(marker);
    const lines = [];
    const groups = [];
    const clamp = (value, low, high) => Math.min(high, Math.max(low, value));
    for (const link of layout.links) {
      const from = layout.boxes.get(link.from);
      const to = layout.boxes.get(link.to);
      const x1 = link.part === 0 ? from.x + from.w1 / 2 : from.x + from.w1 + from.w2 / 2;
      const y1 = from.y + from.h / 2;
      const toW = to.w1 + to.w2;
      let d = "M " + x1 + " " + y1;
      if (link.tree && link.part === 1) {
        d += " L " + (to.x - 2) + " " + (to.y + to.h / 2);
      } else if (link.tree) {
        d += " L " + clamp(x1, to.x + 6, to.x + toW - 6) + " " + (to.y - 2);
      } else if (link.kind === "arc" && link.from === link.to) {
        // A part that points to its own box: a loop under the box, which leaves the dot
        // downwards and comes back up into the other part. The names stand above the box, so
        // the loop is clear of them, and it is too flat to reach the names of the next row.
        const x2 = link.part === 1 ? from.x + from.w1 / 2 : from.x + from.w1 + from.w2 / 2;
        const low = from.y + from.h + 17;
        d += " C " + x1 + " " + low + " " + x2 + " " + low + " " + x2 + " " + (from.y + from.h + 2);
      } else if (link.kind === "arc") {
        // The same row: go over the top, and arrive at the near end of the box.
        const x2 = from.col < to.col ? to.x + 8 : to.x + toW - 8;
        d += " Q " + (x1 + x2) / 2 + " " + (from.y - 34) + " " + x2 + " " + (to.y - 2);
      } else if (link.kind === "elbow") {
        // A row above, further right, nothing in between: go right, then up into the box.
        const x2 = to.x + toW / 2 + (link.entry - (link.entries - 1) / 2) * 9;
        d += " L " + x2 + " " + y1 + " L " + x2 + " " + (to.y + to.h + 2);
      } else {
        // Another row: leave the box, follow a lane on the left, and enter the other box.
        const lane = 5 + 6 * link.lane;
        if (link.part === 0 && from.col === 0) {
          d += " L " + lane + " " + y1;
        } else {
          const below = from.y + from.h + 6 + 3 * (link.lane % 3);
          d += " L " + x1 + " " + below + " L " + lane + " " + below;
        }
        const shift = (link.entry - (link.entries - 1) / 2) * 9;
        if (to.col === 0) {
          const y2 = to.y + to.h / 2 + shift;
          d += " L " + lane + " " + y2 + " L " + (to.x - 2) + " " + y2;
        } else {
          const under = to.y + to.h + 6 + 3 * (link.lane % 3);
          const x2 = to.x + toW / 2 + shift;
          d += " L " + lane + " " + under + " L " + x2 + " " + under + " L " + x2 + " " + (to.y + to.h + 2);
        }
      }
      lines.push(s("path", { class: "pairs__link", d, "marker-end": "url(#" + markerId + ")" }));
    }
    layout.boxes.forEach((box) => {
      const group = s("g", { class: "pairs__box" + (isNew(box.id) ? " is-new" : "") + (box.stream ? " is-stream" : "") });
      const part = (cell, x, width) => {
        // The rest of a stream that has not been computed yet is a grey part with the word promise.
        group.append(s("rect", { class: "pairs__cell" + (cell[0] === "w" ? " is-waiting" : ""), x, y: box.y, width, height: box.h, rx: box.stream ? 7 : 0 }));
        if (cell[0] === "p") group.append(s("circle", { class: "pairs__dot", cx: x + width / 2, cy: box.y + box.h / 2, r: 3.2 }));
        else {
          const look = { x: x + width / 2, y: box.y + box.h / 2 + 4, "text-anchor": "middle" };
          if (cell[0] === "w") look.class = "pairs__promise";
          const text = s("text", look, clip(cell[1], 12));
          if (cell[1].length > 12) text.append(s("title", {}, cell[1]));
          group.append(text);
        }
      };
      part(box.first, box.x, box.w1);
      part(box.rest, box.x + box.w1, box.w2);
      if (box.label) {
        // A pointer that comes from above arrives over the first part; the name stands beside it.
        const shift = box.cameFrom === "above" ? box.w1 / 2 + 7 : box.arcFromLeft ? 18 : 0;
        group.append(s("text", { class: "pairs__name", x: box.x + shift, y: box.y - 7 }, box.label));
      }
      groups.push(group);
    });
    svg.replaceChildren(defs, ...lines, ...groups);
  }

  /* ---------------------------------- lists, dictionaries, sets and objects */

  /* The picture of the objects of one step. Every list, dictionary or set is a block: the names
     that are bound to it stand above it, and its items follow in a row. A list has the position
     above each item, a dictionary has the key, and a set has neither. An item that is itself a
     list, a dictionary or a set is a dot, and a line leads from it along the left side of the
     picture to the block of that object. Two names of one object stand at one block: that is
     what the picture is for.
     An object of a class of the program is a block that begins with the name of its class,
     and has the name of each attribute above its value, as a dictionary has its keys. A class
     is such a block too; it begins with the words of its class statement. */
  const isKeyed = (kind) => kind === "dict" || kind === "instance" || kind === "class";

  function layoutObjects(picture) {
    const CELL_H = 28;
    const KEY_H = 22;
    const NAME_H = 17;
    const INDEX_H = 13;
    const GAP_Y = 18;
    const PAD = 12;
    const TITLE_CHARS = 34;     // the longest text in the box with the name of a class
    const drawn = new Set(picture.nodes.map((node) => node[0]));
    const labels = new Map();
    picture.names.forEach(([id, label]) => {
      if (drawn.has(id)) labels.set(id, labels.has(id) ? labels.get(id) + ", " + label : label);
    });
    const widthOf = (text) => Math.max(30, Math.round(12 + 7.3 * Math.min(text.length, 12)));
    // An object that the picture has no room for is shown as "…" where it is an item.
    const partOf = (part) => (part[0] === "o" && !drawn.has(part[1]) ? ["a", "…"] : part);
    let lanes = 0;
    picture.nodes.forEach(([, kind, items]) => {
      if (kind === "set") return;
      items.forEach((item) => { if (partOf(isKeyed(kind) ? item[1] : item)[0] === "o") lanes += 1; });
    });
    const left = PAD + (lanes ? 6 * lanes + 8 : 0);
    const blocks = new Map();
    const links = [];
    const entries = new Map();
    let y = PAD;
    let width = 120;
    picture.nodes.forEach(([id, kind, items, size, title]) => {
      const label = labels.get(id) || "";
      const cells = [];
      // The box with the name of the class, in front of the attributes.
      const titleW = title ? Math.round(14 + 7.3 * Math.min(title.length, TITLE_CHARS)) : 0;
      let x = left + titleW;
      items.forEach((item, index) => {
        const part = kind === "set" ? ["a", item] : partOf(isKeyed(kind) ? item[1] : item);
        const head = kind === "list" ? String(index) : isKeyed(kind) ? item[0] : "";
        const w = Math.max(part[0] === "o" ? 30 : widthOf(part[1]), isKeyed(kind) ? widthOf(head) : 0);
        cells.push({ x, w, part, head });
        if (part[0] === "o") {
          const entry = entries.get(part[1]) || 0;
          entries.set(part[1], entry + 1);
          links.push({ from: id, cell: cells.length - 1, to: part[1], lane: links.length, entry });
        }
        x += w;
      });
      if (size > items.length) {
        cells.push({ x, w: 30, part: ["a", "…"], head: "", rest: size - items.length });
        x += 30;
      }
      const empty = cells.length ? "" : title ? "no attributes"
        : "empty " + (kind === "dict" ? "dictionary" : kind);
      const headH = !cells.length ? 0 : kind === "list" ? INDEX_H : isKeyed(kind) ? KEY_H : 0;
      const cellsTop = y + (label ? NAME_H : 0) + headH;
      const right = cells.length ? x : left + (title ? titleW : 18);
      blocks.set(id, { id, kind, label, cells, empty, top: y, cellsTop, left, right, h: CELL_H, headH,
        title: title || "", titleW });
      width = Math.max(width, right + (empty ? 8 + 6.4 * empty.length : 0) + PAD, left + 7.3 * label.length + PAD);
      y = cellsTop + CELL_H + GAP_Y;
    });
    links.forEach((link) => { link.entries = entries.get(link.to); });
    return { blocks, links, width, height: y - GAP_Y + PAD };
  }

  /* `marksOf(id)` says what the current step did to an object: "new" if the step made it, or
     the set of the places of its items that the step changed. */
  function drawObjects(svg, layout, markerId, marksOf) {
    svg.setAttribute("viewBox", "0 0 " + layout.width + " " + layout.height);
    svg.setAttribute("width", layout.width);
    svg.setAttribute("height", layout.height);
    const defs = s("defs", {});
    const marker = s("marker", { id: markerId, viewBox: "0 0 10 10", refX: 9, refY: 5, markerWidth: 7, markerHeight: 7, orient: "auto-start-reverse" });
    marker.append(s("path", { class: "pairs__head", d: "M 0 0 L 10 5 L 0 10 z" }));
    defs.append(marker);
    // A pointer leaves its item downwards, follows a lane of its own on the left, and enters
    // the block of the object that it points to from the left.
    const lines = layout.links.map((link) => {
      const from = layout.blocks.get(link.from);
      const to = layout.blocks.get(link.to);
      const cell = from.cells[link.cell];
      const x1 = cell.x + cell.w / 2;
      const y1 = from.cellsTop + from.h / 2;
      const below = from.cellsTop + from.h + 5 + 3 * (link.lane % 3);
      const lane = 5 + 6 * link.lane;
      const spread = link.entries > 1 ? Math.min(7, 18 / (link.entries - 1)) : 0;
      const y2 = to.cellsTop + to.h / 2 + (link.entry - (link.entries - 1) / 2) * spread;
      const d = "M " + x1 + " " + y1 + " L " + x1 + " " + below + " L " + lane + " " + below
        + " L " + lane + " " + y2 + " L " + (to.left - 2) + " " + y2;
      return s("path", { class: "pairs__link", d, "marker-end": "url(#" + markerId + ")" });
    });
    const groups = [];
    layout.blocks.forEach((block) => {
      const marks = marksOf(block.id);
      const changed = (index) => marks !== "new" && marks.has(index);
      const group = s("g", { class: "objects__box" + (marks === "new" ? " is-new" : "") });
      const y = block.cellsTop;
      const words = (cell, x, yText) => {
        const text = s("text", { x, y: yText, "text-anchor": "middle" }, clip(cell.part[1], 12));
        if (cell.rest) text.append(s("title", {}, cell.rest + " more"));
        else if (cell.part[1].length > 12) text.append(s("title", {}, cell.part[1]));
        return text;
      };
      if (block.label) group.append(s("text", { class: "pairs__name", x: block.left, y: block.top + 12 }, block.label));
      if (block.title) {
        // The name of the class, in a box as high as the names and the values together.
        const top = y - block.headH;
        const height = block.h + block.headH;
        group.append(s("rect", { class: "pairs__cell objects__title", x: block.left, y: top, width: block.titleW, height }));
        const name = s("text", { class: "objects__class" + (block.kind === "class" ? " is-class" : ""),
          x: block.left + block.titleW / 2, y: top + height / 2 + 4, "text-anchor": "middle" }, clip(block.title, 34));
        if (block.title.length > 34) name.append(s("title", {}, block.title));
        group.append(name);
      }
      if (block.empty && block.title) {
        group.append(s("text", { class: "objects__index", x: block.right + 8, y: y + block.h / 2 + 4 }, block.empty));
      } else if (block.empty) {
        group.append(s("rect", { class: "pairs__cell", x: block.left, y, width: 18, height: block.h, rx: block.kind === "set" ? 9 : 0 }));
        group.append(s("text", { class: "objects__index", x: block.left + 26, y: y + block.h / 2 + 4 }, block.empty));
      } else if (block.kind === "set") {
        group.append(s("rect", { class: "pairs__cell", x: block.left, y, width: block.right - block.left, height: block.h, rx: 14 }));
        block.cells.forEach((cell, index) => {
          if (changed(index)) group.append(s("rect", { class: "objects__mark", x: cell.x + 4, y: y + 4, width: cell.w - 8, height: block.h - 8, rx: 6 }));
          group.append(words(cell, cell.x + cell.w / 2, y + block.h / 2 + 4));
        });
      } else {
        block.cells.forEach((cell, index) => {
          const mark = changed(index) ? " is-changed" : "";
          if (isKeyed(block.kind) && !cell.rest) {
            group.append(s("rect", { class: "pairs__cell objects__key" + mark, x: cell.x, y: y - block.headH, width: cell.w, height: block.headH }));
            const key = s("text", { x: cell.x + cell.w / 2, y: y - block.headH / 2 + 4, "text-anchor": "middle" }, clip(cell.head, 12));
            if (cell.head.length > 12) key.append(s("title", {}, cell.head));
            group.append(key);
          } else if (block.kind === "list" && !cell.rest) {
            group.append(s("text", { class: "objects__index", x: cell.x + cell.w / 2, y: y - 4, "text-anchor": "middle" }, cell.head));
          }
          group.append(s("rect", { class: "pairs__cell" + mark, x: cell.x, y, width: cell.w, height: block.h }));
          if (cell.part[0] === "o") group.append(s("circle", { class: "pairs__dot", cx: cell.x + cell.w / 2, cy: y + block.h / 2, r: 3.2 }));
          else group.append(words(cell, cell.x + cell.w / 2, y + block.h / 2 + 4));
        });
      }
      groups.push(group);
    });
    svg.replaceChildren(defs, ...lines, ...groups);
  }

  /* -------------------------------------------------------- trace figure */

  const FIT = 1.12;     // a tree of calls up to this many times as wide as its pane is scaled to fit
  const LONG = 45;      // a program with more lines than this is shown through a window

  class TraceFigure {
    constructor(mount, spec) {
      this.view = spec.view;
      this.key = spec.key;
      this.presets = spec.presets;
      this.given = spec.given || [];
      this.objects = spec.objects === "classes" ? "classes" : Boolean(spec.objects);
      this.editing = false;
      this.stepper = new Stepper(this.key, this.view === "tree" ? 650 : 850, () => this.render());
      this.build(mount);
      const start = spec.start === null || spec.start === undefined ? 0 : spec.start;
      this.load(this.presets[0].trace, 0, start);
    }

    build(mount) {
      const button = (label, title, action, extra) =>
        h("button", Object.assign({ type: "button", class: "btn", title, onclick: action }, extra || {}), label);
      this.presetButtons = this.presets.map((preset, index) =>
        h("button", {
          type: "button", class: "chip", "aria-pressed": "false",
          onclick: () => { this.leaveEdit(); this.load(preset.trace, index, 0); },
        }, preset.label));
      this.listing = h("ol", { class: "listing" });
      this.listingBox = h("div", { class: "code-scroll" }, this.listing);
      this.area = makeEditor(this.key + "-code", "Program to trace", "", null);
      this.area.hidden = true;
      this.area.addEventListener("run", () => this.retrace());
      this.editButton = button("Edit the program", "Change the code and trace it again", () => this.enterEdit());
      this.traceButton = button("Trace this program", "Run the edited code and record its steps",
        () => this.retrace(), { class: "btn btn--primary", hidden: true });
      this.cancelButton = button("Cancel", "Go back to the recorded run", () => this.leaveEdit(), { hidden: true });
      this.note = h("pre", { class: "errors", hidden: true });
      this.caption = h("p", { class: "caption", "aria-live": "polite" });

      let view;
      if (this.view === "tree") {
        this.svg = s("svg", { class: "tree", role: "img" });
        this.stats = h("p", { class: "tree-stats" });
        this.callsHead = h("h3", { text: "Calls" });
        view = h("div", { class: "pane" },
          this.callsHead,
          h("div", { class: "tree-scroll" }, this.svg),
          this.stats,
          h("ul", { class: "legend" },
            h("li", {}, h("span", { class: "swatch swatch--active" }), "waiting for its result"),
            h("li", {}, h("span", { class: "swatch" }), "returned; its value is on the second line"),
            h("li", {}, h("span", { class: "swatch swatch--repeat" }), "the same call as an earlier one")));
      } else {
        this.frames = h("div", { class: "frames" });
        this.table = h("div", { class: "table-scroll" });
        this.output = h("pre", { class: "output" });
        this.objectsSvg = s("svg", { class: "pairs objects", role: "img", "aria-label": "The objects that the names are bound to" });
        this.objectsNote = h("p", { class: "quiet" });
        this.objectsPane = h("div", { class: "pairs-pane", hidden: true },
          h("h3", { text: "Objects" }),
          h("div", { class: "tree-scroll" }, this.objectsSvg),
          this.objectsNote);
        this.pairsSvg = s("svg", { class: "pairs", role: "img", "aria-label": "The pairs that the names are bound to" });
        this.pairsNote = h("p", { class: "quiet" });
        this.pairsPane = h("div", { class: "pairs-pane", hidden: true },
          this.pairsHead = h("h3", { text: "Pairs" }),
          h("div", { class: "tree-scroll" }, this.pairsSvg),
          this.pairsNote);
        this.treesSvg = s("svg", { class: "tree tree--data", role: "img", "aria-label": "The trees that the names are bound to" });
        this.treesNote = h("p", { class: "quiet" });
        this.treesPane = h("div", { class: "pairs-pane", hidden: true },
          h("h3", { text: "Trees" }),
          h("div", { class: "tree-scroll" }, this.treesSvg),
          this.treesNote);
        this.tablePane = h("div", { class: "pane" }, h("h3", { text: "State table" }), this.table);
        this.outputHead = h("h3", { text: "Output" });
        view = h("div", { class: "pane" },
          h("h3", { text: "Frames" }), this.frames,
          this.objectsPane,
          this.pairsPane,
          this.treesPane,
          this.view === "table" ? this.tablePane : null,
          this.outputHead, this.output);
        this.sidePane = view;
      }

      this.root = h("div", { class: "bench figure figure--" + this.view },
        h("div", { class: "bench__bar" },
          h("span", { class: "tag", text: "Live figure" }),
          h("div", { class: "presets", role: "group", "aria-label": "Recorded runs" }, this.presetButtons)),
        this.stepper.bar,
        this.stage = h("div", { class: "stage" },
          h("div", { class: "pane" },
            h("h3", { text: "Program" }), this.listingBox, this.area,
            h("div", { class: "actions" }, this.editButton, this.traceButton, this.cancelButton),
            givenNote(this.given, this.view === "tree"
              ? "are not in the tree." : "are made without steps and frames of their own."),
            this.note),
          view),
        this.caption);
      mount.append(this.root);
      const refit = () => { this.fitListing(); this.fitTable(); this.render(); };
      window.addEventListener("resize", refit);
      const fold = mount.closest("details");
      if (fold) fold.addEventListener("toggle", refit);
    }

    /* The tree of the calls of one run. If every call is a call of one function, and its name
       has more than three letters, a box shows the arguments alone and the heading names the
       function: the tree then needs much less width. */
    callLayout(trace) {
      const called = new Set(trace.calls.map((call) => call.label.slice(0, call.label.indexOf("("))));
      const only = called.size === 1 && [...called][0].length > 3 ? [...called][0] : "";
      const layout = layoutTree(trace.calls.map((call) => Object.assign({}, call, {
        label: call.label.slice(only.length), full: call.label, second: call.raised ? "error" : (call.ret || ""),
      })), 22);
      return { layout, only };
    }

    /* A program with long lines gets more room. Beside frames, its column grows up to three
       fifths of the figure, unless the figure also draws pairs or a state table, which need
       their own width. A short program moves above its tree of calls if a good part of its
       longest line is hidden, or if a tree of the figure is too wide for its pane; a long
       program stays beside the tree, so that the current line and the tree can be seen
       together, and grows into the room that the tree does not need. */
    fitListing() {
      this.stage.style.gridTemplateColumns = "";
      this.root.classList.remove("figure--stacked");
      if (this.editing) return;
      const room = this.listingBox.clientWidth;
      const need = this.listing.scrollWidth;
      if (room <= 0) return;
      if (getComputedStyle(this.stage).gridTemplateColumns.split(" ").length < 2) return;
      if (this.view === "tree") {
        const treeRoom = this.svg.parentNode.clientWidth;
        const widest = Math.max(this.layout.width, ...this.presets.map((preset) => this.callLayout(preset.trace).layout.width));
        if ((this.sourceLines.length <= 12 || this.long) && (need > 1.3 * room || widest > FIT * treeRoom)) {
          this.root.classList.add("figure--stacked");
        } else if (need > room + 1 && widest + 16 < treeRoom) {
          // A long program stays beside its tree, and takes the room that the widest tree of
          // the figure leaves.
          const width = Math.min(need + 2, room + treeRoom - widest - 16);
          this.stage.style.gridTemplateColumns = "minmax(0, " + width + "px) minmax(0, 1fr)";
        }
      } else if (need <= room + 1) {
        return;
      } else if (this.view === "frames" && !(this.trace.heaps || []).length) {
        const style = getComputedStyle(this.stage);
        const total = this.stage.clientWidth - parseFloat(style.paddingLeft) - parseFloat(style.paddingRight)
          - parseFloat(style.columnGap);
        // A picture of objects keeps the width that its widest step needs.
        const picture = Math.max(0, ...(this.trace.objects || []).map((one) => layoutObjects(one).width));
        const share = Math.min(0.6, 1 - picture / total, (need + 2) / total);
        if (share * 11 > 5) {
          this.stage.style.gridTemplateColumns = "minmax(0, " + share + "fr) minmax(0, " + (1 - share) + "fr)";
        }
      }
    }

    /* A state table that is wider than the column of the frames gets a row of its own, as wide
       as the figure. It is measured with all the rows of the run, so that it does not move
       while the run is stepped through. */
    fitTable() {
      if (this.view !== "table") return;
      this.sidePane.insertBefore(this.tablePane, this.outputHead);
      this.tablePane.classList.remove("pane--wide");
      const last = this.trace.steps.length - 1;
      let widest = 0;
      for (const table of this.trace.loops) {
        this.table.replaceChildren(this.tableFor(table, last));
        widest = Math.max(widest, this.table.scrollWidth);
      }
      const room = this.table.clientWidth;
      if (room > 0 && widest > room) {
        this.stage.append(this.tablePane);
        this.tablePane.classList.add("pane--wide");
      }
    }

    load(trace, presetIndex, position) {
      this.trace = trace;
      const source = trace.source.replace(/\s+$/, "");
      this.sourceLines = source.split("\n");
      this.lineHtml = listingLines(source);
      /* A long program, such as an interpreter, is shown through a window that follows the
         current line. A wide tree of its calls then stands above it. */
      this.long = this.sourceLines.length > LONG;
      this.root.classList.toggle("figure--long", this.long);
      this.listingBox.scrollTop = 0;
      /* A program that raises or handles exceptions is described in those words. The figures
         of the weeks before speak of errors, as their notes do. */
      this.handles = /^\s*(try\s*:|raise\b|except\b)/m.test(source);
      this.stops = [];
      trace.steps.forEach((step, index) => {
        if (this.view !== "tree" || (step.e !== "line" && step.e !== "exception")) this.stops.push(index);
      });
      if (this.view === "tree") {
        const made = this.callLayout(trace);
        this.layout = made.layout;
        this.callsHead.replaceChildren(...(made.only ? ["Calls of ", h("code", { text: made.only })] : ["Calls"]));
        this.byStart = new Map(trace.calls.map((node) => [node.start, node]));
        this.byEnd = new Map(trace.calls.filter((node) => node.end !== null).map((node) => [node.end, node]));
      }
      this.presetButtons.forEach((chip, index) => chip.setAttribute("aria-pressed", String(index === presetIndex)));
      this.stepper.reset(this.stops.length, position);
      this.render();          // puts the listing in place, so that it can be measured
      this.fitListing();
      this.fitTable();
      this.render();
    }

    enterEdit() {
      this.editing = true;
      setCode(this.area, this.trace.source);
      this.setEditControls();
      this.render();
      Runtime.warm();
    }

    leaveEdit() {
      if (!this.editing) return;
      this.editing = false;
      this.note.hidden = true;
      this.setEditControls();
      this.render();
    }

    setEditControls() {
      this.area.hidden = !this.editing;
      this.listingBox.hidden = this.editing;
      this.editButton.hidden = this.editing;
      this.traceButton.hidden = this.cancelButton.hidden = !this.editing;
      this.stepper.lock(this.editing);
    }

    async retrace() {
      if (!this.editing || this.traceButton.disabled) return;
      this.traceButton.disabled = true;
      this.note.hidden = true;
      this.caption.textContent = "Tracing the program…";
      const reply = await Runtime.call("trace", {
        source: this.area.value, max_steps: 1500, given: this.given, objects: this.objects,
      }, 15000);
      this.traceButton.disabled = false;
      let problem = null;
      if (reply.timeout) problem = "Python did not answer within 15 seconds and was restarted.";
      else if (reply.failure) problem = failureText(reply);
      else if (reply.result.steps.length === 0) problem = reply.result.error;
      if (problem !== null) {
        this.note.textContent = problem;
        this.note.hidden = false;
        this.caption.textContent = "The program was not traced.";
        return;
      }
      this.editing = false;
      this.setEditControls();
      this.load(reply.result, null, 0);
    }

    render() {
      const index = this.stops[this.stepper.pos];
      const step = this.trace.steps[index];
      /* A line at which a generator waits keeps a mark of its own. */
      const waits = new Set((step.frames || []).filter((frame) => frame.waits !== undefined).map((frame) => frame.waits));
      this.listing.replaceChildren(...this.lineHtml.map((line, number) =>
        h("li", { class: number + 1 === step.line ? "is-current" : waits.has(number + 1) ? "is-waiting" : null, html: line || " " })));
      if (this.long) this.followLine();
      if (this.view === "tree") this.renderTree(index);
      else this.renderState(step, index);
      this.caption.replaceChildren(...this.describe(step, index));
    }

    /* Move the window of a long listing, and not the page, so that the current line is in
       view with a few lines around it. */
    followLine() {
      const box = this.listingBox;
      const line = this.listing.querySelector("li.is-current");
      if (!line || box.scrollHeight <= box.clientHeight) return;
      const frame = box.getBoundingClientRect();
      const mark = line.getBoundingClientRect();
      if (frame.height <= 0) return;
      const margin = Math.min(3 * mark.height, frame.height / 4);
      if (mark.top < frame.top + margin || mark.bottom > frame.bottom - margin) {
        box.scrollTop += (mark.top + mark.height / 2) - (frame.top + frame.height / 2);
      }
    }

    describe(step, index) {
      const code = (text) => h("code", { text });
      if (this.view === "tree" && step.e === "call" && !step.gen) {
        const node = this.byStart.get(index);
        const parent = node.parent === null ? null : this.trace.calls[node.parent];
        return parent ? [code(parent.label), " calls ", code(node.label), "."]
          : ["The program calls ", code(node.label), "."];
      }
      if (this.view === "tree" && step.e === "return" && !step.gen) {
        const node = this.byEnd.get(index);
        if (node.raised) {
          return this.handles ? [code(node.label), " ends without a value, because of an exception."]
            : [code(node.label), " stops because of an error."];
        }
        return [code(node.label), " returns ", code(node.ret), "."];
      }
      const owner = (step.frames || []).filter((frame) => frame.id === step.fid).map((frame) => frame.title)[0] || "";
      switch (step.e) {
        case "line":
          return ["Next to run: line " + step.line + ", ", code(this.sourceLines[step.line - 1].trim()), "."];
        case "call":
          return [code(step.label), step.gen ? " begins to run, because its first value is needed. A new frame holds its arguments."
            : " is called. A new frame holds its arguments."].concat(
            !step.parent ? [] : step.parent === "Global" ? [" Its parent is the global frame."]
              : [" Its parent is " + step.parent + ", the frame in which the function was created."]);
        case "yield":
          return [code(owner), " yields ", code(step.ret), " and waits at line " + step.line
            + ". Its frame keeps its names and its place."];
        case "resume":
          return [code(owner), " goes on at line " + step.line + ", where it waited, because its next value is needed."];
        case "return":
          if (step.raised && this.handles) {
            return [code(owner), " ends without a value. The exception goes on to its caller."];
          }
          return step.raised ? [code(owner), " stops because of the error."]
            : (step.gen && step.ret === "None" ? [code(owner), " ends: it has no more values"]
              : [code(owner), " returns ", code(step.ret)]).concat(step.kept
              ? ". Its frame stays in the picture: a function was created in it."
              : ". Its frame is no longer needed.");
        case "exception": {
          if (!this.handles) return [code(step.exc)];
          const before = index > 0 ? this.trace.steps[index - 1] : null;
          if (before && before.e === "return" && before.raised) {
            return ["The exception arrives in ", owner === "Global frame" ? "the global frame" : code(owner),
              ", at line " + step.line + "."];
          }
          return ["Line " + step.line + " raises an exception: ", code(step.exc), "."];
        }
        case "error":
          return ["The program stopped with an error."];
        case "limit":
          return ["Stopped after " + this.trace.max_steps + " steps. If a loop never ends, check that its body changes something the condition depends on."];
        default:
          return ["The program has finished."];
      }
    }

    renderState(step, index) {
      const previous = this.stepper.pos > 0 ? this.trace.steps[this.stops[this.stepper.pos - 1]] : null;
      const before = new Map();
      if (previous) {
        for (const frame of previous.frames) {
          for (const [name, text] of frame.vars) before.set(frame.id + ":" + name, text);
        }
      }
      this.frames.replaceChildren(...step.frames.map((frame) => {
        const rows = frame.vars.map(([name, text, kind]) => {
          const changed = previous !== null && before.get(frame.id + ":" + name) !== text;
          const classes = [kind === "function" ? "is-function" : "", changed ? "is-changed" : ""].join(" ").trim();
          return [h("dt", { text: name }), h("dd", { class: classes || null }, h("span", { text }))];
        });
        const returning = step.e === "return" && frame.id === step.fid && !step.raised;
        const result = returning ? step.ret : frame.done ? frame.ret : undefined;
        const yielding = step.e === "yield" && frame.id === step.fid;
        return h("div", { class: "frame" + (frame.id === step.fid ? " is-active" : "") + (frame.done ? " is-returned" : "")
          + (frame.waits !== undefined ? " is-waiting" : "") },
          h("div", { class: "frame__title" },
            frame.tag ? h("span", { class: "frame__tag", text: frame.tag + ": " }) : null,
            frame.title,
            frame.parent ? h("span", { class: "frame__parent", text: " [parent=" + frame.parent + "]" }) : null),
          rows.length ? h("dl", { class: "bindings" }, rows) : h("p", { class: "quiet", text: "No names yet." }),
          result !== undefined
            ? h("p", { class: "frame__return" }, "Return value ", h("code", { text: result })) : null,
          yielding ? h("p", { class: "frame__return" }, "Yields ", h("code", { text: step.ret })) : null,
          frame.waits !== undefined
            ? h("p", { class: "frame__return frame__wait", text: "Waits at line " + frame.waits + "." }) : null);
      }));

      this.renderObjects(step, previous);
      this.renderPairs(step, previous);
      this.renderTrees(step, previous);
      if (this.view === "table") this.renderTable(index);

      const printed = this.trace.stdout.slice(0, step.out);
      if (step.e === "error") {
        this.output.replaceChildren(printed, h("span", { class: "output__error", text: this.trace.error }));
      } else if (printed) {
        this.output.replaceChildren(printed);
      } else {
        this.output.replaceChildren(h("span", { class: "quiet", text: "Nothing printed yet." }));
      }
    }

    /* The lists, dictionaries and sets that the names of this step are bound to, and what the
       step did to them: an object that it made is marked, and so is an item that it changed. */
    renderObjects(step, previous) {
      const pictures = this.trace.objects;
      this.objectsPane.hidden = !pictures;
      if (!pictures) return;
      const picture = step.obj === undefined ? null : pictures[step.obj];
      this.objectsSvg.style.display = picture ? "" : "none";
      if (!picture) {
        const ofClasses = pictures.some((one) => one.nodes.some((node) => node[1] === "instance" || node[1] === "class"));
        this.objectsNote.textContent = ofClasses ? "No name is bound to an object yet."
          : "No name is bound to a list, a dictionary or a set yet.";
        return;
      }
      const before = previous === null ? null
        : new Map((previous.obj === undefined ? [] : pictures[previous.obj].nodes).map((node) => [node[0], node]));
      const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
      const marksOf = (id) => {
        const marks = new Set();
        if (before === null) return marks;
        if (!before.has(id)) return "new";
        const [, kind, items] = picture.nodes.find((node) => node[0] === id);
        const old = before.get(id)[2];
        items.forEach((item, index) => {
          if (kind === "list" ? !(index < old.length && same(old[index], item))
            : isKeyed(kind) ? !old.some((other) => same(other, item))
              : !old.includes(item)) marks.add(index);
        });
        return marks;
      };
      const layout = layoutObjects(picture);
      drawObjects(this.objectsSvg, layout, this.key + "-pointer", marksOf);
      // A picture that is a little wider than its pane is drawn smaller, by the same factor at
      // every step of the run: the widest picture of the run decides.
      if (this.trace.objectsWidth === undefined) {
        this.trace.objectsWidth = Math.max(...pictures.map((one) => layoutObjects(one).width));
      }
      const room = this.objectsSvg.parentNode.clientWidth;
      const widest = this.trace.objectsWidth;
      if (room > 0 && widest > room && widest <= FIT * room) {
        this.objectsSvg.setAttribute("width", layout.width * room / widest);
        this.objectsSvg.setAttribute("height", layout.height * room / widest);
      }
      const kinds = new Set(picture.nodes.map((node) => node[1]));
      const points = picture.nodes.some(([, kind, items]) => kind !== "set"
        && items.some((item) => (isKeyed(kind) ? item[1] : item)[0] === "o"));
      this.objectsNote.textContent = [
        kinds.has("list") ? "A row of boxes is a list, with the positions above its items." : "",
        kinds.has("dict") ? "A dictionary has its keys above its values." : "",
        kinds.has("set") ? "A rounded box is a set." : "",
        kinds.has("instance") ? "A row that begins with the name of a class is an object of that class, with the names of its attributes above their values." : "",
        kinds.has("class") ? "A row that begins with the word class is the class itself, with the attributes that all its objects share." : "",
        "Names that stand at the same object are bound to one object, not to two equal ones.",
        points ? "A dot points to another object." : "",
        picture.more ? "Only the first " + picture.nodes.length + " objects are drawn." : "",
      ].filter(Boolean).join(" ");
    }

    /* The pairs that the names of this step are bound to, as boxes with two parts. */
    renderPairs(step, previous) {
      const heaps = this.trace.heaps || [];
      this.pairsPane.hidden = heaps.length === 0;
      if (heaps.length === 0) return;
      const heap = step.heap === undefined ? null : heaps[step.heap];
      this.pairsSvg.style.display = heap ? "" : "none";
      // From Week 13 on a box may be a stream. The heading says what the figure holds.
      const hasStreams = heaps.some((one) => (one.streams || []).length > 0);
      const hasPairs = heaps.some((one) => one.nodes.length > (one.streams || []).length);
      this.pairsHead.textContent = hasStreams ? (hasPairs ? "Pairs and streams" : "Streams") : "Pairs";
      if (!heap) {
        this.pairsNote.textContent = hasStreams && !hasPairs ? "No name is bound to a stream yet." : "No name is bound to a pair yet.";
        return;
      }
      const before = previous && previous.heap !== undefined ? new Set(heaps[previous.heap].nodes.map((node) => node[0])) : null;
      const isNew = (id) => (before === null ? previous !== null : !before.has(id));
      drawPairs(this.pairsSvg, layoutPairs(heap), this.key + "-arrow", isNew);
      const streamWords = "A box with round corners is a stream: its first item is on the left, its rest on the right. "
        + "The word promise on grey stands for a rest that has not been computed yet; once it has been computed, a dot points to it.";
      const pairWords = "A box is a pair: its first part is on the left, its rest on the right. A dot points to another pair.";
      this.pairsNote.textContent = (hasStreams ? (hasPairs ? pairWords + " " + streamWords : streamWords) : pairWords)
        + (heap.more ? " Only the first " + heap.nodes.length + (hasStreams ? " boxes are drawn." : " pairs are drawn.") : "");
    }

    /* The trees that the names of this step are bound to. A box holds the label of a tree, and
       the branches of the tree hang below it. A name stands above the tree that it is bound to.
       The trees that the current frame names have a thick border, and the trees that the frames
       of waiting calls name are tinted. */
    renderTrees(step, previous) {
      const forests = this.trace.forests || [];
      this.treesPane.hidden = forests.length === 0;
      if (forests.length === 0) return;
      const forest = step.forest === undefined ? null : forests[step.forest];
      this.treesSvg.style.display = forest ? "" : "none";
      if (!forest) {
        this.treesNote.textContent = "No name is bound to a tree yet.";
        return;
      }
      const globals = step.frames.filter((frame) => frame.title === "Global frame").map((frame) => frame.id);
      const calls = new Set(step.frames.filter((frame) => !frame.done && frame.title !== "Global frame").map((frame) => frame.id));
      const current = step.fid === null || step.fid === undefined ? globals[0] : step.fid;
      const namesOf = new Map();    // number of a tree -> Map(name -> is it a name of the current frame?)
      const waits = new Set();      // the numbers of the trees that the frame of a call names
      /* A tree that is an item of a list is named by its place, `trees[0]`. Such a name is
         shown in the lighter colour and marks nothing: the borders are for the names. */
      let items = false;
      forest.names.forEach(([tree, name, frame, item]) => {
        if (!namesOf.has(tree)) namesOf.set(tree, new Map());
        namesOf.get(tree).set(name, namesOf.get(tree).get(name) || (frame === current && !item));
        if (calls.has(frame) && !item) waits.add(tree);
        if (item) items = true;
      });
      const before = previous && previous.forest !== undefined ? new Set(forests[previous.forest].nodes.map((node) => node[2])) : null;
      const isNew = (tree) => (before === null ? previous !== null : !before.has(tree));
      const layout = layoutTree(forest.nodes.map((node, id) => ({ id, parent: node[0], label: node[1], tree: node[2] })), 14);
      const isNow = (node) => namesOf.has(node.tree) && [...namesOf.get(node.tree).values()].some(Boolean);
      drawTree(this.treesSvg, layout, (node) => ({
        classes: (isNow(node) ? "is-active is-now" : waits.has(node.tree) ? "is-active" : "") + (isNew(node.tree) ? " is-new" : ""),
        second: null,
      }));
      // Room above the trees for the names of the roots.
      const top = 12;
      let leftmost = 0;     // where the longest name on the left side of a box begins
      for (const node of layout.nodes) {
        const names = namesOf.get(node.tree);
        if (!names) continue;
        // The line from the parent arrives at the middle of the box; the names stand on the
        // side of the box from which that line does not come.
        const parent = node.parent === null ? null : layout.nodes[node.parent];
        const right = parent !== null && parent.cx < node.cx;
        const text = s("text", parent === null
          ? { class: "tree__name", x: node.cx - node.w / 2, y: node.y - 5 }
          : { class: "tree__name", x: node.cx + (right ? 7 : -7), y: node.y - 5, "text-anchor": right ? "start" : "end" });
        [...names.entries()].sort((a, b) => Number(b[1]) - Number(a[1])).forEach(([name, mine], index) => {
          text.append(s("tspan", { class: mine ? "" : "is-faint" }, (index ? ", " : "") + name));
        });
        this.treesSvg.append(text);
        if (parent !== null && !right) {
          leftmost = Math.min(leftmost, node.cx - 7 - 7.4 * [...names.keys()].join(", ").length - 2);
        }
      }
      // A name that begins left of the picture gets the room that it needs.
      this.treesSvg.setAttribute("viewBox", leftmost + " " + -top + " " + (layout.width - leftmost) + " " + (layout.height + top));
      this.treesSvg.setAttribute("width", layout.width - leftmost);
      this.treesSvg.setAttribute("height", layout.height + top);
      const now = layout.nodes.find(isNow);
      if (now) keepInView(this.treesSvg.parentNode, now.cx - now.w / 2, now.cx + now.w / 2);
      this.treesNote.textContent = "A box is a tree, shown by its label; its branches hang below it. "
        + "A thick border marks the trees that the names of the current frame are bound to."
        + (items ? " A tree that is an item of a list is named by its place in the list." : "")
        + (forest.more ? " Only the first " + forest.nodes.length + " boxes are drawn." : "");
    }

    renderTable(index) {
      const started = this.trace.loops.filter((table) => table.rows[0].step <= index);
      const table = started[started.length - 1];
      if (!table) {
        this.table.replaceChildren(h("p", {
          class: "quiet",
          text: this.trace.loops.length ? "The table starts when the loop is reached."
            : "This run reaches no loop.",
        }));
        return;
      }
      this.table.replaceChildren(this.tableFor(table, index));
    }

    /* The state table of one loop, with the rows that exist at the step `index`. */
    tableFor(table, index) {
      /* A while statement: the last column is the value of its condition. A for statement:
         the last column is the next item, to which the header binds its names. */
      const isFor = table.kind === "for";
      const rows = table.rows.filter((row) => row.step <= index);
      const body = rows.map((row, number) => {
        const known = row.cond_step !== null && index >= row.cond_step;
        const ends = known && row.cond === "False";
        let last = "…";
        if (known) last = !isFor ? row.cond : (row.cond === "True" ? row.item : (ends ? "no item is left" : row.cond));
        return h("tr", { class: number === rows.length - 1 ? "is-latest" : null },
          h("th", { scope: "row", text: row.label }),
          table.columns.map((name) => h("td", { text: name in row.values ? row.values[name] : "" })),
          h("td", { class: ends ? "is-false" : null, text: last }),
          h("td", { class: "state__note", text: ends ? "the loop ends" : "" }));
      });
      const where = table.frame === "Global frame" ? "the global frame" : h("code", { text: table.frame });
      return h("table", { class: "state" },
        h("caption", {}, h("code", { text: (isFor ? "for " : "while ") + table.test }), " in ", where),
        h("thead", {}, h("tr", {},
          h("td", {}),
          table.columns.map((name) => h("th", { scope: "col", text: name })),
          h("th", { scope: "col", text: isFor ? "next " + table.target : table.test + " ?" }),
          h("td", { class: "state__note" }))),
        h("tbody", {}, body));
    }

    renderTree(index) {
      const counts = new Map();
      let started = 0;
      drawTree(this.svg, this.layout, (node) => {
        if (node.start > index) return null;
        started += 1;
        const key = node.key || node.label;
        const count = (counts.has(key) ? counts.get(key)[1] : 0) + 1;
        counts.set(key, [node.full || node.label, count]);
        const done = node.end !== null && index >= node.end;
        const now = node.start === index || node.end === index;
        return {
          classes: (done ? "is-done" : "is-active") + (count > 1 ? " is-repeat" : "") + (now ? " is-now" : ""),
          second: done ? (node.raised ? "error" : node.ret) : "…",
          secondClass: done ? "node__value" : "node__wait",
        };
      });
      // A tree that is a little too wide for its pane is drawn a little smaller, so that it fits.
      const paneWidth = this.svg.parentNode.clientWidth;
      if (paneWidth > 0 && this.layout.width > paneWidth && this.layout.width <= FIT * paneWidth) {
        this.svg.setAttribute("width", paneWidth);
        this.svg.setAttribute("height", Math.round(this.layout.height * paneWidth / this.layout.width));
      }
      const current = this.layout.nodes.find((node) => node.start === index || node.end === index);
      if (current) keepInView(this.svg.parentNode, current.cx - current.w / 2, current.cx + current.w / 2);
      const total = this.layout.nodes.length;
      this.svg.setAttribute("aria-label", "Tree of calls. " + started + " of " + total + " calls have been made.");
      if (!total) {
        this.stats.textContent = "This program calls no function of its own.";
        return;
      }
      const repeats = [...counts.values()].filter((entry) => entry[1] > 1).sort((a, b) => b[1] - a[1]).slice(0, 3);
      this.stats.textContent = "Calls so far: " + started + " of " + total + "." +
        (repeats.length ? " Made more than once: " +
          repeats.map((entry) => entry[0] + " " + entry[1] + " times").join(", ") + "." : "");
    }
  }

  /* --------------------------------------------------- expression figure */

  class EvalFigure {
    constructor(mount, spec) {
      this.key = spec.key;
      this.setup = spec.setup;
      this.expand = spec.expand;
      this.given = spec.given || [];
      this.presets = spec.presets;
      this.stepper = new Stepper(this.key, 1100, () => this.render());
      this.build(mount);
      this.load(this.presets[0].run, 0, spec.start || 0);
      window.addEventListener("resize", () => this.fit());
    }

    /* A tree or a line of the evaluation that is wider than its pane gets the whole width of
       the figure: the tree then stands above the lines, not beside them. */
    fit() {
      this.root.classList.remove("figure--stacked");
      if (!this.layout) return;
      const treeRoom = this.svg.parentNode.clientWidth || 480;
      const linesRoom = this.lines.parentElement.clientWidth || 400;
      const longest = Math.max(0, ...this.run.steps.map((step) => (step.end ? 0 : step.text.length)));
      this.root.classList.toggle("figure--stacked", this.layout.width > treeRoom || 24 + 8.2 * longest > linesRoom);
    }

    build(mount) {
      this.presetButtons = this.presets.map((preset, index) =>
        h("button", {
          type: "button", class: "chip", "aria-pressed": "false",
          onclick: () => this.load(preset.run, index, 0),
        }, preset.label));
      this.svg = s("svg", { class: "tree", role: "img" });
      this.treePane = h("div", { class: "pane" },
        h("h3", { text: "Expression tree" }),
        h("div", { class: "tree-scroll" }, this.svg),
        h("ul", { class: "legend" },
          h("li", {}, h("span", { class: "swatch swatch--active" }), "not evaluated yet"),
          h("li", {}, h("span", { class: "swatch" }), "evaluated; its value is on the second line"),
          h("li", {}, h("span", { class: "swatch swatch--skipped" }), "never evaluated")));
      this.lines = h("ol", { class: "film" });
      this.output = h("pre", { class: "output" });
      this.outputBlock = h("div", { class: "pane" }, h("h3", { text: "Output" }), this.output);
      this.input = h("input", {
        type: "text", id: this.key + "-expression", class: "answer answer--wide", autocomplete: "off",
        autocapitalize: "off", spellcheck: "false", "aria-label": "Expression to evaluate",
      });
      this.input.addEventListener("focus", () => Runtime.warm(), { once: true });
      this.evaluateButton = h("button", { type: "submit", class: "btn" }, "Evaluate");
      this.note = h("pre", { class: "errors", hidden: true });
      this.caption = h("p", { class: "caption", "aria-live": "polite" });
      const form = h("form", {
        class: "console",
        onsubmit: (event) => { event.preventDefault(); this.evaluate(); },
      }, h("label", { for: this.input.id, class: "hint", text: "Try another expression" }), this.input, this.evaluateButton);
      this.root = h("div", { class: "bench figure figure--eval" + (this.expand ? " figure--film" : "") },
        h("div", { class: "bench__bar" },
          h("span", { class: "tag", text: "Live figure" }),
          h("div", { class: "presets", role: "group", "aria-label": "Recorded evaluations" }, this.presetButtons)),
        this.stepper.bar,
        h("div", { class: "stage" },
          this.expand ? null : this.treePane,
          h("div", { class: "pane" },
            h("h3", { text: this.expand ? "Substitution model" : "Evaluation" }),
            h("div", { class: "code-scroll" }, this.lines),
            this.setup.trim() ? h("details", { class: "given" },
              h("summary", { text: "Definitions in use" }),
              h("div", { class: "code-scroll" }, staticListing(this.setup))) : null,
            givenNote(this.given, "are applied in one step."),
            this.outputBlock,
            form, this.note)),
        this.caption);
      mount.append(this.root);
    }

    load(run, presetIndex, position) {
      this.run = run;
      if (run.nodes.length) {
        /* The second line of a node will hold its value, or the words "not evaluated". */
        const second = new Map();
        for (const step of run.steps) {
          for (const [id, value] of step.marks) second.set(id, value);
          for (const id of step.skip) if (!second.has(id)) second.set(id, "not evaluated");
        }
        this.layout = layoutTree(run.nodes.map((node) => Object.assign({}, node, { second: node.quiet ? "" : (second.get(node.id) || "") })), 26);
      } else {
        this.layout = null;
      }
      this.treePane.hidden = this.layout === null;
      this.root.classList.toggle("figure--film", this.layout === null);
      this.fit();
      this.outputBlock.hidden = !run.stdout;
      this.presetButtons.forEach((chip, index) => chip.setAttribute("aria-pressed", String(index === presetIndex)));
      this.stepper.reset(run.steps.length, position);
      this.render();
    }

    async evaluate() {
      const expression = this.input.value.trim();
      if (!expression || this.evaluateButton.disabled) return;
      this.evaluateButton.disabled = true;
      this.note.hidden = true;
      const reply = await Runtime.call("evaluation", { setup: this.setup, expression, expand: this.expand, given: this.given }, 10000);
      this.evaluateButton.disabled = false;
      let problem = null;
      if (reply.timeout) problem = "Python did not answer within 10 seconds and was restarted.";
      else if (reply.failure) problem = failureText(reply);
      else if (reply.result.steps.length === 0) problem = reply.result.error;
      if (problem !== null) {
        this.note.textContent = problem.replace(/\s+$/, "");
        this.note.hidden = false;
        return;
      }
      this.load(reply.result, null, 0);
    }

    render() {
      const run = this.run;
      const pos = this.stepper.pos;
      const step = run.steps[pos];
      const rows = [];
      for (let index = 0; index <= pos; index += 1) {
        const entry = run.steps[index];
        if (entry.end) continue;
        const next = index < pos ? run.steps[index + 1] : null;
        let mark = null;
        let kind = "";
        if (index === pos && entry.now) { mark = entry.now; kind = "is-result"; }
        else if (index === pos - 1 && next && next.was && !next.end) { mark = next.was; kind = "is-redex"; }
        else if (index === pos - 1 && run.steps[pos].end && entry.now) { mark = entry.now; kind = "is-result"; }
        const text = entry.text;
        const line = h("li", { class: index === pos || (run.steps[pos].end && index === pos - 1) ? "is-latest" : null });
        if (mark) line.append(text.slice(0, mark[0]), h("span", { class: kind, text: text.slice(mark[0], mark[1]) }), text.slice(mark[1]));
        else line.append(text);
        rows.push(line);
      }
      this.lines.replaceChildren(...rows);
      const box = this.lines.parentElement;
      box.scrollTop = box.scrollHeight;

      if (this.layout) {
        const valued = new Map();
        const skipped = new Set();
        const now = new Set();
        for (let index = 0; index <= pos; index += 1) {
          for (const [id, text] of run.steps[index].marks) {
            valued.set(id, text);
            if (index === pos) now.add(id);
          }
          for (const id of run.steps[index].skip) skipped.add(id);
        }
        let done = 0;
        drawTree(this.svg, this.layout, (node) => {
          const isSkipped = skipped.has(node.id) && !valued.has(node.id);
          const isDone = valued.has(node.id);
          if (isDone) done += 1;
          if (node.quiet) {
            return { classes: "is-leaf" + (isSkipped ? " is-skipped" : ""), second: null, faint: isSkipped };
          }
          return {
            classes: (isSkipped ? "is-skipped" : isDone ? "is-done" : "is-active") + (now.has(node.id) ? " is-now" : ""),
            second: isSkipped ? "not evaluated" : isDone ? (valued.get(node.id) || "function") : "…",
            secondClass: isSkipped ? "node__wait" : isDone ? "node__value" : "node__wait",
            faint: isSkipped,
          };
        });
        this.svg.setAttribute("aria-label", "Expression tree of " + run.expression + ". " + done + " subexpressions have a value.");
        const current = this.layout.nodes.find((node) => now.has(node.id));
        if (current) keepInView(this.svg.parentNode, current.cx - current.w / 2, current.cx + current.w / 2);
      }

      const printed = run.stdout.slice(0, step.out);
      if (printed) this.output.replaceChildren(printed);
      else this.output.replaceChildren(h("span", { class: "quiet", text: "Nothing printed yet." }));
      const parts = codeText(step.note || "");
      if (step.end && run.error) parts.push(" ", h("code", { text: run.error.trim().split("\n").pop() }));
      this.caption.replaceChildren(...parts);
    }
  }

  /* ---------------------------------------------------------- examples */

  function pill(ok) {
    return h("span", { class: "pill pill--" + (ok ? "pass" : "fail"), text: ok ? "pass" : "fail" });
  }

  function examplesTable(examples) {
    return h("table", { class: "checks" },
      h("thead", {}, h("tr", {},
        h("th", { scope: "col", text: "Example" }), h("th", { scope: "col", text: "Expected" }),
        h("th", { scope: "col", text: "Your result" }), h("th", { scope: "col", "aria-label": "Verdict" }))),
      h("tbody", {}, examples.map((example) => {
        const ran = example.ok === true || example.ok === false;
        return h("tr", {},
          h("td", {}, h("code", { text: example.source })),
          h("td", {}, h("code", { text: example.want === "" ? "(nothing)" : example.want })),
          h("td", {}, ran ? h("code", { text: example.got === "" ? "(nothing)" : example.got })
            : h("span", { class: "quiet", text: "not run yet" })),
          h("td", {}, ran ? pill(example.ok) : null));
      })));
  }

  function showError(node, text) {
    node.textContent = text.replace(/\s+$/, "");
    node.hidden = false;
  }

  /* An interactive prompt that evaluates one line after the code of an editor. */
  function makeConsole(id, placeholder, source, context) {
    const line = h("input", {
      type: "text", id, class: "answer answer--wide", autocomplete: "off",
      autocapitalize: "off", spellcheck: "false", placeholder,
    });
    line.addEventListener("focus", () => Runtime.warm(), { once: true });
    const log = h("pre", { class: "console__log", "aria-live": "polite" },
      h("span", { class: "quiet", text: "Type an expression that uses your code, as at the interactive prompt." }));
    const entries = [];
    const form = h("form", {
      class: "console",
      onsubmit: async (event) => {
        event.preventDefault();
        const text = line.value.trim();
        if (!text) return;
        const reply = await Runtime.call("evaluate", { source: source(), line: text, context }, 5000);
        let shown;
        if (reply.timeout) shown = "Stopped: this ran for too long.";
        else if (reply.failure) shown = failureText(reply);
        else shown = (reply.result.stdout + (reply.result.error || "")).replace(/\s+$/, "");
        entries.push(">>> " + text + (shown ? "\n" + shown : ""));
        log.textContent = entries.slice(-6).join("\n");
        line.select();
      },
    }, h("label", { for: id, class: "prompt", text: ">>>" }), line,
    h("button", { type: "submit", class: "btn" }, "Evaluate"));
    return [h("h3", { text: "Interactive prompt" }), form, log];
  }

  /* -------------------------------------------------------- Try it now */

  function mountExercise(mount, exercise) {
    const context = contextOf(exercise.context);
    const area = makeEditor(exercise.key + "-code", "Your definitions", exercise.starter, DATA.page + ":" + exercise.key);
    const status = h("p", { class: "status", "aria-live": "polite" });
    const errors = h("pre", { class: "errors", hidden: true });
    const results = h("div", { class: "table-scroll" }, examplesTable(exercise.examples));
    const own = h("div", { class: "table-scroll", hidden: true });
    const runButton = h("button", { type: "button", class: "btn btn--primary" }, "Run the checks");
    const resetButton = h("button", { type: "button", class: "btn" }, "Start over");

    async function runChecks() {
      if (runButton.disabled) return;
      runButton.disabled = true;
      errors.hidden = true;
      own.hidden = true;
      status.dataset.kind = "";
      status.textContent = "Running…";
      const source = area.value;
      const reply = await Runtime.call("check_session", { source, session: exercise.session, context }, 8000);
      if (reply.timeout || reply.failure || reply.result.error) {
        runButton.disabled = false;
        results.replaceChildren(examplesTable(exercise.examples));
        status.dataset.kind = "bad";
        status.textContent = reply.timeout ? "The checks did not finish." : reply.failure ? failureTitle(reply) : "Python could not run your definitions.";
        showError(errors, reply.timeout ? stoppedText() : reply.failure || reply.result.error);
        return;
      }
      const examples = reply.result.examples;
      const passed = examples.filter((example) => example.ok).length;
      results.replaceChildren(examplesTable(examples));
      let text = passed + " of " + examples.length + " checks pass.";
      let good = passed === examples.length;
      if (source.includes(">>>")) {
        const mine = await Runtime.call("run_doctests", { source, context }, 8000);
        if (mine.result && !mine.result.error && mine.result.examples.length) {
          const rows = mine.result.examples;
          const fine = rows.filter((row) => row.ok).length;
          own.replaceChildren(h("p", { class: "hint", text: "The examples in your own docstrings:" }), examplesTable(rows));
          own.hidden = false;
          text += " " + fine + " of " + rows.length + " examples in your docstrings pass.";
          good = good && fine === rows.length;
        }
      }
      runButton.disabled = false;
      status.dataset.kind = good ? "good" : "bad";
      status.textContent = text;
    }

    runButton.addEventListener("click", runChecks);
    area.addEventListener("run", runChecks);
    resetButton.addEventListener("click", () => {
      setCode(area, exercise.starter);
      errors.hidden = true;
      own.hidden = true;
      status.textContent = "";
      results.replaceChildren(examplesTable(exercise.examples));
    });

    mount.append(h("div", { class: "bench" },
      h("div", { class: "bench__bar" },
        h("span", { class: "tag", text: "Write code" }),
        h("span", { class: "bench__hint", text: exercise.hint })),
      h("div", { class: "bench__body" },
        area,
        h("div", { class: "actions" }, runButton, resetButton,
          h("span", { class: "hint", text: "Ctrl + Enter or ⌘ + Enter also runs the checks." })),
        status, errors, results, own,
        makeConsole(exercise.key + "-console", exercise.example, () => area.value, context))));
  }

  /* ----------------------------------------- Predict what Python displays */

  const lineList = (text) => text.replace(/\r/g, "").split("\n").map((line) => line.trim()).filter((line) => line !== "");

  function ellipsisMatch(want, got) {
    if (!want.includes("...")) return want === got;
    const pattern = want.split("...").map((part) => part.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).join("[\\s\\S]*");
    return new RegExp("^" + pattern + "$").test(got);
  }

  /* Compare a prediction with the display. Returns "exact", "layout" (same words, other lines) or "no". */
  function judgePrediction(item, answer) {
    if (item.error) {
      const said = answer.toLowerCase();
      const name = item.error.toLowerCase();
      const before = lineList(item.display.split("Traceback (most recent call last):")[0]);
      const typed = lineList(answer);
      const outputOk = before.every((line, index) => typed[index] === line);
      if ((said.includes(name) || /\berror\b/.test(said)) && outputOk) return "exact";
      return "no";
    }
    const want = lineList(item.display);
    const got = lineList(answer);
    if (want.length === got.length && want.every((line, index) => ellipsisMatch(line, got[index]))) return "exact";
    const flat = (lines) => lines.join(" ").split(/\s+/).join(" ");
    if (ellipsisMatch(flat(want), flat(got))) return "layout";
    return "no";
  }

  function mountPredictions(mount, spec) {
    const rows = spec.items.map((item, index) => {
      const lines = Math.max(1, item.display.split("\n").length);
      const id = spec.key + "-" + (index + 1);
      const input = h("textarea", {
        id, class: "answer answer--area", rows: "1", autocomplete: "off", autocapitalize: "off",
        spellcheck: "false", placeholder: "your prediction", wrap: "off",
      });
      const fit = () => { input.rows = Math.max(1, input.value.split("\n").length); };
      input.addEventListener("input", fit);
      const verdict = h("p", { class: "status", "aria-live": "polite" });
      const reveal = h("button", { type: "button", class: "btn", hidden: true }, "Show the display");
      const shown = h("pre", { class: "output", hidden: true });
      const note = () => (item.note ? h("span", { class: "quiet", html: " " + item.note }) : null);
      const check = () => {
        reveal.hidden = true;
        shown.hidden = true;
        if (!input.value.trim()) {
          verdict.dataset.kind = "";
          verdict.textContent = "Type your prediction first.";
          return;
        }
        const result = judgePrediction(item, input.value);
        if (result === "exact") {
          verdict.dataset.kind = "good";
          verdict.replaceChildren("Correct.", note());
          if (item.error) { shown.textContent = item.display; shown.hidden = false; }
        } else if (result === "layout") {
          verdict.dataset.kind = "good";
          verdict.replaceChildren("The values are right. Look at the line breaks: Python displays " +
            (lines === 1 ? "one line." : lines + " lines."), note());
          shown.textContent = item.display;
          shown.hidden = false;
        } else {
          verdict.dataset.kind = "bad";
          verdict.textContent = "Python displays something else. Trace the code on paper and try again.";
          reveal.hidden = false;
        }
      };
      input.addEventListener("keydown", (event) => {
        if (event.key === "Enter" && (event.ctrlKey || event.metaKey || (lines === 1 && !event.shiftKey))) {
          event.preventDefault();
          check();
        }
      });
      reveal.addEventListener("click", () => {
        verdict.dataset.kind = "";
        verdict.replaceChildren("Python displays:", note());
        shown.textContent = item.display;
        shown.hidden = false;
        reveal.hidden = true;
      });
      return h("div", { class: "predict__item" },
        item.label ? h("div", { class: "predict__label", text: item.label }) : null,
        h("div", { class: "code-scroll" }, staticListing(item.code)),
        h("div", { class: "answer-row" },
          h("label", { for: id, text: "Python displays" }), input,
          h("button", { type: "button", class: "btn btn--primary", onclick: check }, "Check"), reveal),
        verdict, shown);
    });
    mount.append(h("div", { class: "bench" },
      h("div", { class: "bench__bar" },
        h("span", { class: "tag", text: "Predict" }),
        h("span", { class: "bench__hint", text: spec.hint })),
      h("div", { class: "bench__body predict" }, rows)));
  }

  /* --------------------------------------------------- Practice problem */

  function mountProblem(mount, problem) {
    const area = makeEditor("problem-code", "Your solution", problem.starter, "p:" + problem.id);
    const status = h("p", { class: "status", "aria-live": "polite" });
    const errors = h("pre", { class: "errors", hidden: true });
    const examples = h("div", { class: "table-scroll", hidden: true });
    const report = h("div", { class: "report" });
    const checkButton = h("button", { type: "button", class: "btn btn--primary" }, "Check with the hidden tests");
    const examplesButton = h("button", { type: "button", class: "btn" }, "Run the examples");
    const resetButton = h("button", { type: "button", class: "btn" }, "Start over");
    const total = GROUPS.reduce((sum, group) => sum + problem.tests[group].length, 0);
    const blank = () => {
      const results = {};
      GROUPS.forEach((group) => { results[group] = problem.tests[group].map(() => null); });
      return results;
    };

    function renderReport(results, violations, finished) {
      let share = 0;
      const rows = GROUPS.map((group) => {
        const cases = problem.tests[group];
        const done = results[group].filter((result) => result !== null);
        const passed = done.filter((result) => result.ok).length;
        if (cases.length) share += problem.weights[group] * passed / cases.length;
        return h("tr", {},
          h("th", { scope: "row", text: group }),
          h("td", { text: Math.round(problem.weights[group] * 100) + "%" }),
          h("td", { text: (done.length ? passed : "–") + " / " + cases.length }),
          h("td", {}, h("span", { class: "meter" },
            h("span", { class: "meter__fill", style: "width:" + (cases.length ? 100 * passed / cases.length : 0) + "%" }))));
      });
      const earned = (share * problem.points).toFixed(2);
      let score;
      if (finished === null) {
        score = h("p", { class: "score" }, "Score ", h("strong", { text: "–" }), " / " + problem.points,
          h("span", { class: "score__note quiet", text: "Not checked yet." }));
      } else if (violations.length) {
        score = h("p", { class: "score" }, "Score ", h("strong", { text: finished ? "0.00" : "…" }), " / " + problem.points,
          h("span", { class: "score__note", text: "The tests alone give " + earned + ", but a submission that breaks a restriction receives no credit." }));
      } else {
        score = h("p", { class: "score" }, finished ? "Score " : "Score so far ", h("strong", { text: earned }), " / " + problem.points);
      }
      const failed = [];
      GROUPS.forEach((group) => results[group].forEach((result, index) => {
        if (result !== null && !result.ok) {
          failed.push(h("li", {}, h("span", { class: "quiet", text: group + ": " }),
            h("code", { text: problem.tests[group][index][0] }), " ", result.detail));
        }
      }));
      const parts = [
        violations.length ? h("ul", { class: "violations" }, violations.map((text) => h("li", { text }))) : null,
        h("div", { class: "table-scroll" }, h("table", { class: "groups" },
          h("thead", {}, h("tr", {},
            h("th", { scope: "col", text: "Test group" }), h("th", { scope: "col", text: "Weight" }),
            h("th", { scope: "col", text: "Passed" }), h("th", { scope: "col", "aria-label": "Share passed" }))),
          h("tbody", {}, rows))),
        score,
        failed.length ? h("ul", { class: "failures" }, failed) : null,
      ];
      report.replaceChildren(...parts.filter((part) => part !== null));
      return violations.length ? "0.00" : earned;
    }

    function setBusy(busy) {
      checkButton.disabled = examplesButton.disabled = resetButton.disabled = busy;
    }

    async function check() {
      if (checkButton.disabled) return;
      setBusy(true);
      errors.hidden = true;
      examples.hidden = true;
      status.dataset.kind = "";
      status.textContent = "Checking the restrictions…";
      const source = area.value;
      const results = blank();
      const linted = await Runtime.call("lint", {
        source, constraints: problem.constraints, entry: problem.entry, provided: problem.provided,
      }, 8000);
      if (linted.timeout || linted.failure) {
        status.dataset.kind = "bad";
        status.textContent = linted.timeout ? "Python did not answer and was restarted. Try again." : failureTitle(linted);
        if (linted.failure) showError(errors, linted.failure);
        setBusy(false);
        return;
      }
      let violations = linted.result.violations;
      if (violations.some((text) => text.startsWith("syntax error"))) {
        const ran = await Runtime.call("run", { source }, 8000);
        showError(errors, ran.result && ran.result.error ? ran.result.error : violations[0]);
        status.dataset.kind = "bad";
        status.textContent = "Python cannot read this program. Correct the syntax error first.";
        renderReport(results, [], null);
        setBusy(false);
        return;
      }
      violations = violations.map((text) => text.replace(/^violates constraint '[^']*': /, "Restriction broken: ").replace(/`/g, ""));
      let timeouts = 0;
      let breaks = 0;
      let skipped = 0;
      for (const group of GROUPS) {
        for (let index = 0; index < problem.tests[group].length; index += 1) {
          const [expression, expected] = problem.tests[group][index];
          if (timeouts + breaks >= 2) {
            results[group][index] = { ok: false, detail: "not run" };
            skipped += 1;
            continue;
          }
          status.textContent = "Running " + clip(expression, 60) + " …";
          const reply = await Runtime.call("run_test", {
            source, support: problem.support, expression, expected,
          }, problem.time_limit * 1000);
          if (reply.timeout) {
            timeouts += 1;
            results[group][index] = { ok: false, detail: "time limit exceeded" };
          } else if (reply.failure) {
            if (reply.broke) breaks += 1;
            results[group][index] = { ok: false, detail: reply.failure };
          } else {
            results[group][index] = reply.result;
          }
          renderReport(results, violations, false);
        }
      }
      const earned = renderReport(results, violations, true);
      const passed = GROUPS.reduce((sum, group) => sum + results[group].filter((result) => result.ok).length, 0);
      status.dataset.kind = passed === total && !violations.length ? "good" : "bad";
      status.textContent = (passed === total ? "All " + total + " hidden tests pass." : passed + " of " + total + " hidden tests pass.") +
        (skipped ? " Two tests " + (breaks ? "did not finish" : "ran out of time") + ", so the last " + (skipped === 1 ? "test was" : skipped + " tests were") + " not run." : "") +
        (violations.length ? " A restriction is broken." : "");
      const best = Number(Saved.read("best:" + problem.id) || "0");
      if (Number(earned) >= best) Saved.write("best:" + problem.id, earned);
      setBusy(false);
    }

    async function runExamples() {
      if (examplesButton.disabled) return;
      setBusy(true);
      errors.hidden = true;
      status.dataset.kind = "";
      status.textContent = "Running the examples…";
      const reply = await Runtime.call("run_doctests", { source: area.value }, 8000);
      setBusy(false);
      if (reply.timeout || reply.failure || reply.result.error) {
        examples.hidden = true;
        status.dataset.kind = "bad";
        status.textContent = reply.timeout ? "The examples did not finish." : reply.failure ? failureTitle(reply) : "Python could not run your program.";
        showError(errors, reply.timeout ? stoppedText() : reply.failure || reply.result.error);
        return;
      }
      const rows = reply.result.examples;
      const passed = rows.filter((row) => row.ok).length;
      examples.replaceChildren(examplesTable(rows));
      examples.hidden = false;
      status.dataset.kind = passed === rows.length ? "good" : "bad";
      status.textContent = passed + " of " + rows.length + " examples of the docstring pass.";
    }

    checkButton.addEventListener("click", check);
    area.addEventListener("run", check);
    examplesButton.addEventListener("click", runExamples);
    resetButton.addEventListener("click", () => {
      setCode(area, problem.starter);
      errors.hidden = true;
      examples.hidden = true;
      status.textContent = "";
      renderReport(blank(), [], null);
    });

    mount.append(h("div", { class: "bench" },
      h("div", { class: "bench__bar" },
        h("span", { class: "tag", text: "Your solution" }),
        h("span", { class: "bench__hint", text: "Saved in this browser as you type. Ctrl + Enter or ⌘ + Enter checks it." })),
      h("div", { class: "bench__body" },
        area,
        h("div", { class: "actions" }, checkButton, examplesButton, resetButton),
        status, errors, examples, report,
        makeConsole("problem-console", problem.example, () => area.value, []))));
    renderReport(blank(), [], null);
  }

  /* --------------------------------------------------------------- start */

  const widgets = DATA.widgets || {};
  document.querySelectorAll("[data-widget]").forEach((mount) => {
    const spec = widgets[mount.dataset.ref];
    if (!spec) return;
    const kind = mount.dataset.widget;
    /* A slot may hold a plain version of its content for a browser without JavaScript. */
    const plain = Array.from(mount.childNodes);
    mount.textContent = "";
    try {
      if (kind === "trace") new TraceFigure(mount, spec);
      else if (kind === "eval") new EvalFigure(mount, spec);
      else if (kind === "exercise") mountExercise(mount, spec);
      else if (kind === "predict") mountPredictions(mount, spec);
      else if (kind === "problem") mountProblem(mount, spec);
    } catch (error) {
      mount.textContent = "";
      plain.forEach((child) => mount.appendChild(child));
      console.error("A part of this page could not be set up:", error);
    }
  });

  /* Marks on the list of practice problems: the best score reached in this browser. */
  document.querySelectorAll("[data-best]").forEach((cell) => {
    const best = Saved.read("best:" + cell.dataset.best);
    if (best === null) return;
    const full = Number(best) >= Number(cell.dataset.points);
    cell.textContent = best + " / " + cell.dataset.points;
    cell.classList.add(full ? "is-full" : "is-part");
  });

  document.querySelectorAll("[data-action='clear-saved']").forEach((button) => {
    button.addEventListener("click", () => {
      const count = Saved.clear();
      const note = document.getElementById(button.dataset.note);
      if (note) note.textContent = count ? "Removed " + count + " saved item" + (count === 1 ? "" : "s") + " from this browser." : "Nothing was saved in this browser.";
    });
  });

  if (document.body.dataset.python === "eager") Runtime.boot();
})();
