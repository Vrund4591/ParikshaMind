# Elements of Electrical Engineering

Exam-prep study notes for the GSSSB Junior Industries Inspector exam (Gujarat).
Diploma/degree engineering level. Facts are atomic, quizzable, with formulas and SI units.

---

## Fundamentals

### Electric Charge
- Electric charge is the basic property of matter that causes it to experience a force in an electric field. Symbol: **Q** or **q**. SI unit: **coulomb (C)**.
- Charge is carried by electrons (negative) and protons (positive).
- Charge of one electron = **−1.602 × 10⁻¹⁹ C**. Charge of one proton = **+1.602 × 10⁻¹⁹ C**.
- 1 coulomb = charge of about **6.24 × 10¹⁸ electrons**.
- Charge is quantized and conserved (total charge in an isolated system is constant).

### Electric Current
- Electric current is the **rate of flow of electric charge**. Symbol: **I**. SI unit: **ampere (A)**.
- Formula: **I = Q / t** where Q is charge in coulombs, t is time in seconds.
- **1 ampere = 1 coulomb per second (1 A = 1 C/s)**.
- Conventional current flows from **positive (+) to negative (−)** terminal; electron flow is opposite (negative to positive).
- Current is measured by an **ammeter**, connected **in series** with the load.
- An ammeter has very **low internal resistance** (ideally zero).

### Voltage (Potential Difference / EMF)
- Voltage is the **work done to move a unit charge** between two points; also called potential difference. Symbol: **V**. SI unit: **volt (V)**.
- Formula: **V = W / Q** (joules per coulomb). **1 volt = 1 joule per coulomb (1 V = 1 J/C)**.
- **EMF (electromotive force)** is the total voltage produced by a source (battery/generator) on open circuit.
- Voltage is measured by a **voltmeter**, connected **in parallel** (across the component).
- A voltmeter has very **high internal resistance** (ideally infinite).

### Resistance
- Resistance is the **opposition to the flow of current**. Symbol: **R**. SI unit: **ohm (Ω)**.
- **1 ohm = 1 volt per ampere (1 Ω = 1 V/A)**.
- Resistance of a conductor: **R = ρL / A**, where ρ = resistivity (Ω·m), L = length (m), A = cross-sectional area (m²).
- Resistance is **directly proportional to length** and **inversely proportional to cross-sectional area**.
- **Conductance (G)** is the reciprocal of resistance: **G = 1 / R**. SI unit: **siemens (S)** (formerly mho, ℧).
- **Conductivity (σ)** is the reciprocal of resistivity: **σ = 1 / ρ**. Unit: S/m.
- For most metals, resistance **increases with temperature** (positive temperature coefficient). For semiconductors and carbon, resistance **decreases with temperature** (negative coefficient).
- **Resistance with temperature:** R₂ = R₁[1 + α(T₂ − T₁)], where α is the temperature coefficient of resistance.

### Ohm's Law
- **Ohm's Law:** At constant temperature, the current through a conductor is directly proportional to the voltage across it.
- Formula: **V = I × R** (equivalently I = V/R and R = V/I).
- Ohm's law is valid only for **ohmic (linear) conductors** at constant temperature; it does **not** apply to non-linear devices like diodes, transistors, or electrolytes.
- A V–I graph for an ohmic conductor is a **straight line through the origin**; its slope gives resistance.

### Electrical Power
- Power is the **rate of doing electrical work / rate of energy consumption**. Symbol: **P**. SI unit: **watt (W)**.
- **1 watt = 1 joule per second (1 W = 1 J/s) = 1 volt-ampere (DC)**.
- Power formulas (memorize all three):
  - **P = V × I**
  - **P = I² × R**
  - **P = V² / R**
- 1 horsepower (HP) ≈ **746 watts** (metric HP ≈ 735.5 W).
- 1 kilowatt (kW) = 1000 W.

### Electrical Energy
- Energy is **power consumed over time**. Symbol: **W** (or E). SI unit: **joule (J)**.
- **W = P × t = V × I × t** (joules, when t in seconds).
- Commercial unit of energy: **kilowatt-hour (kWh)**, also called the **"unit"** or **Board of Trade Unit (BOT)**.
- **1 kWh = 1000 W × 3600 s = 3.6 × 10⁶ joules = 3.6 MJ**.
- Energy is measured by an **energy meter (kWh meter)**.

