const room = document.getElementById("room");
const date = document.getElementById("date");
const slot = document.getElementById("slot");
const people = document.getElementById("people");
const peopleHint = document.getElementById("peopleHint");

function addOption(text, value, disabled) {
  const option = new Option(text, value);
  option.disabled = disabled;
  slot.add(option);
}

async function updateSlots() {
  const previous = slot.value;
  const query = new URLSearchParams({ room: room.value, date: date.value }).toString();
  let slots = [];

  if (room.value && date.value) {
    const response = await fetch("/slots?" + query);
    slots = await response.json();
  }

  const latest = new URLSearchParams({ room: room.value, date: date.value }).toString();
  if (query !== latest) {
    return;
  }

  slot.replaceChildren();
  addOption(slots.length ? "Choose a time slot" : "Choose a room and date first", "", false);
  for (const item of slots) {
    const free = item.state === "free";
    addOption(free ? item.label : `${item.label} (${item.state})`, item.value, !free);
    if (free && item.value === previous) {
      slot.value = previous;
    }
  }
}

function updateHint() {
  const max = room.selectedOptions[0].dataset.max;
  peopleHint.textContent = max
    ? `Between 1 and ${max} people.`
    : "Choose a room to see its maximum.";
}

room.addEventListener("change", updateSlots);
room.addEventListener("change", updateHint);
date.addEventListener("change", updateSlots);
updateHint();
