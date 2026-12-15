import { it, expect } from "vitest";
import { requestJSON } from "../../../../../../app/static/http.js";
import { createServer } from "node:http";
it("exchanges real HTTP JSON with a local HTTP server", async () => {
  const server = createServer((_req,res)=>{res.setHeader("Content-Type","application/json");res.end(JSON.stringify({ok:true}));});
  await new Promise(resolve=>server.listen(0,"127.0.0.1",resolve));
  try { expect(await requestJSON("http://127.0.0.1:"+server.address().port)).toEqual({ok:true}); }
  finally { await new Promise(resolve=>server.close(resolve)); }
});
