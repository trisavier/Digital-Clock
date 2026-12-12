// Functional presentation model based on the project's RTL modules.
// One call to tick() represents one tick_1hz event, not a 50 MHz RTL cycle.

export const MODES = Object.freeze([
  { code: 'NORMAL_MODE', name: 'Xem giờ', display: 'Giờ hiện tại', field: 'HH:MM' },
  { code: 'SET_TIME_HOUR', name: 'Chỉnh giờ', display: 'Giờ hiện tại', field: 'Giờ' },
  { code: 'SET_TIME_MINUTE', name: 'Chỉnh phút', display: 'Giờ hiện tại', field: 'Phút' },
  { code: 'SET_ALARM_HOUR', name: 'Cài giờ báo thức', display: 'Báo thức', field: 'Giờ' },
  { code: 'SET_ALARM_MINUTE', name: 'Cài phút báo thức', display: 'Báo thức', field: 'Phút' },
  { code: 'SET_TIMER_MINUTE', name: 'Cài phút đếm ngược', display: 'Đếm ngược', field: 'Phút' },
  { code: 'SET_TIMER_SECOND', name: 'Cài giây đếm ngược', display: 'Đếm ngược', field: 'Giây' },
  { code: 'STOPWATCH_MODE', name: 'Đồng hồ bấm giờ', display: 'Bấm giờ', field: 'MM:SS' },
]);

const MODE_NEXT = [1, 3, 3, 5, 5, 7, 7, 0];
const FIELD_NEXT = [0, 2, 1, 4, 3, 6, 5, 7];
const TWO = new Intl.NumberFormat('en-US', { minimumIntegerDigits: 2 });

export function two(value) {
  return TWO.format(value);
}

export function formatPair(left, right) {
  return `${two(left)}:${two(right)}`;
}

export class ClockDemoModel {
  constructor() {
    this.reset();
  }

  reset() {
    this.mode = 0;
    this.hh = 0;
    this.mm = 0;
    this.ss = 0;
    this.alarmHh = 6;
    this.alarmMm = 0;
    this.alarmEnabled = false;
    this.alarmRinging = false;
    this.alarmSuppressed = false;
    this.alarmSeconds = 0;
    this.timerMm = 0;
    this.timerSs = 0;
    this.timerRunning = false;
    this.timerDone = false;
    this.stopwatchMm = 0;
    this.stopwatchSs = 0;
    this.stopwatchRunning = false;
    this.blink = false;
    this.steps = 0;
    this.lastSignals = ['reset_n'];
    this.lastBlocks = ['control_fsm', 'time_counter', 'alarm_register', 'countdown_timer', 'stopwatch'];
    this.lastEvent = 'Reset: 00:00:00; báo thức 06:00 và đang tắt.';
    return this;
  }

  get countEnabled() {
    return this.mode === 0 || this.mode === 7;
  }

  get alarmOut() {
    return this.alarmRinging || this.timerDone;
  }

  get display() {
    if (this.mode === 3 || this.mode === 4) {
      return { left: this.alarmHh, right: this.alarmMm, type: 'alarm' };
    }
    if (this.mode === 5 || this.mode === 6) {
      return { left: this.timerMm, right: this.timerSs, type: 'timer' };
    }
    if (this.mode === 7) {
      return { left: this.stopwatchMm, right: this.stopwatchSs, type: 'stopwatch' };
    }
    return { left: this.hh, right: this.mm, type: 'clock' };
  }

  record(message, signals = [], blocks = []) {
    this.steps += 1;
    this.lastEvent = message;
    this.lastSignals = signals;
    this.lastBlocks = blocks;
    return this;
  }

  checkAlarm() {
    if (this.alarmEnabled && this.hh === this.alarmHh && this.mm === this.alarmMm &&
        this.ss === 0 && !this.alarmSuppressed && !this.alarmRinging) {
      this.alarmRinging = true;
      this.alarmSeconds = 0;
      return true;
    }
    return false;
  }

