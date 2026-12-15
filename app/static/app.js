import { requestJSON } from "./http.js";

const form = document.querySelector("#corpus-form");
const picker = document.querySelector("#corpora");
const feedback = document.querySelector("#feedback");
let corpora = [];

async function refresh() {
  const [me, registered] = await Promise.all([
    requestJSON("/api/me"), requestJSON("/api/corpora")
  ]);
  document.querySelector("#identity").textContent = me.email;
  corpora = registered;
  picker.replaceChildren(new Option("Choose a corpus", ""));
  for (const corpus of corpora) {
    picker.add(new Option(`${corpus.name} · revision ${corpus.revision}`, corpus.revision_id));
  }
  updateSelection();
}

function updateSelection() {
  const selected = corpora.find(item => item.revision_id === picker.value);
  document.querySelector("#selection").textContent = selected
    ? `${selected.name} — revision ${selected.revision} — ${selected.document_count} document(s)`
    : "No corpus selected";
}

picker.addEventListener("change", updateSelection);
form.addEventListener("submit", async event => {
  event.preventDefault();
  feedback.textContent = "Registering corpus…";
  try {
    const result = await requestJSON("/api/corpora", {
      method: "POST", body: new FormData(form)
    });
    form.reset();
    await refresh();
    picker.value = result.revision_id;
    updateSelection();
    feedback.textContent = "Corpus registered";
  } catch (error) {
    feedback.textContent = error.message;
  }
});
refresh().catch(error => { feedback.textContent = error.message; });
