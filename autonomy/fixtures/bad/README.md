# Board Repair Failure Analysis

Structured failure-analysis case studies from a working board-repair practice
(BareBoard, Houston TX — 100+ boards repaired for paying clients). Every case
follows the same discipline: symptom → measurements → root cause → repair →
verification under load. No board leaves on a "looks fixed."

Method: schematic-guided fault isolation with oscilloscope, logic analyzer,
and multimeter. Rails are checked in sequence (input protection → regulators
→ loads), shorts are localized by current-limited injection and thermal
observation, and every repair is load-verified before return.

## Case 1 — Power-mobility controller: no drive, intermittent cutoff

- **Symptom:** Controller powered on but cut out under load; no fault code.
- **Measurements:** Battery rail sagged from 24 V to 17 V under a 10 A load;
  one bridge MOSFET ran 40 °C hotter than its pair on thermal camera.
- **Root cause:** Degraded high-side MOSFET with rising on-resistance, plus a
  dried bulk capacitor on the battery input (high ESR).
- **Repair:** Replaced the MOSFET pair and the input capacitor; cleaned and
  re-flowed the power stage.
- **Verification:** Rail held 23.8 V at full rated load for a 30-minute
  loaded run; thermal image even across the bridge.

## Case 2 — Game console: no power after a surge

- **Symptom:** Dead console, no standby light, after a household power surge.
- **Measurements:** 12 V input present at the fuse; 5 V standby rail at 0.4 V;
  short to ground localized to the standby regulator output.
- **Root cause:** Failed standby regulator and two shorted electrolytics on
  the 5 V rail.
- **Repair:** Replaced the regulator and capacitors; inspected the input
  protection for surge damage.
- **Verification:** Standby rail at 5.05 V; full power-on, video output, and a
  2-hour soak test passed.

## Case 3 — Router: reboots under traffic load

- **Symptom:** Router rebooted whenever throughput rose.
- **Measurements:** 3.3 V rail ripple measured 480 mVpp under load (scope,
  AC-coupled at the SoC decoupling); rail dipped below the SoC minimum on
  transmit bursts.
- **Root cause:** Failed output electrolytic on the 3.3 V regulator — measured
  capacitance a fraction of nominal, ESR an order of magnitude high.
- **Repair:** Replaced the capacitor with a low-ESR part of the same rating;
  checked the remaining rail capacitors.
- **Verification:** Ripple 22 mVpp under the same load; 24-hour traffic soak
  with zero reboots.

## Case 5 — Enterprise 550 W server power supply: no output

- **Symptom:** Server PSU dead — no output rails, no fan spin.
- **Measurements:** Bulk capacitor charged to line peak, PFC stage not
  switching; PFC MOSFET shorted drain-to-source; bulk capacitor measured
  swollen with high ESR.
- **Root cause:** Failed bulk capacitor raised PFC ripple current until the
  PFC MOSFET failed short.
- **Repair:** Replaced the PFC MOSFET and bulk capacitor; verified the gate
  driver and current-sense path before power-up; brought the supply up on a
  current-limited source.
- **Verification:** All output rails in regulation; load-verified at 400 W
  for one hour with stable temperatures.

More case studies and procedures: https://JamesMarcusAnderson.github.io/repairs.html
Practice: https://bareboard.org
