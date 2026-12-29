const code = document.getElementById("bookingCode");
const message = document.getElementById("copyMessage");

document.getElementById("copyButton").addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(code.textContent);
    message.textContent = "Copied!";
  } catch {
    message.textContent = "Please copy the code by hand.";
  }
});