### AC vs DC
- **DC (Direct Current):** current flows in **one direction only**; polarity and magnitude are constant. Sources: battery, DC generator, solar cell.
- **AC (Alternating Current):** current **periodically reverses direction**; magnitude varies sinusoidally with time. Source: AC generator (alternator).
- Indian domestic supply: **230 V, 50 Hz, single-phase AC**; three-phase line voltage **400 V (≈415 V), 50 Hz**.
- **Frequency (f)** = number of cycles per second. SI unit: **hertz (Hz)**. India = **50 Hz**, USA = 60 Hz.
- **Time period T = 1 / f**. At 50 Hz, T = 0.02 s = 20 ms.
- **RMS (root mean square) value** is the effective value of AC; for a sine wave: **V_rms = V_peak / √2 = 0.707 × V_peak**.
- **Average value** of a sine wave (half cycle) = **0.637 × V_peak**.
- **Form factor** = RMS / Average = **1.11** (sine wave). **Peak (crest) factor** = Peak / RMS = **1.414** (√2).
- Quoted AC voltages (e.g., 230 V) are **RMS values**.
- AC is preferred for transmission because voltage can be **easily stepped up/down by transformers**, reducing transmission losses.

### Series vs Parallel Circuits

| Property | Series | Parallel |
|---|---|---|
| Connection | End-to-end, single path | Across same two nodes, multiple paths |
| Current | **Same** through all components | Divides among branches |
| Voltage | Divides across components | **Same** across all branches |
| Equivalent R | **R = R₁ + R₂ + R₃ …** | **1/R = 1/R₁ + 1/R₂ + 1/R₃ …** |
| Total R vs parts | Greater than largest R | Less than smallest R |
| If one fails (open) | Whole circuit breaks | Other branches keep working |

- **Two resistors in parallel:** R = (R₁ × R₂) / (R₁ + R₂) ("product over sum").
- **n equal resistors R in parallel:** R_total = R / n.
- **Kirchhoff's Current Law (KCL):** the algebraic sum of currents at a node (junction) is zero (ΣI = 0); current in = current out.
- **Kirchhoff's Voltage Law (KVL):** the algebraic sum of EMFs and voltage drops around any closed loop is zero (ΣV = 0).
- Domestic appliances and lamps are wired in **parallel** so each gets full supply voltage and operates independently.

---

## Wiring Systems

### Common Electrician Tools
- **Pliers (combination/cutting):** gripping, twisting, and cutting wires.
- **Wire stripper:** removes insulation from conductor without damaging it.
- **Screwdrivers** (flat / Phillips): tightening/loosening screws.
- **Line tester / neon test screwdriver / test lamp:** detects presence of phase (live) voltage by glowing.
- **Hammer, hacksaw, gimlet/drill, electrician's knife, measuring tape, chisel.**
- **Soldering iron:** joins wires/components with solder (tin-lead alloy).
- **Crimping tool:** fixes lugs/connectors onto cable ends.
- **Multimeter / megger:** for measurement and insulation testing.

### Connectors and Joints
- **Connector / terminal block (connector strip):** joins two or more wires using screw terminals.
- **Lug / cable lug:** crimped metal terminal fitted to a cable end for bolting to a terminal.
- **Common wire joints:** married/straight (Britannia) joint, T-joint (tap joint), Western Union joint, pigtail/rat-tail joint.
- A good joint should be **mechanically strong and electrically continuous (low resistance)**, then insulated with tape.
- **Soldering** improves conductivity and prevents oxidation of a joint; flux removes oxide film.

### Types of Switches
- A **switch** makes or breaks a circuit. Always connect a switch in the **phase (live) wire**, never in the neutral.
- **SPST (Single Pole Single Throw):** simple ON/OFF switch, one input one output.
- **SPDT (Single Pole Double Throw):** "two-way" switch; one common, two outputs.
- **DPST / DPDT:** double pole versions, switch two conductors at once (used for mains/three-phase isolation).
- **Two-way switch arrangement:** two SPDT switches control one lamp from two locations (e.g., staircase lighting).
- **Intermediate switch:** added between two two-way switches to control a lamp from **three or more places**.
- Other types: **push-button, toggle, rotary, tumbler, rocker, pull-cord, limit, float, micro switches**.

