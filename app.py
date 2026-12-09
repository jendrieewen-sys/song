<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<title>Tebak Lagu Suara Asli</title>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', Arial, sans-serif; }
  body { background: #12161f; color: #ffffff; display: flex; flex-direction: column; align-items: center; padding: 18px; min-height: 100vh; }
  .container { width: 100%; max-width: 420px; }
  h2 { text-align: center; margin-bottom: 14px; font-size: 24px; }
  .top-bar { display: flex; justify-content: space-between; align-items: center; background: #1e2530; padding: 12px 16px; border-radius: 12px; margin-bottom: 14px; font-weight: bold; font-size: 16px; }
  .audio-card { background: #1e2530; border: 2px solid #ec4899; border-radius: 14px; padding: 16px; text-align: center; margin-bottom: 16px; }
  .audio-card p { margin-bottom: 12px; font-weight: bold; font-size: 15px; color: #f9a8d4; }
  audio { width: 100%; height: 42px; border-radius: 8px; }
  .options { display: flex; flex-direction: column; gap: 10px; }
  button.opt-btn {
    width: 100%; padding: 15px 14px; font-size: 15px; font-weight: bold;
    background: #27303f; color: #ffffff; border: 1px solid #3b4659;
    border-radius: 10px; text-align: left; cursor: pointer; transition: 0.15s;
  }
  button.opt-btn:active { transform: scale(0.98); }
  button.opt-btn.correct { background: #16a34a !important; border-color: #22c55e !important; }
  button.opt-btn.wrong { background: #dc2626 !important; border-color: #ef4444 !important; }
  button.opt-btn:disabled { cursor: default; opacity: 0.9; }
  #msg { margin-top: 14px; padding: 12px; border-radius: 10px; text-align: center; font-weight: bold; display: none; }
  #next-btn {
    width: 100%; margin-top: 12px; padding: 15px; font-size: 16px; font-weight: bold;
    background: #3b82f6; color: #fff; border: none; border-radius: 10px; cursor: pointer; display: none;
  }
</style>
</head>
<body>

<div class="container">
  <h2>🎧 Tebak Lagu</h2>

  <div class="top-bar">
    <div id="lives">❤️❤️❤️❤️❤️</div>
    <div id="score">Skor: 0</div>
  </div>

  <div class="audio-card">
    <p id="status-text">⏳ Memuat suara lagu...</p>
    <audio id="player" controls playsinline></audio>
  </div>

  <div class="options" id="options-box"></div>
  <div id="msg"></div>
  <button id="next-btn" onclick="nextQuestion()">➡️ Lagu Berikutnya</button>
</div>

<script>
const SONGS = [
  ["Hati-Hati di Jalan", "Tulus"],
  ["Sial", "Mahalini"],
  ["Komang", "Raim Laode"],
  ["Monokrom", "Tulus"],
  ["Melukis Senja", "Budi Doremi"],
  ["Tak Ingin Usai", "Keisya Levronka"],
  ["Akad", "Payung Teduh"],
  ["Laskar Pelangi", "Nidji"],
  ["Kangen", "Dewa 19"],
  ["Separuh Aku", "Noah"],
  ["Dan", "Sheila On 7"],
  ["Sephia", "Sheila On 7"],
  ["Evaluasi", "Hindia"],
  ["Bertaut", "Nadin Amizah"],
  ["Sempurna", "Andra and The Backbone"],
  ["Shape of You", "Ed Sheeran"],
  ["Perfect", "Ed Sheeran"],
  ["Blinding Lights", "The Weeknd"],
  ["As It Was", "Harry Styles"],
  ["Welcome to the Black Parade", "My Chemical Romance"],
  ["Helena", "My Chemical Romance"]
];

let score = 0;
let lives = 5;
let correctAnswer = "";
let answered = false;

const player = document.getElementById("player");
const statusText = document.getElementById("status-text");
const optionsBox = document.getElementById("options-box");
const msgBox = document.getElementById("msg");
const nextBtn = document.getElementById("next-btn");

function updateHeader() {
  document.getElementById("lives").innerText = "❤️".repeat(Math.max(0, lives)) + "🖤".repeat(Math.max(0, 5 - lives));
  document.getElementById("score").innerText = "Skor: " + score;
}

async function fetchPreview(title, artist) {
  const term = encodeURIComponent(title + " " + artist);
  const url = "https://apple.com" + term + "&media=music&entity=song&limit=3";
  try {
    const res = await fetch(url);
    const data = await res.json();
    if (data.results && data.results.length > 0) {
      for (let item of data.results) {
        if (item.previewUrl) return item.previewUrl;
      }
    }
  } catch (e) {}
  return null;
}

async function nextQuestion() {
  if (lives <= 0) {
    score = 0;
    lives = 5;
    updateHeader();
  }

  answered = false;
  msgBox.style.display = "none";
  nextBtn.style.display = "none";
  optionsBox.innerHTML = "";
  player.pause();
  player.removeAttribute("src");
  statusText.innerText = "⏳ Memuat potongan suara lagu...";

  const shuffled = [...SONGS].sort(() => Math.random() - 0.5);
  let chosen = null;
  let audioUrl = null;

  for (let [title, artist] of shuffled) {
    const link = await fetchPreview(title, artist);
    if (link) {
      chosen = [title, artist];
      audioUrl = link;
      break;
    }
  }

  if (!chosen) {
    statusText.innerText = "❌ Gagal memuat audio. Cek koneksi internet lalu ketuk Lanjut.";
    nextBtn.style.display = "block";
    return;
  }

  correctAnswer = chosen[0] + " - " + chosen[1];
  player.src = audioUrl;
  statusText.innerText = "🔊 Tekan Play di bawah & tebak judul lagunya!";

  const distractors = SONGS
    .filter(s => s[0] !== chosen[0])
    .sort(() => Math.random() - 0.5)
    .slice(0, 3)
    .map(s => s[0] + " - " + s[1]);

  const choices = [...distractors, correctAnswer].sort(() => Math.random() - 0.5);
  const letters = ["A", "B", "C", "D"];

  choices.forEach((choice, idx) => {
    const btn = document.createElement("button");
    btn.className = "opt-btn";
    btn.innerText = letters[idx] + ".  " + choice;
    btn.onclick = () => checkAnswer(btn, choice);
    optionsBox.appendChild(btn);
  });
}

function checkAnswer(selectedBtn, choice) {
  if (answered) return;
  answered = true;

  const allBtns = document.querySelectorAll(".opt-btn");
  allBtns.forEach(b => {
    b.disabled = true;
    if (b.innerText.includes(correctAnswer)) b.classList.add("correct");
  });

  msgBox.style.display = "block";
  if (choice === correctAnswer) {
    score += 10;
    msgBox.style.background = "#14532d";
    msgBox.style.color = "#86efac";
    msgBox.innerText = "🎉 BENAR! +10 Poin";
  } else {
    lives -= 1;
    selectedBtn.classList.add("wrong");
    msgBox.style.background = "#7f1d1d";
    msgBox.style.color = "#fca5a5";
    msgBox.innerText = "❌ SALAH! Jawabannya: " + correctAnswer;
  }

  updateHeader();

  if (lives <= 0) {
    nextBtn.innerText = "🔄 Game Over! Main Lagi dari Awal";
  } else {
    nextBtn.innerText = "➡️ Lagu Berikutnya";
  }
  nextBtn.style.display = "block";
}

updateHeader();
nextQuestion();
</script>
</body>
</html>
