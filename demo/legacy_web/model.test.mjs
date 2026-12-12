import test from 'node:test';
import assert from 'node:assert/strict';
import { ClockDemoModel } from './model.mjs';

test('FSM navigation, setting and wall-clock enable match the RTL modes', () => {
  const m = new ClockDemoModel();
  m.press('mode');
  assert.equal(m.mode, 1);
  m.press('up');
  assert.equal(m.hh, 1);
  m.tick();
  assert.equal(m.ss, 0, 'wall clock pauses while setting time');
  m.press('next');
  assert.equal(m.mode, 2);
  m.press('up');
  assert.equal(m.mm, 1);
  m.press('mode');
  assert.equal(m.mode, 3);
  m.press('mode');
  assert.equal(m.mode, 5);
  m.press('mode');
  assert.equal(m.mode, 7);
  m.tick();
  assert.equal(m.ss, 1, 'wall clock runs on the stopwatch screen');
});

test('23:59:59 rolls over to 00:00:00', () => {
  const m = new ClockDemoModel();
  m.hh = 23; m.mm = 59; m.ss = 59;
  m.tick();
  assert.deepEqual([m.hh, m.mm, m.ss], [0, 0, 0]);
});

test('countdown runs in background, latches done and STOP acknowledges it', () => {
  const m = new ClockDemoModel().preset('timer');
  m.timerSs = 2;
  m.press('stop');
  assert.equal(m.timerRunning, true);
  m.press('mode'); // Leave the timer screen for the stopwatch screen.
  m.tick();
  assert.equal(m.timerSs, 1);
  m.tick();
  assert.equal(m.timerSs, 0);
  assert.equal(m.timerRunning, false);
  assert.equal(m.timerDone, true);
  assert.equal(m.alarmOut, true);
  m.press('stop');
  assert.equal(m.timerDone, false);
  assert.equal(m.stopwatchRunning, false, 'one STOP must not start stopwatch');
  m.press('mode'); // NORMAL_MODE
  m.press('mode'); // SET_TIME_HOUR
  m.press('mode'); // SET_ALARM_HOUR
  m.press('mode'); // SET_TIMER_MINUTE
  m.press('stop');
  assert.equal(m.timerRunning, false, '00:00 cannot start');
});

test('alarm triggers at matching minute and STOP suppresses retrigger', () => {
  const m = new ClockDemoModel().preset('alarm');
  for (let i = 0; i < 3; i += 1) m.tick();
  assert.deepEqual([m.hh, m.mm, m.ss], [6, 0, 0]);
  assert.equal(m.alarmRinging, true);
  m.press('stop');
  assert.equal(m.alarmRinging, false);
  assert.equal(m.alarmSuppressed, true);
  assert.equal(m.checkAlarm(), false);
});

test('manually changing the minute allows a new matching alarm after STOP', () => {
  const m = new ClockDemoModel().preset('alarm');
  for (let i = 0; i < 3; i += 1) m.tick();
  m.press('stop');
  m.press('mode').press('next'); // SET_TIME_MINUTE
  assert.equal(m.alarmSuppressed, true, 'changing screens keeps suppression');
  m.press('up'); // 06:01:00
  assert.deepEqual([m.hh, m.mm, m.ss], [6, 1, 0]);
  assert.equal(m.alarmSuppressed, false, 'changing the minute clears suppression');
  assert.equal(m.alarmRinging, false, 'the previous alarm time no longer matches');
  m.press('mode').press('next').press('up'); // Set alarm to 06:01.
  assert.deepEqual([m.alarmHh, m.alarmMm], [6, 1]);
  assert.equal(m.alarmRinging, true);
  assert.equal(m.alarmOut, true);
});

test('alarm times out after 60 ticks', () => {
  const m = new ClockDemoModel().preset('alarm');
  for (let i = 0; i < 3; i += 1) m.tick();
  for (let i = 0; i < 59; i += 1) m.tick();
  assert.equal(m.alarmRinging, true);
  m.tick();
  assert.equal(m.alarmRinging, false);
  assert.equal(m.alarmSuppressed, true);
});

test('STOP resolves simultaneous alarm and countdown completion', () => {
  const m = new ClockDemoModel().preset('alarm');
  m.mode = 7;
  m.ss = 59;
  m.timerSs = 1;
  m.timerRunning = true;
  m.tick();
  assert.equal(m.alarmRinging, true);
  assert.equal(m.timerDone, true);
  m.press('stop');
  assert.equal(m.alarmRinging, false);
  assert.equal(m.timerDone, false);
  assert.equal(m.stopwatchRunning, false);
});

test('stopwatch runs in background and resets only while paused', () => {
  const m = new ClockDemoModel().preset('stopwatch');
  m.press('stop');
  m.tick();
  m.press('up');
  assert.equal(m.stopwatchSs, 1);
  m.press('mode');
  m.tick();
  assert.equal(m.stopwatchSs, 2);
  assert.equal(m.ss, 2);
  for (let i = 0; i < 4; i += 1) m.press('mode');
  assert.equal(m.mode, 7);
  m.press('stop');
  m.press('up');
  assert.deepEqual([m.stopwatchMm, m.stopwatchSs], [0, 0]);
});

test('stopwatch reset signal is shown only when UP is accepted while paused', () => {
  const m = new ClockDemoModel().preset('stopwatch');
  m.press('stop').tick().press('up');
  assert.equal(m.stopwatchRunning, true);
  assert.equal(m.stopwatchSs, 1, 'UP leaves the running stopwatch unchanged');
  assert.ok(m.lastSignals.includes('btn_up_pulse'));
  assert.ok(!m.lastSignals.includes('stopwatch_reset_pulse'));
  assert.ok(!m.lastBlocks.includes('stopwatch'), 'ignored UP does not highlight a data update');
  m.press('stop').press('up');
  assert.deepEqual([m.stopwatchMm, m.stopwatchSs], [0, 0]);
  assert.ok(m.lastSignals.includes('stopwatch_reset_pulse'));
  assert.ok(m.lastBlocks.includes('stopwatch'));
});

test('display selects the expected register pair', () => {
  const m = new ClockDemoModel();
  m.hh = 12; m.mm = 34; m.alarmHh = 6; m.alarmMm = 30;
  m.timerMm = 1; m.timerSs = 2;
  m.stopwatchMm = 3; m.stopwatchSs = 4;
  assert.deepEqual([m.display.left, m.display.right], [12, 34]);
  m.mode = 3;
  assert.deepEqual([m.display.left, m.display.right], [6, 30]);
  m.mode = 5;
  assert.deepEqual([m.display.left, m.display.right], [1, 2]);
  m.mode = 7;
  assert.deepEqual([m.display.left, m.display.right], [3, 4]);
});