### Domestic Wiring Installation
- Common wiring systems: **cleat wiring, casing-capping wiring, batten (TRS/CTS) wiring, conduit wiring (surface and concealed), lead-sheathed wiring.**
- **Concealed conduit wiring** is the most durable, safe, and common modern method (used in buildings).
- Standard color code (IS / new IEC): **Phase/Live = Red, Brown** ; **Neutral = Black, Blue** ; **Earth = Green or Green-Yellow striped**.
- The **main board** sequence: supply → energy meter → main switch / isolator → distribution board (with fuses/MCBs) → sub-circuits.
- A **distribution board (DB)** distributes the supply to several sub-circuits, each protected by its own fuse/MCB.

### Sub-Circuits
- A **sub-circuit (final circuit)** is a branch fed from the distribution board serving a group of points.
- **Lighting/fan sub-circuit:** rated typically **5 A**, max **10 points** (lamps/fans/sockets) per circuit, total load not exceeding **800 W**.
- **Power sub-circuit:** rated **15 A** (or 16 A), typically **2 points** per circuit, total load up to about **3000 W**, used for heavy appliances (heater, AC, geyser).
- Sub-circuits limit fault impact and allow easier maintenance and isolation.

### Simple Control Circuits
- **One lamp controlled by one switch:** switch in phase wire, in series with lamp; lamp and supply complete the loop.
- **Staircase (two-way) control:** one lamp controlled from two points using two two-way (SPDT) switches.
- **Godown/corridor wiring:** series of lamps controlled in sequence using two-way and intermediate switches.
- **Fluorescent tube light circuit** components: tube, **choke (ballast / inductor)**, and **starter**. The choke provides high-voltage surge to start and limits current; the starter is a glow switch that breaks to trigger ignition.
- **Bell/buzzer circuit:** push-button (normally open) in series energizes the bell only when pressed.

---

## Safety & Protection

### Electric Shock Hazards
- **Electric shock** occurs when current flows through the human body, completing a circuit (typically hand-to-hand or hand-to-foot through earth).
- It is the **current through the body**, not voltage alone, that determines severity. Body resistance ~1000 Ω (wet skin much lower).
- Approximate effects of 50 Hz AC current through the body:
  - **~1 mA:** threshold of perception (slight tingle).
  - **~5–10 mA:** painful shock, muscular reaction.
  - **~10–20 mA:** "let-go" threshold exceeded; muscles contract, victim cannot release the conductor.
  - **~50–100 mA and above:** ventricular fibrillation, can be fatal.
- AC is generally **more dangerous than DC** of the same voltage because of the "let-go" effect and fibrillation risk.

### First Aid for Electric Shock
- **First:** switch off the supply / isolate the source before touching the victim.
- If supply cannot be switched off, separate the victim from the live conductor using a **dry non-conductor** (wooden stick, dry rope, rubber gloves); never touch with bare hands.
- Check breathing and pulse. If absent, give **artificial respiration (mouth-to-mouth / CPR)** immediately and continue until recovery or medical help arrives.
- Treat burns, keep the victim warm, and shift to hospital. Do not delay artificial respiration.

### Electrical Safety Rules
- Always **switch off and isolate** before working on a circuit; use a tester to confirm it is dead.
- Use tools with **insulated handles**; wear **rubber gloves and rubber-soled shoes**; stand on a **rubber/insulating mat**.
- Never work with wet hands or in damp conditions; keep one hand in pocket when probing live circuits.
- Use **correct fuse/MCB rating**; never replace a fuse with thicker wire or a "bridge".
- Provide proper **earthing** of all metal bodies of appliances.
- Display warning signs; follow **"lockout-tagout"**; never overload sockets.

### Multimeter
- A **multimeter** measures multiple quantities: **voltage (V), current (A), and resistance (Ω)** — hence "multi"; also called AVO meter (Ampere-Volt-Ohm).
- **Analog multimeter:** uses a moving needle over a scale (PMMC movement). **Digital multimeter (DMM):** shows a numeric digital readout, has higher input impedance and accuracy.
- **Measuring voltage:** select voltage range, connect probes **in parallel** across the component.
- **Measuring current:** select current range, connect **in series** (break the circuit).
- **Measuring resistance (ohmmeter mode):** circuit must be **powered OFF / de-energized**; the meter uses its own internal battery.
- Start at the **highest range** when the value is unknown to avoid damage.

