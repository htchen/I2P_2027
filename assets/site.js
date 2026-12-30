/* The interactive parts of the course website.
 *
 * Every page carries its data in <script type="application/json" id="page-data">.
 * Python runs in the browser tab through Pyodide: in a module worker, so that a
 * runaway program can be stopped by ending the worker. Nothing is sent to a server.
 */
(function () {
  "use strict";

  const DATA = JSON.parse(document.getElementById("page-data").textContent);
  const PYTHON = window.COURSE_PYTHON || { harness: "", budget: "" };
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
          fail(event.message || "the worker could not be loaded");
        };
        mine.postMessage({ type: "init", base, harness: PYTHON.harness, budget: PYTHON.budget });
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

    /* Run one function of harness.py. Resolves to {result}, {timeout: true} or {failure}. */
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
            return { failure: String((error && error.message) || error) };
          }
        }
        return new Promise((resolve) => {
          const id = nextId;
          nextId += 1;
          const timer = setTimeout(() => {
            current = null;
            worker.terminate();
            boot();
            resolve({ timeout: true });
          }, limitMs);
          current = {
            id,
            finish(msg) {
              clearTimeout(timer);
              current = null;
              resolve(msg.failure ? { failure: msg.failure } : { result: msg.result });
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
      group.append(s("title", {}, node.label));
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

  /* -------------------------------------------------------- trace figure */

  class TraceFigure {
    constructor(mount, spec) {
      this.view = spec.view;
      this.key = spec.key;
      this.presets = spec.presets;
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
        view = h("div", { class: "pane" },
          h("h3", { text: "Calls" }),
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
        view = h("div", { class: "pane" },
          h("h3", { text: "Frames" }), this.frames,
          this.view === "table" ? [h("h3", { text: "State table" }), this.table] : null,
          h("h3", { text: "Output" }), this.output);
      }

      this.root = h("div", { class: "bench figure figure--" + this.view },
        h("div", { class: "bench__bar" },
          h("span", { class: "tag", text: "Live figure" }),
          h("div", { class: "presets", role: "group", "aria-label": "Recorded runs" }, this.presetButtons)),
        this.stepper.bar,
        h("div", { class: "stage" },
          h("div", { class: "pane" },
            h("h3", { text: "Program" }), this.listingBox, this.area,
            h("div", { class: "actions" }, this.editButton, this.traceButton, this.cancelButton),
            this.note),
          view),
        this.caption);
      mount.append(this.root);
    }

    load(trace, presetIndex, position) {
      this.trace = trace;
      const source = trace.source.replace(/\s+$/, "");
      this.sourceLines = source.split("\n");
      this.lineHtml = listingLines(source);
      this.stops = [];
      trace.steps.forEach((step, index) => {
        if (this.view !== "tree" || (step.e !== "line" && step.e !== "exception")) this.stops.push(index);
      });
      if (this.view === "tree") {
        this.layout = layoutTree(trace.calls.map((call) => Object.assign({}, call, { second: call.raised ? "error" : (call.ret || "") })), 22);
        this.byStart = new Map(trace.calls.map((node) => [node.start, node]));
        this.byEnd = new Map(trace.calls.filter((node) => node.end !== null).map((node) => [node.end, node]));
      }
      this.presetButtons.forEach((chip, index) => chip.setAttribute("aria-pressed", String(index === presetIndex)));
      this.stepper.reset(this.stops.length, position);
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
      const reply = await Runtime.call("trace", { source: this.area.value, max_steps: 1500 }, 15000);
      this.traceButton.disabled = false;
      let problem = null;
      if (reply.timeout) problem = "Python did not answer within 15 seconds and was restarted.";
      else if (reply.failure) problem = "Python is not available: " + reply.failure;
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
      this.listing.replaceChildren(...this.lineHtml.map((line, number) =>
        h("li", { class: number + 1 === step.line ? "is-current" : null, html: line || " " })));
      if (this.view === "tree") this.renderTree(index);
      else this.renderState(step, index);
      this.caption.replaceChildren(...this.describe(step, index));
    }

    describe(step, index) {
      const code = (text) => h("code", { text });
      if (this.view === "tree" && step.e === "call") {
        const node = this.byStart.get(index);
        const parent = node.parent === null ? null : this.trace.calls[node.parent];
        return parent ? [code(parent.label), " calls ", code(node.label), "."]
          : ["The program calls ", code(node.label), "."];
      }
      if (this.view === "tree" && step.e === "return") {
        const node = this.byEnd.get(index);
        return node.raised ? [code(node.label), " stops because of an error."]
          : [code(node.label), " returns ", code(node.ret), "."];
      }
      const owner = (step.frames || []).filter((frame) => frame.id === step.fid).map((frame) => frame.title)[0] || "";
      switch (step.e) {
        case "line":
          return ["Next to run: line " + step.line + ", ", code(this.sourceLines[step.line - 1].trim()), "."];
        case "call":
          return [code(step.label), " is called. A new frame holds its arguments."];
        case "return":
          return step.raised ? [code(owner), " stops because of the error."]
            : [code(owner), " returns ", code(step.ret), ". Its frame is no longer needed."];
        case "exception":
          return [code(step.exc)];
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
        return h("div", { class: "frame" + (frame.id === step.fid ? " is-active" : "") },
          h("div", { class: "frame__title", text: frame.title }),
          rows.length ? h("dl", { class: "bindings" }, rows) : h("p", { class: "quiet", text: "No names yet." }),
          step.e === "return" && frame.id === step.fid && !step.raised
            ? h("p", { class: "frame__return" }, "Return value ", h("code", { text: step.ret })) : null);
      }));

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

    renderTable(index) {
      const started = this.trace.loops.filter((table) => table.rows[0].step <= index);
      const table = started[started.length - 1];
      if (!table) {
        this.table.replaceChildren(h("p", {
          class: "quiet",
          text: this.trace.loops.length ? "The table starts when the condition of the loop is first evaluated."
            : "This run evaluates no while condition.",
        }));
        return;
      }
      const rows = table.rows.filter((row) => row.step <= index);
      const body = rows.map((row, number) => {
        const known = row.cond_step !== null && index >= row.cond_step;
        const ends = known && row.cond === "False";
        return h("tr", { class: number === rows.length - 1 ? "is-latest" : null },
          h("th", { scope: "row", text: row.label }),
          table.columns.map((name) => h("td", { text: name in row.values ? row.values[name] : "" })),
          h("td", { class: ends ? "is-false" : null, text: known ? row.cond : "…" }),
          h("td", { class: "state__note", text: ends ? "the loop ends" : "" }));
      });
      const where = table.frame === "Global frame" ? "the global frame" : h("code", { text: table.frame });
      this.table.replaceChildren(h("table", { class: "state" },
        h("caption", {}, h("code", { text: "while " + table.test }), " in ", where),
        h("thead", {}, h("tr", {},
          h("td", {}),
          table.columns.map((name) => h("th", { scope: "col", text: name })),
          h("th", { scope: "col", text: table.test + " ?" }),
          h("td", { class: "state__note" }))),
        h("tbody", {}, body)));
    }

    renderTree(index) {
      const counts = new Map();
      let started = 0;
      drawTree(this.svg, this.layout, (node) => {
        if (node.start > index) return null;
        started += 1;
        const count = (counts.get(node.label) || 0) + 1;
        counts.set(node.label, count);
        const done = node.end !== null && index >= node.end;
        const now = node.start === index || node.end === index;
        return {
          classes: (done ? "is-done" : "is-active") + (count > 1 ? " is-repeat" : "") + (now ? " is-now" : ""),
          second: done ? (node.raised ? "error" : node.ret) : "…",
          secondClass: done ? "node__value" : "node__wait",
        };
      });
      const total = this.layout.nodes.length;
      this.svg.setAttribute("aria-label", "Tree of calls. " + started + " of " + total + " calls have been made.");
      if (!total) {
        this.stats.textContent = "This program calls no function of its own.";
        return;
      }
      const repeats = [...counts].filter((entry) => entry[1] > 1).sort((a, b) => b[1] - a[1]).slice(0, 3);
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
      this.presets = spec.presets;
      this.stepper = new Stepper(this.key, 1100, () => this.render());
      this.build(mount);
      this.load(this.presets[0].run, 0, spec.start || 0);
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
      const reply = await Runtime.call("evaluation", { setup: this.setup, expression, expand: this.expand }, 10000);
      this.evaluateButton.disabled = false;
      let problem = null;
      if (reply.timeout) problem = "Python did not answer within 10 seconds and was restarted.";
      else if (reply.failure) problem = "Python is not available: " + reply.failure;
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
        else if (reply.failure) shown = "Python is not available: " + reply.failure;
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
        status.textContent = reply.timeout ? "The checks did not finish." : reply.failure ? "Python is not available." : "Python could not run your definitions.";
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
        status.textContent = linted.timeout ? "Python did not answer and was restarted. Try again." : "Python is not available.";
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
      let skipped = 0;
      for (const group of GROUPS) {
        for (let index = 0; index < problem.tests[group].length; index += 1) {
          const [expression, expected] = problem.tests[group][index];
          if (timeouts >= 2) {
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
        (skipped ? " Two tests ran out of time, so the last " + (skipped === 1 ? "test was" : skipped + " tests were") + " not run." : "") +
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
        status.textContent = reply.timeout ? "The examples did not finish." : reply.failure ? "Python is not available." : "Python could not run your program.";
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
