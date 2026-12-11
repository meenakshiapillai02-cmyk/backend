const API = "http://127.0.0.1:8000";

async function addNote() {
  const data = {
    item_name: document.getElementById("item_name").value,
    description: document.getElementById("desc").value,
    category: document.getElementById("category").value
  };
  await fetch(API + "/items/", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data)
  });
  alert("Note Saved!");
  loadNotes();
}

async function loadNotes() {
  const res = await fetch(API + "/items/");
  const notes = await res.json();
  let html = "";
  notes.forEach(n => {
    html += `<div class="note"><b>${n.item_name}</b><br>${n.description}<br><small>${n.category}</small><br><button onclick="deleteNote(${n.item_id})">Delete</button> <button onclick="editNote(${n.item_id})">Edit</button></div>`;
  });
  document.getElementById("notesList").innerHTML = html || "No notes yet";
}

let currentLat = null;
let currentLon = null;

function getLocation() {
  if (!navigator.geolocation) {
    alert("Geolocation not supported!");
    return;
  }
  navigator.geolocation.getCurrentPosition(
    (pos) => {
      currentLat = pos.coords.latitude;
      currentLon = pos.coords.longitude;
      document.getElementById("locText").innerText = `Lat: ${currentLat}, Lon: ${currentLon}`;
      alert("Location found! " + currentLat + ", " + currentLon);
    },
    (err) => {
      alert("Location Error: " + err.message + " - Please Allow Location in browser!");
    }
  );
}

async function getShops() {
  if (!currentLat) { alert("Click Get My Location first!"); return; }
  const res = await fetch(API + `/shops/nearby?latitude=${currentLat}&longitude=${currentLon}&radius_km=50`);
  const shops = await res.json();
  const list = document.getElementById("shops");
  list.innerHTML = "";
  shops.shops.forEach(s => {
  list.innerHTML += `<div class="shop-card"><h3>🏪 ${s.shop_name}</h3><p>📍 ${s.distance_meters} meters away</p><p>⭐ Rating: ${s.rating || s.avg_rating || "No rating yet"}</p><a href="https://www.google.com/maps/search/?api=1&query=${s.shop_name}" target="_blank" style="display:inline-block;background:#4285F4;color:white;padding:8px 15px;border-radius:8px;text-decoration:none;margin-top:5px;">🗺️ View on Map</a><a href="https://www.google.com/maps/dir/?api=1&origin=${currentLat},${currentLon}&destination=${s.shop_name}" target="_blank" style="display:inline-block;background:#34A853;color:white;padding:8px 15px;border-radius:8px;text-decoration:none;margin-top:5px;margin-left:5px;">🚶 Get Directions</a></div>`;  });
}

loadNotes();
async function deleteNote(id){
  await fetch(API + "/items/" + id, {method: "DELETE"});
  loadNotes();
}
function editNote(id){
  let newName = prompt("New Title:");
  if(newName){
    fetch(API + "/items/" + id, {method: "PUT", headers: {"Content-Type": "application/json"}, body: JSON.stringify({item_name: newName, description: "updated", category: "test"})});
    loadNotes();
  }
}
function searchNotes(){
  let q = document.getElementById("search").value.toLowerCase();
  let notes = document.querySelectorAll(".note");
  notes.forEach(n => {
    if(n.innerText.toLowerCase().includes(q)){ n.style.display = "block"; }
    else { n.style.display = "none"; }
  });
}