### Earthing / Grounding
- **Earthing (grounding)** connects the metal (non-current-carrying) parts of equipment to the general mass of earth via a low-resistance path.
- **Purpose of earthing:**
  - Protect persons from electric shock by giving fault current a safe path to earth.
  - Operate protective devices (fuse/MCB/ELCB) by allowing high fault current to flow.
  - Maintain equipment body at earth (zero) potential.
  - Protect equipment and avoid fire from leakage currents; dissipate lightning/surges.
- Earth wire color: **green** (or green-yellow). Earth electrode resistance should be **low** (commonly specified ≤ ~1 Ω for large installations, a few ohms for domestic).
- **Types of earthing:**

| Type | Electrode | Key points |
|---|---|---|
| **Plate earthing** | Copper plate (60×60×3.18 mm) or GI plate (60×60×6.35 mm) | Plate buried **vertically ≥ 3 m (3.0 m) deep**; surrounded by alternate layers of **charcoal and salt** to keep soil moist and conductive |
| **Pipe earthing** | GI pipe (~38 mm dia, ~2 m long) | Pipe driven **vertically into ground**; most common and cheap; charcoal-salt layers around it; better for current dissipation |
| **Rod earthing** | Copper/GI rod driven deep | Rods driven in sections to reach moist soil; good for sandy soil |
| **Strip earthing** | Metal strip/conductor laid in trench | Used in rocky soil / transmission systems |

- **Plate vs pipe:** pipe earthing handles **larger fault currents** and is generally preferred and cheaper; plate earthing needs a larger pit and more material.
- Salt and charcoal (and water) are added to **reduce soil resistivity** and keep the earth electrode moist.

---

## Circuit Protection

### Fuse
- A **fuse** is the simplest protective device: a thin wire (low melting point alloy, e.g., tin-lead) that **melts and breaks the circuit** when current exceeds its rating.
- It protects against **overload and short-circuit** (excess current).
- **Fusing current** = minimum current at which the fuse element melts; it is **greater than the rated (normal) current**.
- **Fusing factor = Fusing current / Rated current** (always > 1).
- Fuse is connected in **series** in the **phase (live)** wire.
- A fuse is **single-use** — it must be replaced after it blows. It is cheap but has no precise operation and cannot be reset.
- Types: rewireable (kit-kat), cartridge (HRC — High Rupturing Capacity), HRC fuses are accurate and used in industry.

### MCB (Miniature Circuit Breaker)
- An **MCB** is an automatic electromechanical switch that **trips (opens)** on **overload or short-circuit** and can be **reset (reused)** by flipping the lever.
- Uses two mechanisms: **bimetallic strip (thermal)** for slow overloads, and **electromagnetic coil/solenoid** for instantaneous short-circuit tripping.
- Reusable, faster and safer than a fuse, and gives a clear visual ON/OFF indication. Protects against **overcurrent (overload + short circuit)**.
- It does **NOT** protect against **earth leakage / electric shock to a person**.
- MCB trip curves (sensitivity to short-circuit): **Type B** (3–5× rated), **Type C** (5–10×), **Type D** (10–20×) — B for domestic/resistive, C for inductive, D for high-inrush motor loads.

### ELCB / RCCB
- **ELCB (Earth Leakage Circuit Breaker)** / **RCCB (Residual Current Circuit Breaker)** protects against **earth leakage current** and thus against **electric shock (electrocution)** and earth faults.
- Principle: compares current in **phase and neutral**; in a healthy circuit they are equal. Any **imbalance (residual current)** means current is leaking to earth, so it trips.
- Trips on small leakage; common sensitivities: **30 mA** (personal/shock protection), **100 mA / 300 mA** (fire/equipment protection).
- It does **NOT** protect against overload or short-circuit by itself (no current limiting for normal overcurrent) — used **together** with an MCB.
- **RCBO** = combined RCCB + MCB (protects against leakage + overload + short circuit).

### Relay
- A **relay** is an **electrically operated switch**: a small control current energizes a coil (electromagnet) that operates contacts to switch a larger circuit ON/OFF.
- Provides **electrical isolation** between control and load circuits, and **remote/automatic switching**.
- **Protective relays** sense abnormal conditions (over-current, over-voltage, over-temperature) and signal a circuit breaker to trip; they detect faults but do not break heavy current themselves.
- Contact types: **NO (normally open)** and **NC (normally closed)**.

### Comparison: Fuse vs MCB vs ELCB/RCCB

