import { vi } from "vitest";
export function mockRequestJson(result) { return vi.fn(async () => result); }
