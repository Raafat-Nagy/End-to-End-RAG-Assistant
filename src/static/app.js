const messages = document.getElementById("messages");

// ===== Sidebar =====
function toggleSidebar() {
  const sidebar = document.getElementById("sidebar");
  const content = document.getElementById("sidebarContent");

  if (sidebar.style.width === "60px") {
    sidebar.style.width = "320px";
    content.style.display = "block";
  } else {
    sidebar.style.width = "60px";
    content.style.display = "none";
  }
}

// ===== Toast =====
function toast(msg, type = "info") {
  const div = document.createElement("div");

  const colors = {
    success: "bg-green-600",
    error: "bg-red-600",
    info: "bg-blue-600",
  };

  div.className = `fixed top-5 right-5 px-4 py-2 rounded-lg text-white ${colors[type]}`;
  div.innerText = msg;

  document.body.appendChild(div);
  setTimeout(() => div.remove(), 2000);
}

// ===== Chat =====
function addMessage(text, type) {
  const wrapper = document.createElement("div");

  wrapper.className = `chat ${type === "user" ? "chat-end" : "chat-start"}`;

  wrapper.innerHTML = `
        <div class="chat-bubble ${
          type === "user"
            ? "bg-blue-600 text-white"
            : "bg-[#020617] border border-gray-800 text-gray-200"
        } shadow-md prose prose-invert max-w-none">
            ${marked.parse(text)}
        </div>
    `;

  messages.appendChild(wrapper);
  messages.scrollTop = messages.scrollHeight;
}

// ===== Loading =====
function showLoading() {
  const div = document.createElement("div");
  div.id = "loading";
  div.className = "chat chat-start";

  div.innerHTML = `
        <div class="chat-bubble bg-[#020617] border border-gray-800 text-gray-300 flex items-center gap-2">
            <span class="loading loading-dots loading-sm"></span>
        </div>
    `;

  messages.appendChild(div);
}

function hideLoading() {
  const el = document.getElementById("loading");
  if (el) el.remove();
}

// ===== Upload =====
async function uploadFile() {
  const file = document.getElementById("fileInput").files[0];
  const reset = document.getElementById("resetDir").checked;
  const status = document.getElementById("uploadStatus");

  if (!file) {
    toast("No file", "error");
    return;
  }

  status.innerText = "Uploading...";

  const formData = new FormData();
  formData.append("file", file);
  formData.append("reset_dir", reset);

  try {
    await fetch("/upload", { method: "POST", body: formData });
    status.innerText = "Done ✔";
    toast("Uploaded", "success");
  } catch {
    status.innerText = "Failed ❌";
    toast("Error", "error");
  }
}

// ===== Process =====
async function processDocs() {
  const chunk_size = Number(document.getElementById("chunkSize").value);
  const chunk_overlap = Number(document.getElementById("chunkOverlap").value);
  const status = document.getElementById("processStatus");

  status.innerText = "Processing...";

  try {
    const res = await fetch("/process", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ chunk_size, chunk_overlap }),
    });

    const data = await res.json();
    status.innerText = `Done ✔ (${data.chunks})`;
    toast("Processed", "success");
  } catch {
    status.innerText = "Failed ❌";
    toast("Error", "error");
  }
}

// ===== Ask =====
async function ask() {
  const input = document.getElementById("question");
  const question = input.value;

  if (!question) return;

  addMessage(question, "user");
  input.value = "";

  showLoading();

  try {
    const res = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question }),
    });

    const data = await res.json();

    hideLoading();
    addMessage(data.answer, "bot");
  } catch {
    hideLoading();
    addMessage("Error ❌", "bot");
  }
}
