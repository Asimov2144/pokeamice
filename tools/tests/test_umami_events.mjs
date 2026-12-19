import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import vm from "node:vm";

const ROOT = path.resolve(import.meta.dirname, "..", "..");

test("umami-events tracks archival actions and sanitizes search queries against PII", async () => {
  const code = fs.readFileSync(path.join(ROOT, "assets", "js", "umami-events.js"), "utf8");
  const events = [];
  const listeners = new Map();

  const document = {
    addEventListener(type, fn) {
      listeners.set(type, fn);
    }
  };

  let pendingTimerFn = null;
  const ctx = vm.createContext({
    window: {
      umami: {
        track: (name, data) => events.push({ name, data: data ? JSON.parse(JSON.stringify(data)) : null })
      }
    },
    document,
    setTimeout: (fn) => { pendingTimerFn = fn; return 1; },
    clearTimeout: () => { pendingTimerFn = null; }
  });

  vm.runInContext(code, ctx);

  // 1. Citation copy click
  const citeBtn = { closest: (sel) => (sel === "[data-cite-copy]" ? {} : null) };
  listeners.get("click")({ target: citeBtn });
  assert.equal(events.at(-1).name, "cite-copy");

  // 2. §N paragraph link copy
  const segEl = { getAttribute: (k) => (k === "data-seg-copy" ? "14" : "") };
  const segBtn = { closest: (sel) => (sel === "[data-seg-copy]" ? segEl : null) };
  listeners.get("click")({ target: segBtn });
  assert.deepEqual(events.at(-1), { name: "segment-link-copy", data: { segment: "14" } });

  // 3. Language switch
  const langEl = { getAttribute: (k) => (k === "data-text-lang-set" ? "en" : null) };
  const langBtn = { closest: (sel) => (sel.includes("[data-text-lang-set]") ? langEl : null) };
  listeners.get("click")({ target: langBtn });
  assert.deepEqual(events.at(-1), { name: "language-switch", data: { lang: "en" } });

  // 4. Valid search query logs after debounce, while email/URL PII is dropped
  listeners.get("input")({ target: { id: "paSearchInput", value: "  杉森建 30周年  " } });
  assert.ok(pendingTimerFn);
  pendingTimerFn();
  assert.deepEqual(events.at(-1), { name: "site-search", data: { query: "杉森建 30周年", surface: "modal" } });

  const countBefore = events.length;
  listeners.get("input")({ target: { id: "paSearchInput", value: "reader@example.com" } });
  pendingTimerFn();
  assert.equal(events.length, countBefore, "Emails must never be tracked");
});
