const list = document.getElementById("item-list");
const form = document.getElementById("add-form");
const nameInput = document.getElementById("name-input");

async function api(path, options) {
  const res = await fetch(path, options);
  if (!res.ok && res.status !== 204) {
    const body = await res.json().catch(() => ({}));
    throw new Error(body.detail || `Request failed: ${res.status}`);
  }
  return res.status === 204 ? null : res.json();
}

function renderItem(item) {
  const li = document.createElement("li");
  const span = document.createElement("span");
  span.textContent = item.name;
  const btn = document.createElement("button");
  btn.className = "delete-btn";
  btn.textContent = "✕";
  btn.addEventListener("click", async () => {
    await api(`/api/items/${item.id}`, { method: "DELETE" });
    li.remove();
  });
  li.append(span, btn);
  return li;
}

async function refresh() {
  list.replaceChildren();
  const items = await api("/api/items");
  for (const item of items) {
    list.append(renderItem(item));
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const name = nameInput.value.trim();
  if (!name) return;
  await api("/api/items", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name }),
  });
  nameInput.value = "";
  await refresh();
});

refresh().catch((err) => {
  const li = document.createElement("li");
  li.textContent = err.message;
  list.append(li);
});
