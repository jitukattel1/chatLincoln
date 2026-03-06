import { watchAuth, logout } from "/static/auth.js";
import { auth } from "/static/firebase-config.js";

const messagesEl = document.getElementById("messages");
const inputEl = document.getElementById("input");
const sendBtn = document.getElementById("send");
const logoutBtn = document.getElementById("logout");
const userEmailEl = document.getElementById("userEmail");

function addMessage(text, who) {
  const div = document.createElement("div");
  div.className = `msg ${who}`;
  div.textContent = text;
  messagesEl.appendChild(div);
  messagesEl.scrollTop = messagesEl.scrollHeight;
  return div;
}

addMessage("Hi! I’m ChatLincoln. Ask me anything about Balmiki Lincoln College 😄", "bot");

logoutBtn.addEventListener("click", async () => {
  await logout();
  window.location.href = "/login";
});

// Protect chat page (frontend-only)
watchAuth((user) => {
  if (!user) {
    window.location.href = "/login";
    return;
  }
  userEmailEl.textContent = user.email || "Logged in";
});

async function sendMessage() {
  const text = inputEl.value.trim();
  if (!text) return;

  const user = auth.currentUser;
  if (!user) {
    addMessage("You are not logged in. Please login again.", "bot");
    window.location.href = "/login";
    return;
  }

  inputEl.value = "";
  inputEl.focus();

  addMessage(text, "user");
  sendBtn.disabled = true;
  const typing = addMessage("Typing…", "bot");

  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        uid: user.uid,       // per-user session key
        message: text
      }),
    });

    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Request failed");

    typing.textContent = data.reply || "(No response)";
  } catch (err) {
    typing.textContent = "Error: " + err.message;
  } finally {
    sendBtn.disabled = false;
  }
}

sendBtn.addEventListener("click", sendMessage);
inputEl.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    sendMessage();
  }
});

inputEl.addEventListener("input", () => {
  inputEl.style.height = "auto";
  inputEl.style.height = Math.min(inputEl.scrollHeight, 160) + "px";
});