| Feature | Fuse | MCB | ELCB / RCCB |
|---|---|---|---|
| Protects against | Overload + short circuit | Overload + short circuit | Earth leakage (shock, earth fault) |
| Operating principle | Element **melts** | Bimetallic strip + electromagnet | Phase–neutral current **imbalance** |
| Reusable? | **No** (replace) | **Yes** (reset lever) | **Yes** (reset) |
| Speed of operation | Slower / less precise | Fast, precise | Very fast on leakage |
| Shock (electrocution) protection | No | No | **Yes** |
| Indication | None | Clear ON/OFF | Clear ON/OFF + test button |
| Cost | Cheapest | Higher | Highest |

- Key exam fact: **Only ELCB/RCCB protects a human from electric shock**; fuse and MCB protect equipment/wiring from overcurrent.

---

## Measurements & Instrumentation

### SI Units & Standards
- Base SI electrical/relevant units: **ampere (A)** (current — a base SI unit), metre (m), kilogram (kg), second (s), kelvin (K), candela (cd), mole (mol).
- Derived electrical units: **volt (V), ohm (Ω), watt (W), coulomb (C), farad (F), henry (H), hertz (Hz), siemens (S), weber (Wb), tesla (T)**.
- **Standards hierarchy:** International standards → Primary standards → Secondary standards → Working standards. Higher standards calibrate lower ones.
- Common units of measurement quantities:
  - Capacitance: **farad (F)** — 1 F = 1 C/V.
  - Inductance: **henry (H)** — 1 H = 1 Wb/A = 1 V·s/A.
  - Magnetic flux: **weber (Wb)**; flux density: **tesla (T)** (1 T = 1 Wb/m²).

### Types of Errors
- **Gross errors:** human mistakes — wrong reading, recording, parallax, wrong instrument use.
- **Systematic errors:** consistent, repeatable errors with a definite cause. Sub-types:
  - **Instrumental errors** (friction, faulty calibration, loading effect).
  - **Environmental errors** (temperature, humidity, magnetic fields).
  - **Observational errors** (parallax).
- **Random (residual) errors:** unpredictable, due to unknown fluctuating causes; reduced by taking many readings and averaging.
- **Absolute error** = |Measured value − True value|. **Relative error** = absolute error / true value. **% error** = relative error × 100.
- **Accuracy** = closeness of a reading to the true value. **Precision** = closeness/repeatability of repeated readings to each other (consistency). Accuracy ≠ precision.

### Measuring Instruments — what measures what

| Quantity | Instrument | Connection |
|---|---|---|
| Current | **Ammeter** | In **series** (low resistance) |
| Voltage | **Voltmeter** | In **parallel** (high resistance) |
| Power (active, W) | **Wattmeter** | Current coil in series, voltage coil in parallel |
| Energy (kWh) | **Energy meter (kWh meter)** | Like wattmeter + integrating, in series/parallel |
| Resistance | **Ohmmeter / multimeter / bridge** | Across component, de-energized |
| Power factor | **Power factor meter** | Series + parallel coils |
| Frequency | **Frequency meter** | In parallel across supply |

- **Ammeter range is extended** using a low-resistance **shunt** in parallel with the meter.
- **Voltmeter range is extended** using a high-resistance **multiplier** in series with the meter.
- **PMMC (Permanent Magnet Moving Coil)** instruments measure **DC only**; scale is linear/uniform.
- **MI (Moving Iron)** instruments measure **both AC and DC**; scale is non-uniform (cramped at start); read RMS values.
- **Dynamometer type** instruments are used for **wattmeters** and can measure AC and DC power.

### Measurement of Power
- **DC power:** P = V × I (watts), measured by voltmeter + ammeter or wattmeter.
- **Single-phase AC power (active/real):** **P = V × I × cos φ** (watts), where cos φ = power factor.
- **Wattmeter** reads **active (real) power** directly; it has a **current coil (series)** and a **pressure/voltage coil (parallel)**.
- **Reactive power Q = V·I·sin φ** (unit **VAR**). **Apparent power S = V·I** (unit **VA**). **S² = P² + Q²**.
- **Three-phase power:** P = √3 × V_L × I_L × cos φ; measured by the **two-wattmeter method**.

### Power Factor
- **Power factor (p.f.) = cos φ = Active power (W) / Apparent power (VA) = P / S = R / Z**.
- Ranges from 0 to 1; unity (1) for purely resistive load. **Lagging** for inductive loads, **leading** for capacitive loads.
- Low power factor increases current and losses; corrected by adding **capacitors (capacitor bank)**.

