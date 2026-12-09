import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Tebak Lagu", page_icon="🎧", layout="centered")

game_html = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; font-family: Arial, sans-serif; }
  body { background: #12161f; color: #fff; display: flex; flex-direction: column; align-items: center; padding: 12px; }
  .box { width: 100%; max-width: 400px; }
  h2 { text-align: center; margin-bottom: 12px; font-size: 22px; }
  .bar { display: flex; justify-content: space-between; background: #1e2530; padding: 10px 14px; border-radius: 10px; margin-bottom: 12px; font-weight: bold; }
  .card { background: #1e2530; border: 2px solid #ec4899; border-radius: 12px; padding: 14px; text-align: center; margin-bottom: 14px; }
  .card p { margin-bottom: 10px; font-weight: bold; font-size: 14px; color: #f9a8d4; }
  audio { width: 100%; height: 40px; }
  .opts { display: flex; flex-direction: column; gap: 8px; }
  button.opt { width: 100%; padding: 13px; font-size: 14px; font-weight: bold; background: #27303f; color: #fff; border: 1px solid #3b4659; border-radius: 9px; text-align: left; cursor: pointer; }
  button.opt.ok { background: #16a34a !important; border-color: #22c55e !important; }
  button.opt.no { background: #dc2626 !important; border-color: #ef4444 !important; }
  #msg { margin-top: 12px; padding: 10px; border-radius: 8px; text-align: center; font-weight: bold; display: none; }
  #nxt { width: 100%; margin-top: 10px; padding: 13px; font-size: 15px; font-weight: bold; background: #3b82f6; color: #fff; border: none; border-radius: 9px; cursor: pointer; display: none; }
</style>
</head>
<body>
<div class="box">
  <h2>🎧 Tebak Lagu</h2>
  <div class="bar"><div id="lives">❤️❤️❤️❤️❤️</div><div id="score">Skor: 0</div></div>
  <div class="card">
    <p id="st">⏳ Memuat suara lagu...</p>
    <audio id="pl" controls playsinline></audio>
  </div>
  <div class="opts" id="op"></div>
  <div id="msg"></div>
  <button id="nxt" onclick="nextQ()">➡️ Lagu Berikutnya</button>
</div>

<script>
const SONGS = [
  ["Hati-Hati di Jalan", "Tulus"], ["Sial", "Mahalini"], ["Komang", "Raim Laode"],
  ["Monokrom", "Tulus"], ["Melukis Senja", "Budi Doremi"], ["Tak Ingin Usai", "Keisya Levronka"],
  ["Akad", "Payung Teduh"], ["Laskar Pelangi", "Nidji"], ["Kangen", "Dewa 19"],
  ["Separuh Aku", "Noah"], ["Dan", "Sheila On 7"], ["Sephia", "Sheila On 7"],
  ["Evaluasi", "Hindia"], ["Bertaut", "Nadin Amizah"], ["Sempurna", "Andra and The Backbone"],
  ["Shape of You", "Ed Sheeran"], ["Perfect", "Ed Sheeran"], ["Blinding Lights", "The Weeknd"]
];
let score = 0, lives = 5, ans = "", done = false;
const pl = document.getElementById("pl"), st = document.getElementById("st"), op = document.getElementById("op"), msg = document.getElementById("msg"), nxt = document.getElementById("nxt");

function upd() {
  document.getElementById("lives").innerText = "❤️".repeat(Math.max(0, lives)) + "🖤".repeat(Math.max(0, 5 - lives));
  document.getElementById("score").innerText = "Skor: " + score;
}

async function getAudio(t, a) {
  const host = ["itunes", "apple", "com"].join(".");
  const url = "https://" + host + "/search?term=" + encodeURIComponent(t + " " + a) + "&media=music&entity=song&limit=3";
  try {
    const r = await fetch(url);
    const d = await r.json();
    for (let x of (d.results || [])) if (x.previewUrl) return x.previewUrl;
  } catch (e) {}
  return null;
}

async function nextQ() {
  if (lives <= 0) { score = 0; lives = 5; upd(); }
  done = false; msg.style.display = "none"; nxt.style.display = "none"; op.innerHTML = "";
  pl.pause(); pl.removeAttribute("src"); st.innerText = "⏳ Memuat potongan suara...";
  const shuf = [...SONGS].sort(() => Math.random() - 0.5);
  let pick = null, src = null;
  for (let [t, a] of shuf) {
    const l = await getAudio(t, a);
    if (l) { pick = [t, a]; src = l; break; }
  }
  if (!pick) { st.innerText = "❌ Gagal memuat audio. Ketuk Lanjut."; nxt.style.display = "block"; return; }
  ans = pick[0] + " - " + pick[1];
  pl.src = src;
  st.innerText = "🔊 Tekan Play & tebak lagunya!";
  const fake = SONGS.filter(s => s[0] !== pick[0]).sort(() => Math.random() - 0.5).slice(0, 3).map(s => s[0] + " - " + s[1]);
  const ch = [...fake, ans].sort(() => Math.random() - 0.5);
  ["A", "B", "C", "D"].forEach((k, i) => {
    const b = document.createElement("button");
    b.className = "opt";
    b.innerText = k + ". " + ch[i];
    b.onclick = () => check(b, ch[i]);
    op.appendChild(b);
  });
}

function check(btn, c) {
  if (done) return;
  done = true;
  document.querySelectorAll(".opt").forEach(b => { b.disabled = true; if (b.innerText.includes(ans)) b.classList.add("ok"); });
  msg.style.display = "block";
  if (c === ans) { score += 10; msg.style.background = "#14532d"; msg.style.color = "#86efac"; msg.innerText = "🎉 BENAR! +10 Poin"; }
  else { lives--; btn.classList.add("no"); msg.style.background = "#7f1d1d"; msg.style.color = "#fca5a5"; msg.innerText = "❌ SALAH! Jawaban: " + ans; }
  upd();
  nxt.innerText = lives <= 0 ? "🔄 Main Lagi dari Awal" : "➡️ Lagu Berikutnya";
  nxt.style.display = "block";
}
upd(); nextQ();
</script>
</body>
</html>"""

components.html(game_html, height=620)
