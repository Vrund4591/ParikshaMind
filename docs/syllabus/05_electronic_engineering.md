# Elements of Electronic Engineering

> Exam-prep study notes for the GSSSB Junior Industries Inspector exam (Gujarat).
> Scope: diploma/degree engineering level, MCQ. Facts are kept atomic and quizzable.

---

## Fundamentals of Electronics

**Electronics** is the branch of engineering that deals with the controlled flow of electrons (current) through components, circuits, and devices to process, transmit, or store information and power.

### Active vs Passive Components

- **Active component:** a component that can supply energy/power gain to a circuit or control the flow of current; it requires an external power source to function. Examples: diode, transistor (BJT/FET), integrated circuit (IC), vacuum tube, operational amplifier (op-amp).
- **Passive component:** a component that cannot provide power gain; it only stores, dissipates, or releases energy already in the circuit. Examples: resistor, capacitor, inductor, transformer.
- Key distinction: active components can **amplify** or **rectify** a signal; passive components **cannot amplify**.
- A **transistor is an active component**; a **resistor is a passive component** (common MCQ trap).
- Passive components are generally **bilateral and linear** (resistor); active devices like diodes are **non-linear and unilateral**.

### Analog vs Digital Signals

| Property | Analog signal | Digital signal |
|---|---|---|
| Values | Continuous (infinite values) | Discrete (only fixed levels, usually 0 and 1) |
| Waveform | Smooth, continuous (e.g. sine wave) | Step/square, two levels |
| Example | Human voice, temperature, audio output | Computer data, binary stream |
| Noise immunity | Low (noise easily added) | High (levels easy to distinguish) |
| Representation | Magnitude varies continuously | Logic HIGH (1) / LOW (0) |

- Quizzable: An **analog signal is continuous** in both time and amplitude; a **digital signal is discrete** (quantized).
- A **sine wave** is the classic example of an analog signal.
- Digital signals have **better noise immunity** than analog signals.
- The device that converts analog to digital is an **ADC (Analog-to-Digital Converter)**; digital to analog is a **DAC**.

---

## Passive Components: Resistor, Capacitor, Inductor

### Resistor

- **Function:** opposes/limits the flow of electric current; used for current limiting, voltage division, and biasing.
- **Quantity & unit:** resistance, measured in **ohm (Ω)**.
- **Symbol:** R. **Governing law:** Ohm's law, **V = I × R**.
- Resistance increases with **length** and decreases with **cross-sectional area**: R = ρL/A, where ρ is resistivity.
- A resistor **dissipates energy as heat** (it does not store energy). Power dissipated: **P = I²R = V²/R = VI**.
- Resistors in **series add directly**: R_total = R₁ + R₂ + … 
- Resistors in **parallel**: 1/R_total = 1/R₁ + 1/R₂ + … (total is less than the smallest).
- A resistor is a **linear, bilateral, passive** component.

#### Resistor Colour Code Basics (4-band)

- Bands 1 and 2 = significant digits; Band 3 = multiplier (power of ten); Band 4 = tolerance.
- Standard digit values:

| Colour | Digit | Multiplier |
|---|---|---|
| Black | 0 | ×1 |
| Brown | 1 | ×10 |
| Red | 2 | ×100 |
| Orange | 3 | ×1k |
| Yellow | 4 | ×10k |
| Green | 5 | ×100k |
| Blue | 6 | ×1M |
| Violet | 7 | ×10M |
| Grey | 8 | — |
| White | 9 | — |

- Tolerance band: **Gold = ±5%**, **Silver = ±10%**, **no band = ±20%**, **Brown = ±1%**.
- Mnemonic: "**B B ROY of Great Britain had a Very Good Wife**" (Black, Brown, Red, Orange, Yellow, Green, Blue, Violet, Grey, White).
- Example: Brown–Black–Red = 1, 0, ×100 = **1000 Ω = 1 kΩ**.

### Capacitor

- **Function:** stores energy in an **electric field** between two conductive plates separated by a dielectric; stores **charge**.
- **Quantity & unit:** capacitance, measured in **farad (F)** (practical units: µF, nF, pF).
- **Defining relation:** Q = C × V (charge = capacitance × voltage).
- **Energy stored:** E = ½CV².
- **Behaviour:** **blocks DC (steady state) and passes AC.** A fully charged capacitor acts as an **open circuit to DC**.
- Capacitive reactance **X_C = 1/(2πfC)** — decreases as frequency increases (high frequency → low reactance).
- In a pure capacitor, **current leads voltage by 90°** (the ICE in "ELI the ICE man": in C, I leads E).
- Capacitors in **parallel add**: C_total = C₁ + C₂ + … Capacitors in **series**: 1/C_total = 1/C₁ + 1/C₂ + …
- Common uses: filtering/smoothing in power supplies, coupling/decoupling, timing, tuning.

