import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import vm from "node:vm";

const ROOT = path.resolve(import.meta.dirname, "..", "..");

function makeDomStub({ systemDark = false, initialStoredTheme = null, initialReaderTheme = null, url = "https://docs.pokeamice.com/test/" } = {}) {
  const storage = new Map();
  if (initialStoredTheme !== null) storage.set("selectedTheme", initialStoredTheme);
  if (initialReaderTheme !== null) storage.set("pokeamiceReadingTheme", initialReaderTheme);

  const bodyClasses = new Set(["theme-bg-white"]);
  if (initialStoredTheme === "black" || (!initialStoredTheme && systemDark)) {
    bodyClasses.delete("theme-bg-white");
    bodyClasses.add("theme-bg-black");
  }

  const metaEl = { content: "light dark" };
  const toggleBtn = {
    attrs: new Map(),
    setAttribute(k, v) { this.attrs.set(k, String(v)); },
    getAttribute(k) { return this.attrs.get(k) || null; },
    querySelector(sel) {
      if (sel === ".masthead__theme-icon--sun") return {};
      return null;
    }
  };
  const readerRoot = {
    attrs: new Map(),
    setAttribute(k, v) { this.attrs.set(k, String(v)); },
    removeAttribute(k) { this.attrs.delete(k); },
    getAttribute(k) { return this.attrs.get(k) || null; }
  };

  const docListeners = new Map();
  const winListeners = new Map();

  const document = {
    documentElement: { getAttribute: () => "zh-CN" },
    body: {
      classList: {
        contains: (c) => bodyClasses.has(c),
        add: (...cs) => cs.forEach((c) => bodyClasses.add(c)),
        remove: (...cs) => cs.forEach((c) => bodyClasses.delete(c)),
        replace: (a, b) => { bodyClasses.delete(a); bodyClasses.add(b); }
      }
    },
    querySelector(sel) {
      if (sel === 'meta[name="color-scheme"]') return metaEl;
      if (sel === "[data-parallel-translation]") return readerRoot;
      return null;
    },
    querySelectorAll(sel) {
      if (sel === "[data-theme-toggle]") return [toggleBtn];
      return [];
    },
    addEventListener(type, fn) {
      if (!docListeners.has(type)) docListeners.set(type, []);
      docListeners.get(type).push(fn);
    }
  };

  let curSysDark = systemDark;
  let mqlChangeHandler = null;
  const mql = {
    get matches() { return curSysDark; },
    addEventListener(type, fn) { if (type === "change") mqlChangeHandler = fn; }
  };

  const localStorage = {
    getItem: (k) => (storage.has(k) ? storage.get(k) : null),
    setItem: (k, v) => storage.set(k, String(v)),
    removeItem: (k) => storage.delete(k)
  };

  const parsedUrl = new URL(url);
  const windowObj = {
    location: {
      origin: parsedUrl.origin,
      search: parsedUrl.search,
      hash: parsedUrl.hash
    },
    localStorage,
    matchMedia: () => mql,
    addEventListener(type, fn) {
      if (!winListeners.has(type)) winListeners.set(type, []);
      winListeners.get(type).push(fn);
    },
    dispatchEvent(ev) {
      const list = winListeners.get(ev.type) || [];
      list.forEach((fn) => fn(ev));
    }
  };

  class CustomEvent {
    constructor(type, init = {}) {
      this.type = type;
      this.detail = init.detail;
    }
  }

  const ctx = vm.createContext({
    window: windowObj,
    document,
    localStorage,
    CustomEvent,
    URL,
    URLSearchParams,
    history: { replaceState() {} }
  });

  return {
    ctx,
    storage,
    metaEl,
    toggleBtn,
    readerRoot,
    document,
    triggerSystemChange(nextDark) {
      curSysDark = nextDark;
      if (mqlChangeHandler) mqlChangeHandler({ matches: nextDark });
    }
  };
}

