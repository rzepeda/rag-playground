import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

// Native JS source has no bundling/transpilation step; check API contract.
test("request client uses same-origin and does not embed secrets", () => {
  const js = readFileSync("app/static/http.js", "utf8");
  assert.match(js, /credentials: "same-origin"/);
  assert.doesNotMatch(js, /PLAYGROUND_ORIGIN_KEY|OPENAI_API_KEY/);
});
