# Simulation evidence checklist

Save waveform screenshots in this directory using the following names:

| File                     | Required signals                             | Demonstrated behaviour   |
|:-------------------------|:---------------------------------------------|:-------------------------|
| `01_reset.png`           | `reset_n`, `hh`, `mm`, `ss`, alarm registers | Reset values             |
| `02_second_rollover.png` | `tick_1hz`, `hh`, `mm`, `ss`                 | `00:00:59 → 00:01:00`    |
| `03_day_rollover.png`    | `tick_1hz`, `hh`, `mm`, `ss`                 | `23:59:59 → 00:00:00`    |
| `04_mode_and_next.png`   | button pulses, `state`, increment pulses     | Mode and field selection |
| `05_alarm_trigger.png`   | time, alarm time, enable, `alarm_out`        | Correct trigger          |
| `06_alarm_stop.png`      | `btn_stop_pulse`, suppression, `alarm_out`   | STOP behaviour           |
| `07_alarm_timeout.png`   | `tick_1hz`, alarm timer, `alarm_out`         | 60-second timeout        |
| `08_display_scan.png`    | `an`, `seg`, `dp`, display digits            | Four-digit scan          |

Generate the waveform with:

```bash
make test
gtkwave sim/tb_digital_clock_top.vcd
```

For each screenshot, display signal names, radix, relevant timestamps and enough
context before and after the event. Do not crop away the time scale.