  press(button) {
    if (button === 'reset') return this.reset();
    if (button === 'mode') {
      this.mode = MODE_NEXT[this.mode];
      return this.record(`MODE → ${MODES[this.mode].name}.`,
        ['btn_mode_pulse', 'mode', 'count_en'], ['button_conditioner', 'control_fsm']);
    }
    if (button === 'next') {
      this.mode = FIELD_NEXT[this.mode];
      return this.record(`NEXT → ${MODES[this.mode].name}.`,
        ['btn_next_pulse', 'mode'], ['button_conditioner', 'control_fsm']);
    }
    if (button === 'alarm') {
      this.alarmEnabled = !this.alarmEnabled;
      const triggered = this.checkAlarm();
      return this.record(`ALARM → ${this.alarmEnabled ? 'bật' : 'tắt'}${triggered ? '; báo thức kích hoạt' : ''}.`,
        ['btn_alarm_enable_pulse', 'alarm_en', ...(triggered ? ['alarm_out'] : [])],
        ['button_conditioner', 'alarm_register', ...(triggered ? ['alarm_controller'] : [])]);
    }
    if (button === 'up') return this.pressUp();
    if (button === 'stop') return this.pressStop();
    throw new Error(`Unknown button: ${button}`);
  }

  pressUp() {
    let message = 'UP: chế độ này không thay đổi dữ liệu.';
    let signal = null;
    let block = 'control_fsm';
    switch (this.mode) {
      case 1:
        this.hh = (this.hh + 1) % 24;
        message = `UP: giờ hiện tại → ${formatPair(this.hh, this.mm)}.`;
        signal = 'inc_time_hh'; block = 'time_counter'; break;
      case 2:
        this.mm = (this.mm + 1) % 60;
        // alarm_controller clears suppression on any change of minute.
        this.alarmSuppressed = false;
        message = `UP: phút hiện tại → ${formatPair(this.hh, this.mm)}.`;
        signal = 'inc_time_mm'; block = 'time_counter'; break;
      case 3:
        this.alarmHh = (this.alarmHh + 1) % 24;
        message = `UP: giờ báo thức → ${formatPair(this.alarmHh, this.alarmMm)}.`;
        signal = 'inc_alarm_hh'; block = 'alarm_register'; break;
      case 4:
        this.alarmMm = (this.alarmMm + 1) % 60;
        message = `UP: phút báo thức → ${formatPair(this.alarmHh, this.alarmMm)}.`;
        signal = 'inc_alarm_mm'; block = 'alarm_register'; break;
      case 5:
        signal = 'inc_timer_mm'; block = 'countdown_timer';
        if (!this.timerRunning) {
          this.timerMm = (this.timerMm + 1) % 60;
          this.timerDone = false;
          message = `UP: đếm ngược → ${formatPair(this.timerMm, this.timerSs)}.`;
        } else message = 'UP: bộ đếm đang chạy; không thay đổi giá trị cài đặt.';
        break;
      case 6:
        signal = 'inc_timer_ss'; block = 'countdown_timer';
        if (!this.timerRunning) {
          this.timerSs = (this.timerSs + 1) % 60;
          this.timerDone = false;
          message = `UP: đếm ngược → ${formatPair(this.timerMm, this.timerSs)}.`;
        } else message = 'UP: bộ đếm đang chạy; không thay đổi giá trị cài đặt.';
        break;
      case 7:
        block = 'digital_clock_top';
        if (!this.stopwatchRunning) {
          signal = 'stopwatch_reset_pulse'; block = 'stopwatch';
          this.stopwatchMm = 0;
          this.stopwatchSs = 0;
          message = 'UP: đồng hồ bấm giờ trở về 00:00.';
        } else message = 'UP: đồng hồ bấm giờ đang chạy; không thể đặt lại.';
        break;
      default: break;
    }
    this.checkAlarm();
    return this.record(message,
      ['btn_up_pulse', ...(signal ? [signal] : [])],
      ['button_conditioner', 'control_fsm', block]);
  }