### Inductor

- **Function:** stores energy in a **magnetic field** when current flows through a coil; opposes **changes in current**.
- **Quantity & unit:** inductance, measured in **henry (H)**.
- **Energy stored:** E = ½LI².
- Induced EMF: **V = L × (dI/dt)** (Faraday's/Lenz's law — opposes change in current).
- **Behaviour:** **passes DC (acts as a short at steady state) and opposes/blocks AC** (high-frequency).
- Inductive reactance **X_L = 2πfL** — increases as frequency increases.
- In a pure inductor, **voltage leads current by 90°** (ELI: in L, E leads I).
- Inductors in **series add**: L_total = L₁ + L₂ + … (like resistors).
- Common uses: chokes, filters, transformers, tuned circuits.

> Quick contrast: **Capacitor stores energy in an electric field and blocks DC; Inductor stores energy in a magnetic field and passes DC.**

---

## Semiconductors

A **semiconductor** is a material whose conductivity lies between that of a conductor and an insulator. Common examples: **silicon (Si)** and **germanium (Ge)** — both **tetravalent** (4 valence electrons).

- Semiconductors have a **negative temperature coefficient of resistance**: resistance **decreases** as temperature **increases** (opposite to metals).
- Energy band gap: **Silicon ≈ 1.1 eV**, **Germanium ≈ 0.7 eV** (insulators have a large gap; conductors have overlapping bands).
- Charge carriers: **electrons** (negative) and **holes** (positive). A **hole** is the absence of an electron and behaves as a positive charge carrier.

### Intrinsic vs Extrinsic Semiconductor

| Feature | Intrinsic | Extrinsic |
|---|---|---|
| Definition | Pure semiconductor (no impurity) | Doped with impurity atoms |
| Carriers | Electrons = holes (n = p) | Majority vs minority carriers |
| Conductivity | Low | Higher (controlled by doping) |
| Example | Pure Si or Ge | P-type or N-type Si |

- In an **intrinsic** semiconductor, **number of electrons = number of holes**.
- **Doping** is the process of adding a controlled amount of impurity to increase conductivity, producing an **extrinsic** semiconductor.

### N-type and P-type Doping

| Type | Dopant | Dopant valence | Dopant name | Majority carriers | Minority carriers |
|---|---|---|---|---|---|
| N-type | Pentavalent (e.g. Phosphorus, Arsenic, Antimony) | 5 | **Donor** | Electrons | Holes |
| P-type | Trivalent (e.g. Boron, Aluminium, Gallium, Indium) | 3 | **Acceptor** | Holes | Electrons |

- **N-type:** pentavalent (5-valence) impurity donates a free **electron** → majority carriers are **electrons**; impurity is a **donor**.
- **P-type:** trivalent (3-valence) impurity creates a **hole** → majority carriers are **holes**; impurity is an **acceptor**.
- Despite the names, both N-type and P-type semiconductors are **electrically neutral** overall.

### PN Junction and Depletion Region

- A **PN junction** is formed when a P-type and an N-type semiconductor are joined; it is the basic structure of a **diode**.
- At the junction, electrons from N diffuse into P and holes from P diffuse into N, leaving behind **immobile ions**.
- **Depletion region (depletion layer):** the thin region around the junction that is **depleted of free charge carriers** and contains only fixed ions. It acts like an insulator.
- The depletion region sets up a **potential barrier (built-in/barrier potential)**:
  - **Silicon ≈ 0.7 V**, **Germanium ≈ 0.3 V**.
- **Forward bias narrows** the depletion region; **reverse bias widens** it.

---

## Diodes

A **diode** is a two-terminal PN-junction device that allows current to flow **in one direction only** (it is **unilateral**). Terminals: **anode (P)** and **cathode (N)**.

### Forward Bias vs Reverse Bias

| Condition | Connection | Depletion region | Current | Diode acts as |
|---|---|---|---|---|
| Forward bias | P→(+), N→(−) | Narrows | Large current flows (after barrier voltage) | Closed switch (ON) |
| Reverse bias | P→(−), N→(+) | Widens | Almost no current (small leakage only) | Open switch (OFF) |

- A silicon diode conducts in forward bias once the applied voltage exceeds the **knee/threshold voltage ≈ 0.7 V** (Ge ≈ 0.3 V).
- In reverse bias, only a tiny **reverse saturation (leakage) current** flows until **breakdown**.
- **Reverse breakdown:** large reverse voltage causes sudden conduction (avalanche/Zener breakdown). For a normal rectifier diode this can be destructive.

