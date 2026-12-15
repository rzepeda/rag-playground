export async function requestJSON(path, options = {}) {
  const response = await fetch(path, {
    credentials: "same-origin",
    ...options,
    headers: { ...options.headers }
  });
  const data = await response.json().catch(() => null);
  if (!response.ok) throw new Error(
    typeof data?.detail === "string" ? data.detail : `HTTP ${response.status}`
  );
  return data;
}
