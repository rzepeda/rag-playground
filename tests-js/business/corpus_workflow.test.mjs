// @vitest-environment jsdom
import { it, expect, vi } from "vitest";
import { strictRoutes } from "../mocks/mirror/_external/mock_browser_routes.mjs";

it("loads, selects and registers a corpus through the real UI and HTTP client",async()=>{
  document.body.innerHTML = '<span id="identity"></span><form id="corpus-form"><input name="name"></form><select id="corpora"></select><p id="feedback"></p><p id="selection"></p>';
  const initial={name:"First",revision:1,revision_id:"a",document_count:2};
  const created={name:"Second",revision:1,revision_id:"b",document_count:1};
  const fetch = strictRoutes({
    "GET /api/me": [{email:"ci@example.com"},{email:"ci@example.com"}],
    "GET /api/corpora": [[initial],[initial,created]],
    "POST /api/corpora": [created]
  });
  vi.stubGlobal("fetch",fetch);
  try {
    await import("../../app/static/app.js");
    await vi.waitFor(()=>expect(document.querySelector("#identity").textContent).toBe("ci@example.com"));
    const select=document.querySelector("#corpora");
    select.value="a";
    select.dispatchEvent(new Event("change"));
    expect(document.querySelector("#selection").textContent).toContain("2 document(s)");
    document.querySelector("#corpus-form").dispatchEvent(new Event("submit",{cancelable:true}));
    await vi.waitFor(()=>expect(document.querySelector("#feedback").textContent).toBe("Corpus registered"));
    expect(select.value).toBe("b");
    expect(document.querySelector("#selection").textContent).toContain("Second");
    expect(fetch).toHaveBeenCalledTimes(5);
  } finally { vi.unstubAllGlobals(); }
});
