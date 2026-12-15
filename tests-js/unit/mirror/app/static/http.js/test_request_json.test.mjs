import { it, expect, vi, afterEach } from "vitest";
import { requestJSON } from "../../../../../../app/static/http.js";
import { strictFetch } from "../../../../../mocks/mirror/_external/mock_fetch.mjs";
afterEach(() => vi.unstubAllGlobals());
it("returns parsed JSON", async () => {
  vi.stubGlobal("fetch", strictFetch("/api/me",{ok:true,json:async()=>({email:"a@example.com"})}));
  expect(await requestJSON("/api/me")).toEqual({email:"a@example.com"});
});
it("surfaces server errors", async () => {
  vi.stubGlobal("fetch",strictFetch("/api/me",{ok:false,status:403,json:async()=>({detail:"Denied"})}));
  await expect(requestJSON("/api/me")).rejects.toThrow("Denied");
});
it("surfaces network failures", async () => {
  vi.stubGlobal("fetch",strictFetch("/api/me",new Error("offline")));
  await expect(requestJSON("/api/me")).rejects.toThrow("offline");
});