### V-I Characteristic (key points)

- Forward region: current rises sharply after the knee voltage; very small forward resistance.
- Reverse region: nearly flat, tiny leakage current; very high reverse resistance.
- The curve is **non-linear** (diode is a non-linear device).

### Rectifiers (AC → DC)

A **rectifier** converts AC to (pulsating) DC using diodes.

| Type | No. of diodes | Output per AC cycle | Ripple frequency (50 Hz input) | Efficiency (max) |
|---|---|---|---|---|
| Half-wave | 1 | Only one half conducted | 50 Hz (= f) | ≈ 40.6% |
| Full-wave (centre-tap) | 2 | Both halves used | 100 Hz (= 2f) | ≈ 81.2% |
| Full-wave bridge | 4 | Both halves used | 100 Hz (= 2f) | ≈ 81.2% |

- **Half-wave rectifier:** uses **1 diode**, conducts during **only one half** of the cycle; output ripple frequency = input frequency. **Low efficiency**.
- **Full-wave rectifier:** uses **2 diodes** with a **centre-tapped transformer**; ripple frequency = **2 × input frequency**.
- **Bridge rectifier:** uses **4 diodes**, **no centre-tap transformer needed**; full-wave output, ripple = 2× input frequency. Most common in power supplies.
- **Ripple factor:** half-wave ≈ **1.21**, full-wave ≈ **0.48** (lower ripple = better DC). 
- A **capacitor filter** across the output smooths the pulsating DC.
- DC output voltage: half-wave V_dc = V_m/π; full-wave V_dc = 2V_m/π (V_m = peak voltage).

### Special Diodes (brief)

- **Zener diode:** designed to operate in **reverse breakdown** at a fixed **Zener voltage**; used as a **voltage regulator / reference**. It is connected in **reverse bias** in regulator circuits.
- **LED (Light Emitting Diode):** emits light when **forward biased** (electroluminescence); converts electrical energy to light. Used as indicators and displays.
- **Photodiode:** operates in **reverse bias**, current increases with incident light (light → electrical).
- **Varactor (varicap) diode:** reverse-biased diode used as a **voltage-controlled variable capacitor**.

---

## Transistors

A **transistor** is a three-terminal active semiconductor device used for **amplification and switching**. It is the basic building block of modern electronics. (Name = "transfer resistor".)

### BJT Basics (Bipolar Junction Transistor)

- A **BJT** has three terminals: **Emitter (E)**, **Base (B)**, **Collector (C)**, and **two PN junctions**.
- The **base** is **thin and lightly doped**; the **emitter** is **heavily doped**; the **collector** is **moderately doped** and physically largest.
- Current flow involves **both electrons and holes** → "bipolar".
- Three configurations: **Common Base (CB), Common Emitter (CE), Common Collector (CC)**. **CE** is most common (gives both voltage and current gain).

| Type | Structure | Arrow on emitter | Conventional current |
|---|---|---|---|
| **NPN** | P sandwiched between two N layers | Arrow points **out** | Collector→Emitter (electrons are majority carriers) |
| **PNP** | N sandwiched between two P layers | Arrow points **in** | Emitter→Collector (holes are majority carriers) |

- Memory aid: in **NPN**, the emitter arrow is **N**ot **P**ointing i**N** (points out); NPN is more widely used (electrons faster than holes).
- Current relation: **I_E = I_B + I_C** (emitter current = base + collector current).
- Gains: **α = I_C/I_E** (CB, <1, ≈0.95–0.99); **β = I_C/I_B** (CE current gain, typically 20–500).
- Relation: **β = α / (1 − α)**.
- For normal (active region) amplifier operation: **emitter–base junction forward biased, collector–base junction reverse biased**.

### Transistor as a Switch

- Operates between two states using the **cut-off** and **saturation** regions:
  - **Cut-off region:** no base current → transistor OFF → acts as **open switch** (no collector current).
  - **Saturation region:** sufficient base current → transistor fully ON → acts as **closed switch** (max collector current, small V_CE).
- Used in digital logic, relays, LED drivers.

### Transistor as an Amplifier

- Operates in the **active region** (EB forward, CB reverse biased).
- A small change in **base current** produces a large change in **collector current** → **current amplification**.
- The CE configuration provides **voltage gain, current gain, and power gain** and gives a **180° phase shift** between input and output.

### FET (brief)

- **FET (Field Effect Transistor):** a **unipolar** device (conduction by **one** type of carrier only — majority carriers).
- Three terminals: **Gate (G), Source (S), Drain (D)**.
- **Voltage-controlled** device (controlled by gate voltage) — unlike the BJT, which is **current-controlled**.
- **High input impedance** (much higher than BJT); draws negligible gate current.
- Types: **JFET** and **MOSFET** (MOSFET is the most widely used device in modern ICs/digital circuits).

