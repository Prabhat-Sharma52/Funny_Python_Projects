
document.addEventListener('DOMContentLoaded', () => {
  let startTime = 0;
  let elapsedTime = 0;
  let timerInterval = null;
  let isRunning = false;
  let soundEnabled = true;
  let laps = [];

  const display = document.getElementById('display');
  const needle = document.getElementById('needle');
  const statusText = document.getElementById('status-text');
  const ticksContainer = document.getElementById('ticks');
  const soundBtn = document.getElementById('sound-btn');

  const startBtn = document.getElementById('start-btn');
  const stopBtn = document.getElementById('stop-btn');
  const lapBtn = document.getElementById('lap-btn');
  const resetBtn = document.getElementById('reset-btn');

  const lapsList = document.getElementById('laps');
  const lapHeader = document.getElementById('lap-header');

  // 1. 60 सेकंड के टिक-मार्क्स बनाएं
  for (let i = 0; i < 60; i++) {
    const tick = document.createElement('div');
    tick.classList.add('tick');
    if (i % 5 === 0) tick.classList.add('major');
    tick.style.transform = `rotate(${i * 6}deg)`;
    ticksContainer.appendChild(tick);
  }

  // 2. सुरक्षित बीप साउंड सिस्टम (बिना किसी एरर के)
  let audioCtx = null;
  function playBeep(frequency = 850, duration = 0.06) {
    if (!soundEnabled) return;
    try {
      if (!audioCtx) {
        const AudioContextClass = window.AudioContext || window.webkitAudioContext;
        if (AudioContextClass) audioCtx = new AudioContextClass();
      }
      if (!audioCtx) return;
      if (audioCtx.state === 'suspended') audioCtx.resume();

      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = 'sine';
      osc.frequency.setValueAtTime(frequency, audioCtx.currentTime);
      gain.gain.setValueAtTime(0.12, audioCtx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + duration);

      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start();
      osc.stop(audioCtx.currentTime + duration);
    } catch (err) {
      // अगर ब्राउज़र साउंड ब्लॉक करे तो भी घड़ी चलती रहे
    }
  }

  soundBtn.addEventListener('click', () => {
    soundEnabled = !soundEnabled;
    soundBtn.textContent = soundEnabled ? '🔊 Sound: ON' : '🔇 Sound: OFF';
  });

  // 3. समय और सुई को अपडेट करने का फंक्शन
  function formatTime(ms) {
    const totalSeconds = Math.floor(ms / 1000);
    const minutes = Math.floor(totalSeconds / 60);
    const seconds = totalSeconds % 60;
    const centiseconds = Math.floor((ms % 1000) / 10);

    const pad = (n) => String(n).padStart(2, '0');
    return `${pad(minutes)}:${pad(seconds)}.${pad(centiseconds)}`;
  }

  function updateUI() {
    elapsedTime = Date.now() - startTime;
    display.textContent = formatTime(elapsedTime);

    const degrees = ((elapsedTime % 60000) / 60000) * 360;
    needle.style.transform = `rotate(${degrees}deg)`;
  }

  // 4. START बटन
  function startTimer() {
    if (isRunning) return;
    playBeep(1000, 0.06);

    startTime = Date.now() - elapsedTime;
    isRunning = true;
    timerInterval = setInterval(updateUI, 10);

    statusText.textContent = 'RUNNING';
    statusText.className = 'status-text running';

    startBtn.disabled = true;
    stopBtn.disabled = false;
    lapBtn.disabled = false;
    resetBtn.disabled = false;
  }

  // 5. STOP बटन
  function stopTimer() {
    if (!isRunning) return;
    playBeep(600, 0.08);

    clearInterval(timerInterval);
    timerInterval = null;
    isRunning = false;

    statusText.textContent = 'STOPPED';
    statusText.className = 'status-text stopped';

    startBtn.disabled = false;
    stopBtn.disabled = true;
    lapBtn.disabled = true;
  }

  // 6. LAP बटन
  function recordLap() {
    if (!isRunning) return;
    playBeep(1250, 0.05);

    const prevTotal = laps.length > 0 ? laps[laps.length - 1].total : 0;
    laps.push({
      number: laps.length + 1,
      split: elapsedTime - prevTotal,
      total: elapsedTime
    });

    renderLaps();
  }

  function renderLaps() {
    lapHeader.style.display = 'flex';
    lapsList.innerHTML = '';

    let minSplit = Infinity;
    let maxSplit = -Infinity;

    if (laps.length >= 2) {
      laps.forEach(l => {
        if (l.split < minSplit) minSplit = l.split;
        if (l.split > maxSplit) maxSplit = l.split;
      });
    }

    [...laps].reverse().forEach(lap => {
      const li = document.createElement('li');
      if (laps.length >= 2) {
        if (lap.split === minSplit) li.classList.add('fastest');
        else if (lap.split === maxSplit) li.classList.add('slowest');
      }

      li.innerHTML = `
        <span>#${String(lap.number).padStart(2, '0')}</span>
        <span>+${formatTime(lap.split)}</span>
        <span>${formatTime(lap.total)}</span>
      `;
      lapsList.appendChild(li);
    });
  }

  // 7. RESET बटन
  function resetTimer() {
    playBeep(450, 0.1);
    clearInterval(timerInterval);
    timerInterval = null;
    isRunning = false;
    elapsedTime = 0;
    laps = [];

    display.textContent = '00:00.00';
    needle.style.transform = 'rotate(0deg)';
    statusText.textContent = 'READY';
    statusText.className = 'status-text';

    startBtn.disabled = false;
    stopBtn.disabled = true;
    lapBtn.disabled = true;
    resetBtn.disabled = true;

    lapHeader.style.display = 'none';
    lapsList.innerHTML = '';
  }

  // क्लिक इवेंट्स
  startBtn.addEventListener('click', startTimer);
  stopBtn.addEventListener('click', stopTimer);
  lapBtn.addEventListener('click', recordLap);
  resetBtn.addEventListener('click', resetTimer);
});
