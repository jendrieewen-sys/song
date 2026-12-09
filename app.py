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
  .bar { display: flex; justify-content: space-between; background: #1e2530; padding: 10px 14px; border-radius: 10px; margin-bottom: 12px; font-weight: bold; font-size: 14px; }
  .card { background: #1e2530; border: 2px solid #ec4899; border-radius: 12px; padding: 14px; text-align: center; margin-bottom: 14px; }
  .card p { margin-bottom: 10px; font-weight: bold; font-size: 14px; color: #f9a8d4; }
  audio { width: 100%; height: 40px; }
  .opts { display: flex; flex-direction: column; gap: 8px; }
  button.opt { width: 100%; padding: 13px; font-size: 14px; font-weight: bold; background: #27303f; color: #fff; border: 1px solid #3b4659; border-radius: 9px; text-align: left; cursor: pointer; }
  button.opt.ok { background: #16a34a !important; border-color: #22c55e !important; }
  button.opt.no { background: #dc2626 !important; border-color: #ef4444 !important; }
  #msg { margin-top: 12px; padding: 10px; border-radius: 8px; text-align: center; font-weight: bold; display: none; }
  #nxt { width: 100%; margin-top: 10px; padding: 13px; font-size: 15px; font-weight: bold; background: #3b82f6; color: #fff; border: none; border-radius: 9px; cursor: pointer; display: none; }
  .summary { background: #1e2530; border: 2px solid #22c55e; border-radius: 14px; padding: 24px 16px; text-align: center; margin-top: 10px; }
  .summary h3 { color: #4ade80; font-size: 22px; margin-bottom: 12px; }
  .summary p { font-size: 16px; margin-bottom: 8px; line-height: 1.5; }
  .restart-btn { width: 100%; margin-top: 16px; padding: 14px; font-size: 16px; font-weight: bold; background: #22c55e; color: #052e16; border: none; border-radius: 10px; cursor: pointer; }
</style>
</head>
<body>
<div class="box">
  <h2>🎧 Tebak Lagu</h2>
  <div class="bar">
    <div id="prog">Lagu: 0 / 0</div>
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
  </div>

  <div id="end-area" style="display:none;"></div>
</div>

<script>
const SONGS = [
  // 18 Lagu Awal
  ["Hati-Hati di Jalan", "Tulus"], ["Sial", "Mahalini"], ["Komang", "Raim Laode"],
  ["Monokrom", "Tulus"], ["Melukis Senja", "Budi Doremi"], ["Tak Ingin Usai", "Keisya Levronka"],
  ["Akad", "Payung Teduh"], ["Laskar Pelangi", "Nidji"], ["Kangen", "Dewa 19"],
  ["Separuh Aku", "Noah"], ["Dan", "Sheila On 7"], ["Sephia", "Sheila On 7"],
  ["Evaluasi", "Hindia"], ["Bertaut", "Nadin Amizah"], ["Sempurna", "Andra and The Backbone"],
  ["Shape of You", "Ed Sheeran"], ["Perfect", "Ed Sheeran"], ["Blinding Lights", "The Weeknd"],

  // 22 Lagu Tambahan (Pop Indonesia & Barat Hits)
  ["Interaksi", "Tulus"], ["Manusia Kuat", "Tulus"], ["Bohongi Hati", "Mahalini"],
  ["Sisa Rasa", "Mahalini"], ["Pesan Terakhir", "Lyodra"], ["Sang Dewi", "Lyodra"],
  ["Tiara", "Raffa Affar"], [" Runtuh", "Feby Putri"], ["Janji Setia", "Tiara Andini"],
  ["Merasa Indah", "Tiara Andini"], ["Pupus", "Dewa 19"], ["Risalah Hati", "Dewa 19"],
  ["Yang Terdalam", "Noah"], ["Mungkin Nanti", "Peterpan"], ["Zona Nyaman", "Fourtwnty"],
  ["To the Bone", "Pamungkas"], ["Kenangan Manis", "Pamungkas"], ["Kukira Kau Rumah", "Amigdala"],
  ["Someone You Loved", "Lewis Capaldi"], ["As It Was", "Harry Styles"],
  ["Stay", "The Kid LAROI & Justin Bieber"], ["Cruel Summer", "Taylor Swift"]
];

let queue = [], totalSongs = SONGS.length, currentNum = 0, correctCount = 0, score = 0, ans = "", done = false;
const pl = document.getElementById("pl"), st = document.getElementById("st"), op = document.getElementById("op"), msg = document.getElementById("msg"), nxt = document.getElementById("nxt");

function startNewSession() {
  queue = [...SONGS].sort(() => Math.random() - 0.5);
  totalSongs = SONGS.length;
  currentNum = 0;
  correctCount = 0;
  score = 0;
  document.getElementById("game-area").style.display = "block";
  document.getElementById("end-area").style.display = "none";
  updHeader();
  nextQ();
}

function updHeader() {
  document.getElementById("prog").innerText = "Lagu: " + currentNum + " / " + totalSongs;
  document.getElementById("score").innerText = "Benar: " + correctCount + " | Poin: " + score;
}

function showSummary() {
  pl.pause();
  document.getElementById("game-area").style.display = "none";
  const endArea = document.getElementById("end-area");
  endArea.style.display = "block";
  endArea.innerHTML = `
    <div class="summary">
      <h3>🏆 Semua Lagu Selesai!</h3>
      <p>Total Lagu Dimainkan: <b>${totalSongs} Lagu</b></p>
      <p>Jawaban Benar: <b>${correctCount} dari ${totalSongs}</b></p>
      <p style="font-size:20px; color:#facc15; margin-top:10px;">Total Poin: <b>${score} Poin</b></p>
      <button class="restart-btn" onclick="startNewSession()">🔄 Main Lagi (Acak Ulang)</button>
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

  const fake = SONGS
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

startNewSession();
</script>
</body>
</html>"""

components.html(game_html, height=620)
