import { vi } from "vitest";
export function strictRoutes(routes) {
  const queues=new Map(Object.entries(routes).map(([key,values])=>[key,[...values]]));
  return vi.fn(async(path,options)=>{
    const key=(options.method||"GET")+" "+path;
    const queue=queues.get(key);
    if (!queue?.length) throw new Error("Unexpected request: "+key);
    if(options.credentials!=="same-origin") throw new Error("Missing credentials");
    const value=queue.shift();
    return {ok:true,json:async()=>value};
  });
}
