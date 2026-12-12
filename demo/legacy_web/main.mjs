import { ClockDemoModel, MODES, formatPair, two } from './model.mjs';

const model = new ClockDemoModel();
const $ = (id) => document.getElementById(id);

// Segment order matches seven_segment_decoder.v: {a,b,c,d,e,f,g}, active low.
const SEGMENTS = [
  ['a', 'b', 'c', 'd', 'e', 'f'],
  ['b', 'c'],
  ['a', 'b', 'd', 'e', 'g'],
  ['a', 'b', 'c', 'd', 'g'],
  ['b', 'c', 'f', 'g'],
  ['a', 'c', 'd', 'f', 'g'],
  ['a', 'c', 'd', 'e', 'f', 'g'],
  ['a', 'b', 'c'],
  ['a', 'b', 'c', 'd', 'e', 'f', 'g'],
  ['a', 'b', 'c', 'd', 'f', 'g'],
];

const SHAPES = {
  a: '13,5 49,5 44,11 18,11',
  b: '52,8 57,13 57,43 52,49 47,43 47,16',
  c: '52,53 57,58 57,87 52,93 47,84 47,60',
  d: '18,89 44,89 50,95 12,95',
  e: '10,53 15,60 15,84 10,93 5,87 5,58',
  f: '10,8 15,16 15,43 10,49 5,43 5,13',
  g: '17,47 45,47 50,50 45,53 17,53 12,50',
};

function digitSvg(number) {
  const active = new Set(SEGMENTS[number]);
  const polygons = Object.entries(SHAPES).map(([part, points]) =>
    `<polygon class="seg${active.has(part) ? ' on' : ''}" points="${points}"></polygon>`
  ).join('');
  return `<svg class="digit" viewBox="0 0 62 100" aria-hidden="true">${polygons}</svg>`;
}

function setIndicator(id, textId, value, onText, offText) {
  $(id).classList.toggle('active', Boolean(value));
  $(textId).textContent = value ? onText : offText;
}

function render() {
  const mode = MODES[model.mode];
  const display = model.display;
  const digits = `${two(display.left)}${two(display.right)}`.split('').map(Number);
  const html = [digitSvg(digits[0]), digitSvg(digits[1]),
    `<span class="decimal-point${model.blink ? ' on' : ''}" aria-hidden="true"></span>`,
    digitSvg(digits[2]), digitSvg(digits[3])].join('');

  $('seven-segment').innerHTML = html;
  $('seven-segment').setAttribute('aria-label', `LED 7 đoạn hiển thị ${formatPair(display.left, display.right)}; dấu chấm ${model.blink ? 'sáng' : 'tắt'}`);
  $('device-mode').textContent = mode.name;
  $('display-source').textContent = `${mode.display} · ${model.mode >= 5 ? 'MM:SS' : 'HH:MM'}`;
  $('display-field').textContent = `Trường chọn: ${mode.field}`;
  $('fsm-state').textContent = mode.code;
  $('fsm-description').textContent = mode.name;
  $('wall-time').textContent = `${formatPair(model.hh, model.mm)}:${two(model.ss)}`;
  $('alarm-time').textContent = formatPair(model.alarmHh, model.alarmMm);
  $('timer-time').textContent = formatPair(model.timerMm, model.timerSs);
  $('stopwatch-time').textContent = formatPair(model.stopwatchMm, model.stopwatchSs);
  $('timer-status').textContent = model.timerDone ? 'Hoàn tất · chờ xác nhận' : model.timerRunning ? 'Đang chạy' : 'Dừng';
  $('stopwatch-status').textContent = model.stopwatchRunning ? 'Đang chạy' : 'Dừng';
  $('last-event-text').textContent = model.lastEvent;

  setIndicator('alarm-enabled-indicator', 'alarm-enabled-text', model.alarmEnabled, 'BẬT', 'TẮT');
  setIndicator('alarm-output-indicator', 'alarm-output-text', model.alarmOut, '1', '0');
  setIndicator('count-enabled-indicator', 'count-enabled-text', model.countEnabled, '1', '0');

  const active = new Set(model.lastBlocks);
  document.querySelectorAll('.architecture-card').forEach((card) => {
    const blocks = card.dataset.blocks.split(',');
    card.classList.toggle('active', blocks.some((block) => active.has(block)));
  });
  $('signal-list').replaceChildren(...model.lastSignals.map((signal) => {
    const chip = document.createElement('code');
    chip.textContent = signal;
    return chip;
  }));
}

let playing = false;
let speed = 1;
let accumulated = 0;
let lastFrame = performance.now();

function setPlaying(value) {
  playing = value;
  accumulated = 0;
  lastFrame = performance.now();
  const button = $('play-button');
  button.textContent = playing ? 'Ⅱ Tạm dừng' : '▶ Chạy thời gian';
  button.setAttribute('aria-pressed', String(playing));
}

document.querySelectorAll('[data-press]').forEach((button) => {
  button.addEventListener('click', () => {
    model.press(button.dataset.press);
    render();
  });
});

document.querySelectorAll('[data-preset]').forEach((button) => {
  button.addEventListener('click', () => {
    setPlaying(false);
    model.preset(button.dataset.preset);
    render();
    document.getElementById('trinh-dien').scrollIntoView({ behavior: 'smooth', block: 'start' });
  });
});

$('play-button').addEventListener('click', () => setPlaying(!playing));
$('tick-button').addEventListener('click', () => { model.tick(); render(); });
$('reset-button').addEventListener('click', () => { setPlaying(false); model.reset(); render(); });
$('speed-select').addEventListener('change', (event) => {
  speed = Number(event.target.value);
  accumulated = 0;
  lastFrame = performance.now();
});

setInterval(() => {
  const now = performance.now();
  if (!playing || document.hidden) { lastFrame = now; return; }
  accumulated += Math.min((now - lastFrame) / 1000, .25) * speed;
  lastFrame = now;
  let ticks = 0;
  while (accumulated >= 1 && ticks < 20) {
    model.tick();
    accumulated -= 1;
    ticks += 1;
  }
  if (ticks) render();
}, 50);

const dialog = $('image-dialog');
document.querySelectorAll('[data-image]').forEach((button) => {
  button.addEventListener('click', () => {
    $('dialog-image').src = button.dataset.image;
    $('dialog-image').alt = button.dataset.caption;
    $('dialog-caption').textContent = button.dataset.caption;
    dialog.showModal();
  });
});
$('close-dialog').addEventListener('click', () => dialog.close());
dialog.addEventListener('click', (event) => { if (event.target === dialog) dialog.close(); });
dialog.addEventListener('close', () => { $('dialog-image').removeAttribute('src'); });

render();
