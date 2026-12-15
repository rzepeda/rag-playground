import { vi } from "vitest";
export function strictFetch(expectedPath, response) {
  return vi.fn(async (path, options) => {
    if (path !== expectedPath || options.credentials !== "same-origin") throw new Error("Unexpected request");
    if (response instanceof Error) throw response;
    return response;
  });
}