test("theme-sync follows Modern Web Guidance two-state override & syncs reader auto theme", () => {
  const code = fs.readFileSync(path.join(ROOT, "assets", "js", "theme-sync.js"), "utf8");
  const env = makeDomStub({ systemDark: false });
  vm.runInContext(code, env.ctx);

  const api = env.ctx.window.PokeAmiceTheme;
  assert.ok(api, "PokeAmiceTheme exposed");
  assert.equal(api.isDark(), false);

  // 1. User toggles to dark while OS is light -> stored as "black", meta="dark", reader gets data-reading-theme="dark"
  api.setDark(true, { persist: true, resetReaderToAuto: true });
  assert.equal(api.isDark(), true);
  assert.equal(env.storage.get("selectedTheme"), "black");
  assert.equal(env.metaEl.content, "dark");
  assert.equal(env.readerRoot.getAttribute("data-reading-theme"), "dark");
  assert.equal(env.toggleBtn.getAttribute("aria-pressed"), "true");

  // 2. User toggles back to light (matches OS light!) -> override is removed rather than pinned, meta="light dark"
  api.setDark(false, { persist: true, resetReaderToAuto: true });
  assert.equal(api.isDark(), false);
  assert.equal(env.storage.has("selectedTheme"), false);
  assert.equal(env.metaEl.content, "light dark");
  assert.equal(env.readerRoot.getAttribute("data-reading-theme"), null);

  // 3. Since no override is stored, OS switching to dark updates page & reader automatically
  env.triggerSystemChange(true);
  assert.equal(api.isDark(), true);
  assert.equal(env.storage.has("selectedTheme"), false);
  assert.equal(env.readerRoot.getAttribute("data-reading-theme"), "dark");
});

test("media-transcript parses MM:SS & HH:MM:SS timestamps, highlights active turn, and updates hash", () => {
  const code = fs.readFileSync(path.join(ROOT, "assets", "js", "media-transcript.js"), "utf8");

  let lastHash = "";
  const turn1 = {
    id: "segment-1",
    classes: new Set(["ed-turn"]),
    getAttribute: (k) => (k === "data-timestamp" ? "00:30" : null),
    classList: {
      add: (c) => turn1.classes.add(c),
      remove: (c) => turn1.classes.delete(c)
    },
    scrollIntoView() {}
  };
  const turn2 = {
    id: "segment-4",
    classes: new Set(["ed-turn"]),
    getAttribute: (k) => (k === "data-timestamp" ? "04:12" : null),
    classList: {
      add: (c) => turn2.classes.add(c),
      remove: (c) => turn2.classes.delete(c)
    },
    scrollIntoView() {}
  };
  const audioEl = {
    currentTime: 0,
    play: () => Promise.resolve(),
    addEventListener() {}
  };
  const extLink = { href: "https://www.youtube.com/watch?v=abc123" };
  const chapBtn = {
    classes: new Set(),
    getAttribute: (k) => (k === "data-media-seek" ? "04:12" : k === "data-target-segment" ? "segment-4" : null),
    classList: { toggle: (c, on) => (on ? chapBtn.classes.add(c) : chapBtn.classes.delete(c)) },
    closest: (sel) => (sel === "[data-media-seek]" ? chapBtn : sel === ".ed-media__chapters" ? {} : null)
  };
  const playerBox = {
    getAttribute: (k) => (k === "data-media-provider" ? "audio" : k === "data-media-url" ? extLink.href : ""),
    querySelector: (sel) => {
      if (sel === "[data-media-html5]") return audioEl;
      if (sel === "[data-media-ext-link]") return extLink;
      return null;
    },
    querySelectorAll: (sel) => (sel.includes("ed-media__chapter") ? [chapBtn] : [])
  };

  let clickHandler = null;
  const document = {
    querySelector: (sel) => (sel === "[data-media-player]" ? playerBox : null),
    querySelectorAll: (sel) => {
      if (sel === ".ed-turn[data-timestamp]") return [turn1, turn2];
      if (sel === ".ed-turn.is-media-active") return [turn1, turn2].filter((t) => t.classes.has("is-media-active"));
      return [];
    },
    getElementById: (id) => (id === "segment-4" ? turn2 : id === "segment-1" ? turn1 : null),
    addEventListener: (type, fn) => { if (type === "click") clickHandler = fn; }
  };

  const ctx = vm.createContext({
    window: {
      location: { origin: "https://docs.pokeamice.com", hash: "#t=00:30", search: "" },
      matchMedia: () => ({ matches: false })
    },
    document,
    URL,
    URLSearchParams,
    history: { replaceState: (_s, _t, h) => { lastHash = h; } }
  });

  vm.runInContext(code, ctx);
  // Booted from #t=00:30 -> turn1 active, audio seeked to 30s
  assert.equal(audioEl.currentTime, 30);
  assert.equal(turn1.classes.has("is-media-active"), true);

  // Clicking 04:12 chapter seeks to 252s, highlights turn2, updates hash & external ?t=252 link
  clickHandler({ target: chapBtn, preventDefault() {} });
  assert.equal(audioEl.currentTime, 252);
  assert.equal(turn2.classes.has("is-media-active"), true);
  assert.equal(turn1.classes.has("is-media-active"), false);
  assert.equal(lastHash, "#t=04:12");
  assert.match(extLink.href, /[?&]t=252\b/);
});