  pressStop() {
    const hadRinging = this.alarmRinging;
    const hadDone = this.timerDone;
    const parts = [];
    const signals = ['btn_stop_pulse'];
    const blocks = ['button_conditioner', 'digital_clock_top'];

    if (hadRinging) {
      this.alarmRinging = false;
      this.alarmSuppressed = true;
      this.alarmSeconds = 0;
      parts.push('dừng báo thức');
      blocks.push('alarm_controller');
    }

    const showTimer = this.mode === 5 || this.mode === 6;
    const showStopwatch = this.mode === 7;
    const timerButton = hadDone || (!hadRinging && (showTimer || (this.timerRunning && !showStopwatch)));

    if (timerButton) {
      signals.push('timer_button_pulse');
      blocks.push('countdown_timer');
      if (hadDone) {
        this.timerDone = false;
        parts.push('xác nhận đếm ngược hoàn tất');
      } else if (this.timerRunning) {
        this.timerRunning = false;
        parts.push('tạm dừng đếm ngược');
      } else if (this.timerMm !== 0 || this.timerSs !== 0) {
        this.timerRunning = true;
        parts.push('bắt đầu đếm ngược');
      } else {
        parts.push('đếm ngược 00:00 nên không bắt đầu');
      }
    }

    if (showStopwatch && !hadRinging && !hadDone) {
      this.stopwatchRunning = !this.stopwatchRunning;
      signals.push('stopwatch_button_pulse');
      blocks.push('stopwatch');
      parts.push(this.stopwatchRunning ? 'bắt đầu bấm giờ' : 'tạm dừng bấm giờ');
    }
    if (!parts.length) parts.push('không có tác vụ STOP ở chế độ này');
    return this.record(`STOP: ${parts.join('; ')}.`, signals, blocks);
  }

  tick() {
    const previousMinute = this.mm;
    const signals = ['tick_1hz'];
    const blocks = ['tick_generator', 'display_driver'];
    const events = [];
    this.blink = !this.blink;

    // The independent counters continue when their screens are not shown.
    if (this.timerRunning) {
      blocks.push('countdown_timer');
      if (this.timerMm === 0 && this.timerSs === 1) {
        this.timerSs = 0;
        this.timerRunning = false;
        this.timerDone = true;
        signals.push('timer_done', 'alarm_out');
        events.push('đếm ngược hoàn tất');
      } else if (this.timerSs === 0) {
        this.timerMm -= 1;
        this.timerSs = 59;
      } else {
        this.timerSs -= 1;
      }
    }

    if (this.stopwatchRunning) {
      blocks.push('stopwatch');
      this.stopwatchSs += 1;
      if (this.stopwatchSs === 60) {
        this.stopwatchSs = 0;
        this.stopwatchMm = (this.stopwatchMm + 1) % 60;
      }
    }

    if (this.countEnabled) {
      blocks.push('time_counter');
      this.ss += 1;
      if (this.ss === 60) {
        this.ss = 0;
        this.mm += 1;
        if (this.mm === 60) {
          this.mm = 0;
          this.hh = (this.hh + 1) % 24;
        }
      }
    }

    if (this.mm !== previousMinute) this.alarmSuppressed = false;

    if (this.alarmRinging) {
      this.alarmSeconds += 1;
      if (this.alarmSeconds >= 60) {
        this.alarmRinging = false;
        this.alarmSuppressed = true;
        this.alarmSeconds = 0;
        events.push('báo thức tự dừng sau 60 giây');
        blocks.push('alarm_controller');
      }
    } else if (this.checkAlarm()) {
      events.push('báo thức kích hoạt');
      signals.push('alarm_out');
      blocks.push('alarm_controller');
    }

    const summary = events.length ? events.join('; ') : `thời gian ${formatPair(this.hh, this.mm)}:${two(this.ss)}`;
    return this.record(`tick_1hz: ${summary}.`, signals, blocks);
  }

  preset(name) {
    this.reset();
    if (name === 'midnight') {
      this.hh = 23; this.mm = 59; this.ss = 57;
      return this.record('Tình huống: sát mốc chuyển ngày 23:59:57.', [], ['time_counter']);
    }
    if (name === 'alarm') {
      this.hh = 5; this.mm = 59; this.ss = 57;
      this.alarmEnabled = true;
      return this.record('Tình huống: 05:59:57, báo thức đặt 06:00 và đã bật.', [], ['time_counter', 'alarm_register']);
    }
    if (name === 'timer') {
      this.mode = 5; this.timerSs = 6;
      return this.record('Tình huống: bộ đếm ngược cài 00:06; nhấn STOP để bắt đầu.', [], ['control_fsm', 'countdown_timer']);
    }
    if (name === 'stopwatch') {
      this.mode = 7;
      return this.record('Tình huống: chế độ bấm giờ; nhấn STOP để bắt đầu.', [], ['control_fsm', 'stopwatch']);
    }
    throw new Error(`Unknown preset: ${name}`);
  }
}