### Measurement of Energy
- **Energy meter (kWh meter)** measures electrical energy consumed; the common older type is the **single-phase induction-type (rotating aluminium disc)** meter.
- **Meter constant** = number of disc revolutions per kWh (rev/kWh). Energy (kWh) = revolutions / meter constant.
- Modern meters are **digital/electronic (static) energy meters** — no moving parts, more accurate, support tariff/remote reading.

### Resistance, Inductance, Capacitance, Frequency Measurement
- **Resistance measurement methods:**
  - **Low resistance:** Kelvin double bridge, ammeter–voltmeter method.
  - **Medium resistance:** Wheatstone bridge, substitution method.
  - **High resistance / insulation:** **Megger (megohmmeter)**, loss-of-charge method.
- **Inductance:** measured by AC bridges — **Maxwell's bridge** (medium-Q inductor), **Hay's bridge** (high-Q inductor), **Anderson's bridge** (low-Q / accurate).
- **Capacitance:** measured by **Schering bridge** (also measures dielectric loss/tan δ); De Sauty's bridge.
- **Frequency:** measured by **Wien bridge**, frequency meter, or CRO (count cycles); resonance methods.

### Bridge Methods
- A **bridge circuit** measures an unknown impedance by **balancing** it against known elements; at balance the **detector (galvanometer) shows zero current** (null deflection) — null methods are more accurate than deflection methods.

**Wheatstone Bridge (for medium resistance — most important):**
- Four resistors P, Q, R, S in a diamond; galvanometer across one diagonal, battery across the other.
- **Balance condition:** **P/Q = R/S**, i.e. **P × S = Q × R**.
- Unknown resistance: if S is unknown, **S = (Q × R) / P** (cross-product rule: product of opposite arms equal).
- At balance, no current flows through the galvanometer.

| Bridge | Measures |
|---|---|
| **Wheatstone** | Medium resistance |
| **Kelvin double** | Low resistance |
| **Maxwell** | Inductance (medium Q) |
| **Hay's** | Inductance (high Q) |
| **Anderson's** | Inductance (low Q, accurate) |
| **Schering** | Capacitance & dielectric loss |
| **De Sauty's** | Capacitance |
| **Wien** | Frequency / capacitance |

### Analog vs Digital / Electronic Instruments

| Feature | Analog | Digital / Electronic |
|---|---|---|
| Display | Needle / pointer on scale | Numeric digits (LED/LCD) |
| Reading error | Parallax possible | No parallax, direct reading |
| Accuracy & resolution | Lower | Higher |
| Input impedance | Lower (loading effect) | Very high (low loading) |
| Speed/processing | No | Can store, process, interface |
| Cost / robustness | Cheaper, robust to noise | Costlier, sensitive to noise |
| Example | PMMC voltmeter, MI ammeter | Digital multimeter, DSO |

- **CRO (Cathode Ray Oscilloscope) / DSO (Digital Storage Oscilloscope):** displays waveforms; measures amplitude, time period, frequency, phase.
- **Loading effect:** an instrument draws current and alters the quantity it measures; minimized by **high input impedance** (voltmeter) — digital meters reduce this effect.
- **Sensitivity of a voltmeter** is expressed in **ohms per volt (Ω/V)**; higher Ω/V = less loading = better.

---

### Quick High-Yield Facts (rapid revision)
- Current unit = ampere; charge = coulomb; voltage = volt; resistance = ohm; power = watt; energy = joule/kWh.
- Ohm's law: V = IR. Power: P = VI = I²R = V²/R. Energy: W = Pt; 1 kWh = 3.6 MJ.
- Ammeter → series, low resistance; Voltmeter → parallel, high resistance.
- Series: same current, R adds. Parallel: same voltage, 1/R adds.
- India supply: 230 V single-phase, 400 V three-phase, 50 Hz. RMS = 0.707 × peak.
- Fuse & MCB → overcurrent (overload + short circuit). ELCB/RCCB → earth leakage / shock.
- Only ELCB/RCCB protects humans from electric shock; MCB is resettable, fuse is not.
- Earthing protects from shock and operates protective devices; plate buried ≥ 3 m with charcoal + salt.
- Wheatstone bridge balance: P/Q = R/S; galvanometer reads zero at balance.
- Power factor = cos φ = P/S = R/Z; corrected by capacitors.
- PMMC = DC only (linear scale); Moving Iron = AC + DC (non-uniform scale).