> Key contrast: **BJT = bipolar, current-controlled, low input impedance; FET = unipolar, voltage-controlled, high input impedance.**

---

## Digital & Instrumentation Logic

### Number Systems

| System | Base | Digits used |
|---|---|---|
| Binary | 2 | 0, 1 |
| Decimal | 10 | 0–9 |
| Octal | 8 | 0–7 |
| Hexadecimal | 16 | 0–9, A–F |

- A **bit** = a single binary digit (0 or 1); a **byte** = **8 bits**; a **nibble** = **4 bits**.
- **Binary → Decimal:** each bit is weighted by a power of 2. Example: 1011₂ = 8+0+2+1 = **11₁₀**.
- **Decimal → Binary:** repeated division by 2, read remainders bottom-up.
- **Hex:** in hexadecimal, **A=10, B=11, C=12, D=13, E=14, F=15**.
- **4 binary bits = 1 hex digit.** Example: 1111₂ = **F₁₆ = 15₁₀**.
- Quick conversions: 10₁₀ = 1010₂ = A₁₆ ; 255₁₀ = 11111111₂ = FF₁₆ ; 8₁₀ = 1000₂ = 8₁₆.

### Basic Logic Gates

A **logic gate** is a digital circuit that performs a basic logical operation on one or more binary inputs to produce a single binary output.

**AND** — output 1 only if **all** inputs are 1 (Y = A·B):

| A | B | Y |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

**OR** — output 1 if **any** input is 1 (Y = A+B):

| A | B | Y |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 1 |

**NOT (Inverter)** — single input, output is the complement (Y = Ā):

| A | Y |
|---|---|
| 0 | 1 |
| 1 | 0 |

**NAND** — AND followed by NOT; output 0 only when all inputs are 1 (Y = (A·B)′):

| A | B | Y |
|---|---|---|
| 0 | 0 | 1 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

**NOR** — OR followed by NOT; output 1 only when all inputs are 0 (Y = (A+B)′):

| A | B | Y |
|---|---|---|
| 0 | 0 | 1 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 0 |

**XOR (Exclusive-OR)** — output 1 when inputs are **different** (Y = A⊕B):

| A | B | Y |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

**XNOR (Exclusive-NOR)** — output 1 when inputs are **same** (equality detector): 1,0,0,1 for inputs 00,01,10,11.

- **NAND and NOR are called universal gates** — any logic function can be built using only NAND gates or only NOR gates.
- The **NOT** gate is the only basic gate with a **single input**.
- **XOR** acts as a **difference / inequality detector**; **XNOR** detects equality.
- Boolean basics: A + 0 = A; A · 1 = A; A + 1 = 1; A · 0 = 0; A + Ā = 1; A · Ā = 0.
- **De Morgan's theorems:** (A·B)′ = A′ + B′ and (A+B)′ = A′·B′.

### Transducers / Sensors in Industrial Instrumentation

A **transducer** is a device that converts one form of energy/physical quantity into another (usually into an electrical signal). A **sensor** detects a physical quantity; an **actuator** converts a signal into action.

- **Thermocouple:**
  - Measures **temperature**.
  - Works on the **Seebeck effect** — a junction of **two dissimilar metals** produces a voltage (EMF) proportional to the temperature difference between the hot and cold junctions.
  - **Self-generating (active)** transducer — needs no external power. Used for high-temperature measurement.

- **LVDT (Linear Variable Differential Transformer):**
  - Measures **linear displacement / position**.
  - An **inductive** transducer: a movable core changes the mutual inductance between a primary and two secondary windings; output voltage is proportional to displacement.
  - Provides **direction (sense) of displacement** by phase. High accuracy, frictionless.

- **Strain Gauge:**
  - Measures **strain / force / pressure / weight** (used in **load cells**).
  - Works on the principle that the **electrical resistance** of a wire/foil **changes when it is mechanically deformed (stretched or compressed)**.
  - The sensitivity is given by the **gauge factor**; commonly used in a **Wheatstone bridge** circuit.

- **Other common sensors (quick reference):**
  - **Thermistor / RTD (e.g. Pt100):** temperature via change in resistance (RTD = positive coefficient; thermistor usually negative).
  - **Piezoelectric sensor:** measures pressure/vibration; generates voltage on mechanical stress.
  - **Potentiometer:** resistive displacement sensor.

> Classification recap: a **thermocouple is active (self-generating)**, while a **strain gauge and LVDT are passive** (need external excitation).
