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
  .menu-box { background: #1e2530; border: 2px solid #3b4659; border-radius: 14px; padding: 20px 16px; text-align: center; margin-top: 10px; }
  .menu-box p { font-size: 15px; color: #cbd5e1; margin-bottom: 16px; }
  .genre-btn { width: 100%; padding: 15px; font-size: 16px; font-weight: bold; color: #fff; border: none; border-radius: 10px; cursor: pointer; margin-bottom: 12px; display: flex; justify-content: space-between; align-items: center; }
  .btn-rock { background: linear-gradient(135deg, #dc2626, #991b1b); border: 1px solid #f87171; }
  .btn-sad { background: linear-gradient(135deg, #2563eb, #1e40af); border: 1px solid #60a5fa; }
  .bar { display: flex; justify-content: space-between; background: #1e2530; padding: 10px 14px; border-radius: 10px; margin-bottom: 12px; font-weight: bold; font-size: 13px; }
  .card { background: #1e2530; border: 2px solid #ec4899; border-radius: 12px; padding: 14px; text-align: center; margin-bottom: 14px; }
  .card p { margin-bottom: 10px; font-weight: bold; font-size: 14px; color: #f9a8d4; }
  audio { width: 100%; height: 40px; }
  .opts { display: flex; flex-direction: column; gap: 8px; }
  button.opt { width: 100%; padding: 13px; font-size: 14px; font-weight: bold; background: #27303f; color: #fff; border: 1px solid #3b4659; border-radius: 9px; text-align: left; cursor: pointer; }
  button.opt.ok { background: #16a34a !important; border-color: #22c55e !important; }
  button.opt.no { background: #dc2626 !important; border-color: #ef4444 !important; }
  #msg { margin-top: 12px; padding: 10px; border-radius: 8px; text-align: center; font-weight: bold; display: none; }
  #nxt { width: 100%; margin-top: 10px; padding: 13px; font-size: 15px; font-weight: bold; background: #3b82f6; color: #fff; border: none; border-radius: 9px; cursor: pointer; display: none; }
  .back-btn { width: 100%; margin-top: 10px; padding: 10px; font-size: 13px; font-weight: bold; background: transparent; color: #94a3b8; border: 1px solid #334155; border-radius: 8px; cursor: pointer; }
  .summary { background: #1e2530; border: 2px solid #22c55e; border-radius: 14px; padding: 24px 16px; text-align: center; margin-top: 10px; }
  .summary h3 { color: #4ade80; font-size: 22px; margin-bottom: 12px; }
  .summary p { font-size: 16px; margin-bottom: 8px; line-height: 1.5; }
  .restart-btn { width: 100%; margin-top: 14px; padding: 14px; font-size: 15px; font-weight: bold; background: #22c55e; color: #052e16; border: none; border-radius: 10px; cursor: pointer; }
</style>
</head>
<body>
<div class="box">
  <h2>🎧 Tebak Lagu</h2>

  <!-- Menu Pilih Genre -->
  <div id="menu-area" class="menu-box">
    <p>Pilih genre musik yang ingin dimainkan:</p>
    <button class="genre-btn btn-rock" onclick="selectGenre('rock')">
      <span>🎸 Genre ROCK</span>
      <span>20 Lagu</span>
    </button>
    <button class="genre-btn btn-sad" onclick="selectGenre('sad')">
      <span>🌧️ Genre SAD</span>
      <span>20 Lagu</span>
    </button>
  </div>

  <!-- Area Permainan -->
  <div id="game-wrapper" style="display:none;">
    <div class="bar">
      <div id="prog">Lagu: 0 / 20</div>
      <div id="score">Benar: 0 | Poin: 0</div>
    </div>

    <div id="game-area">
      <div class="card">
        <p id="st">⏳ Memuat suara lagu...</p>
        <audio id="pl" controls playsinline></audio>
      </div>
      <div class="opts" id="op"></div>
      <div id="msg"></div>
      <button id="nxt" onclick="nextQ()">➡️ Lagu Berikutnya</button>
      <button class="back-btn" onclick="backToMenu()">⬅️ Ganti Genre</button>
    </div>

    <div id="end-area" style="display:none;"></div>
  </div>
</div>

<script>
const SONG_BANK = {
  rock: [
    // Green Day (7 Lagu)
    ["American Idiot", "Green Day"], ["Boulevard of Broken Dreams", "Green Day"],
    ["Wake Me Up When September Ends", "Green Day"], ["21 Guns", "Green Day"],
    ["Basket Case", "Green Day"], ["Good Riddance (Time of Your Life)", "Green Day"],
    ["Holiday", "Green Day"],

    // My Chemical Romance / MCR (7 Lagu)
    ["Welcome to the Black Parade", "My Chemical Romance"], ["Helena", "My Chemical Romance"],
    ["I'm Not Okay (I Promise)", "My Chemical Romance"], ["Teenagers", "My Chemical Romance"],
    ["Famous Last Words", "My Chemical Romance"], ["I Don't Love You", "My Chemical Romance"],
    ["The Ghost of You", "My Chemical Romance"],

    // Avenged Sevenfold / A7X (6 Lagu)
    ["Dear God", "Avenged Sevenfold"], ["A Little Piece of Heaven", "Avenged Sevenfold"],
    ["Nightmare", "Avenged Sevenfold"], ["Bat Country", "Avenged Sevenfold"],
    ["Afterlife", "Avenged Sevenfold"], ["So Far Away", "Avenged Sevenfold"]
  ],
  sad: [
    // Adele (7 Lagu)
    ["Hello", "Adele"], ["Someone Like You", "Adele"],
    ["Rolling in the Deep", "Adele"], ["Easy On Me", "Adele"],
    ["Set Fire to the Rain", "Adele"], ["When We Were Young", "Adele"],
    ["Love in the Dark", "Adele"],

    // Billie Eilish (7 Lagu)
    ["lovely", "Billie Eilish"], ["when the party's over", "Billie Eilish"],
    ["Happier Than Ever", "Billie Eilish"], ["What Was I Made For?", "Billie Eilish"],
    ["ocean eyes", "Billie Eilish"], ["everything i wanted", "Billie Eilish"],
    ["idontwannabeyouanymore", "Billie Eilish"],

    // Radiohead (6 Lagu)
    ["Creep", "Radiohead"], ["No Surprises", "Radiohead"],
    ["Karma Police", "Radiohead"], ["High and Dry", "Radiohead"],
    ["Fake Plastic Trees", "Radiohead"], ["Exit Music (For a Film)", "Radiohead"]
  ]
};

let currentGenre = "rock", activeSongs = [], queue = [], totalSongs = 20, currentNum = 0, correctCount = 0, score = 0, ans = "", done = false;
const pl = document.getElementById("pl"), st = document.getElementById("st"), op = document.getElementById("op"), msg = document.getElementById("msg"), nxt = document.getElementById("nxt");

function selectGenre(genre) {
  currentGenre = genre;
  activeSongs = SONG_BANK[genre];
  document.getElementById("menu-area").style.display = "none";
  document.getElementById("game-wrapper").style.display = "block";
  startNewSession();
}

function backToMenu() {
  pl.pause();
  pl.removeAttribute("src");
  document.getElementById("game-wrapper").style.display = "none";
  document.getElementById("menu-area").style.display = "block";
}

function startNewSession() {
  queue = [...activeSongs].sort(() => Math.random() - 0.5);
  totalSongs = activeSongs.length;
  currentNum = 0;
  correctCount = 0;
  score = 0;
  document.getElementById("game-area").style.display = "block";
  document.getElementById("end-area").style.display = "none";
  updHeader();
  nextQ();
}

function updHeader() {
  const label = currentGenre === "rock" ? "🎸 ROCK" : "🌧️ SAD";
  document.getElementById("prog").innerText = label + " | " + currentNum + "/" + totalSongs;
  document.getElementById("score").innerText = "Benar: " + correctCount + " | Poin: " + score;
}

function showSummary() {
  pl.pause();
  document.getElementById("game-area").style.display = "none";
  const endArea = document.getElementById("end-area");
  const genreTitle = currentGenre === "rock" ? "Genre ROCK" : "Genre SAD";
  endArea.style.display = "block";
  endArea.innerHTML = `
    <div class="summary">
      <h3>🏆 ${genreTitle} Selesai!</h3>
      <p>Total Lagu Dimainkan: <b>${totalSongs} Lagu</b></p>
      <p>Jawaban Benar: <b>${correctCount} dari ${totalSongs}</b></p>
      <p style="font-size:20px; color:#facc15; margin-top:10px;">Total Poin: <b>${score} Poin</b></p>
      <button class="restart-btn" onclick="startNewSession()">🔄 Main Lagi (${genreTitle})</button>
      <button class="back-btn" onclick="backToMenu()">⬅️ Pilih Genre Lain</button>
    </div>
  `;
}

async function getAudio(t, a) {
  const host = ["itunes", "apple", "com"].join(".");
  const url = "https://" + host + "/search?term=" + encodeURIComponent(t.trim() + " " + a.trim()) + "&media=music&entity=song&limit=3";
  try {
    const r = await fetch(url);
    const d = await r.json();
    for (let x of (d.results || [])) if (x.previewUrl) return x.previewUrl;
  } catch (e) {}
  return null;
}

async function nextQ() {
  if (queue.length === 0) {
    showSummary();
    return;
  }

  done = false;
  msg.style.display = "none";
  nxt.style.display = "none";
  op.innerHTML = "";
  pl.pause();
  pl.removeAttribute("src");
  st.innerText = "⏳ Memuat potongan suara...";

  let pick = null, src = null;
  while (queue.length > 0) {
    const candidate = queue.shift();
    currentNum++;
    updHeader();
    const l = await getAudio(candidate[0], candidate[1]);
    if (l) {
      pick = [candidate[0].trim(), candidate[1].trim()];
      src = l;
      break;
    }
  }

  if (!pick) {
    showSummary();
    return;
  }

  ans = pick[0] + " - " + pick[1];
  pl.src = src;
  st.innerText = "🔊 Tekan Play & tebak lagunya!";

  const fake = activeSongs
    .filter(s => s[0].trim() !== pick[0])
    .sort(() => Math.random() - 0.5)
    .slice(0, 3)
    .map(s => s[0].trim() + " - " + s[1].trim());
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
document.querySelectorAll(".opt").forEach(b => {
b.disabled = true;
if (b.innerText.includes(ans)) b.classList.add("ok");
});
msg.style.display = "block";
if (c === ans) {
correctCount++;
score += 10;
msg.style.background = "#14532d";
msg.style.color = "#86efac";
msg.innerText = "🎉 BENAR! +10 Poin";
} else {
btn.classList.add("no");
msg.style.background = "#7f1d1d";
msg.style.color = "#fca5a5";
msg.innerText = "❌ SALAH! Jawaban: " + ans;
}
updHeader();
nxt.innerText = queue.length === 0 ? "🏁 Lihat Hasil Akhir" : "➡️ Lagu Berikutnya";
nxt.style.display = "block";
}
</script>
</body>
</html>
"""
components.html(game_html, height=650)
