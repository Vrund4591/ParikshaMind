# Elements of Mechanical Engineering

Exam-prep study notes for the GSSSB Junior Industries Inspector exam (Gujarat, India). Diploma/degree engineering level. Facts are written atomically for MCQ generation. SI units are used throughout unless stated otherwise.

---

## Fluid Mechanics

### Definition
Fluid mechanics is the branch of mechanics dealing with the behaviour of fluids (liquids and gases) at rest (fluid statics) and in motion (fluid dynamics). A fluid is a substance that deforms continuously under an applied shear stress, however small.

### Density and Specific Gravity
- **Density (ρ)**: mass per unit volume. Formula: ρ = m / V.
- SI unit of density: **kg/m³**. CGS unit: g/cm³.
- Density of pure water (at 4 °C) = **1000 kg/m³** = 1 g/cm³ = 1 g/mL.
- Density of mercury ≈ **13600 kg/m³** (13.6 g/cm³).
- Density of air at sea level (15 °C) ≈ **1.225 kg/m³**.
- **Specific weight (w or γ)**: weight per unit volume. Formula: w = ρg. SI unit: **N/m³**. For water, w ≈ 9810 N/m³ (using g = 9.81 m/s²).
- **Specific volume (v)**: volume per unit mass, the reciprocal of density. v = V/m = 1/ρ. SI unit: **m³/kg**.
- **Specific gravity (relative density)**: ratio of the density of a substance to the density of a reference substance (water at 4 °C for liquids/solids). Formula: SG = ρ_substance / ρ_water.
- Specific gravity is **dimensionless** (no units) because it is a ratio.
- Specific gravity of water = 1. Specific gravity of mercury = 13.6. SG > 1 means the substance sinks in water; SG < 1 means it floats.

### Pressure
- **Pressure (P)**: force acting normally (perpendicularly) per unit area. Formula: P = F / A.
- SI unit of pressure: **pascal (Pa)**, where 1 Pa = 1 N/m².
- Standard atmospheric pressure = **101325 Pa ≈ 101.325 kPa ≈ 1.01325 bar ≈ 760 mmHg ≈ 1 atm**.
- 1 bar = 100000 Pa = 10⁵ Pa = 100 kPa.
- 1 atm = 760 mm of Hg (mercury) = 10.33 m of water.
- **Hydrostatic pressure** in a static fluid at depth h: P = ρgh (gauge pressure due to fluid column). Pressure increases with depth and is independent of the shape of the container.
- Pressure at a point in a static fluid acts equally in all directions (Pascal's principle of pressure at a point).
- **Absolute pressure** = Gauge pressure + Atmospheric pressure. (P_abs = P_gauge + P_atm)
- **Gauge pressure**: pressure measured relative to (above) atmospheric pressure. A pressure gauge reads zero at atmospheric pressure.
- **Vacuum (negative gauge) pressure**: pressure below atmospheric; P_abs = P_atm − P_vacuum.
- Absolute pressure is always positive (≥ 0); gauge pressure can be positive or negative.
- Manometers, Bourdon tube gauges, and piezometers are used to measure pressure. A barometer measures atmospheric pressure.

### Pascal's Law
- **Statement**: Pressure applied to an enclosed (confined) fluid at rest is transmitted equally and undiminished in all directions throughout the fluid and acts perpendicularly on the surfaces of the container.
- Pascal's law is the working principle of the **hydraulic press, hydraulic lift, hydraulic jack, hydraulic brakes, and hydraulic crane**.
- **Hydraulic press / lift application**: For two connected pistons (small area A₁, large area A₂), the pressure is equal: P = F₁/A₁ = F₂/A₂.
- Force multiplication relation: **F₂ = F₁ × (A₂ / A₁)**. The system multiplies force by the ratio of piston areas (mechanical advantage = A₂/A₁).
- Volume of fluid displaced is equal on both sides, so F₁·d₁ = F₂·d₂ (work in = work out, ideally). The smaller piston moves a larger distance; the larger piston moves a smaller distance.
- A hydraulic system trades distance for force; it does not create energy (conservation of energy holds).

### Archimedes' Principle and Buoyancy
- **Buoyancy (buoyant force / upthrust)**: the upward force exerted by a fluid on a body wholly or partially immersed in it.
- **Archimedes' principle**: A body immersed (fully or partially) in a fluid experiences an upward buoyant force equal to the weight of the fluid displaced by the body.
- Formula for buoyant force: **F_B = ρ_fluid × V_displaced × g**, where V_displaced is the submerged volume.
- **Apparent (effective) weight** of a submerged body = True weight − Buoyant force.
- **Law of flotation**: A floating body displaces a weight of fluid equal to its own weight. At equilibrium, Weight of body = Buoyant force.
- Conditions (body density ρ_b vs fluid density ρ_f):
  - ρ_b > ρ_f → body **sinks**.
  - ρ_b = ρ_f → body floats fully submerged (neutral buoyancy).
  - ρ_b < ρ_f → body **floats** with part above the surface.
- The point of application of the buoyant force is the **centre of buoyancy** (the centroid of the displaced fluid volume).
- An iceberg floats with about 90% of its volume submerged because the density of ice (~917 kg/m³) is about 90% of the density of water.

### Viscosity (brief)
- **Viscosity**: the property of a fluid by which it resists relative motion (shear) between adjacent layers; internal friction of a fluid.
- **Newton's law of viscosity**: shear stress is proportional to the velocity gradient. τ = μ (du/dy), where du/dy is the rate of shear strain (velocity gradient).
- **Dynamic (absolute) viscosity (μ)**: SI unit **Pa·s** (pascal-second) = N·s/m². CGS unit: **poise** (P); 1 Pa·s = 10 poise.
- **Kinematic viscosity (ν)** = dynamic viscosity / density = μ/ρ. SI unit: **m²/s**. CGS unit: **stoke** (St); 1 m²/s = 10⁴ stokes.
- **Newtonian fluids** obey Newton's law of viscosity (e.g., water, air). **Non-Newtonian fluids** do not (e.g., blood, paint, ketchup).
- For most liquids, viscosity **decreases** with increasing temperature; for gases, viscosity **increases** with increasing temperature.

---

## Thermal Engineering

### Temperature and Heat
- **Temperature**: a measure of the degree of hotness or coldness of a body; it indicates the average kinetic energy of the molecules. It determines the direction of heat flow.
- **Heat**: a form of energy in transit that flows from a body at higher temperature to a body at lower temperature due to a temperature difference. SI unit: **joule (J)**. Other unit: calorie (1 cal = 4.186 J).
- **Heat vs temperature**: Heat is energy (extensive, depends on mass); temperature is an intensity factor (intensive, independent of mass). Heat flow stops when temperatures are equal (thermal equilibrium).
- **Zeroth law of thermodynamics**: If two bodies are each in thermal equilibrium with a third body, then they are in thermal equilibrium with each other. This law is the basis for the concept of temperature and thermometry.

### Temperature Scales and Conversions
- **Celsius (°C)**: water freezes at 0 °C, boils at 100 °C (at 1 atm).
- **Fahrenheit (°F)**: water freezes at 32 °F, boils at 212 °F (at 1 atm).
- **Kelvin (K)**: SI unit of temperature; the absolute scale. Absolute zero = 0 K = −273.15 °C. Water freezes at 273.15 K, boils at 373.15 K.
- Kelvin has no degree symbol (written "K", not "°K").
- **Conversions**:
  - **°F = (9/5) × °C + 32**
  - **°C = (5/9) × (°F − 32)**
  - **K = °C + 273.15** (often approximated as °C + 273)
  - **°C = K − 273.15**
- A change of 1 °C equals a change of 1 K. A change of 1 °C equals a change of 1.8 °F.
- **−40 °C = −40 °F** (the temperature where Celsius and Fahrenheit scales read equal).
- Rankine (°R) is the absolute scale corresponding to Fahrenheit: °R = °F + 459.67.

### Thermometry
- **Thermometry**: the science and practice of temperature measurement.
- A **thermometer** measures temperature using a temperature-dependent (thermometric) property such as expansion of liquid, gas pressure, electrical resistance, or thermo-emf.
- Types: liquid-in-glass (mercury, alcohol) thermometers, bimetallic thermometers, gas thermometers, resistance thermometers (RTD), thermistors, thermocouples (thermo-emf, Seebeck effect), and radiation/optical pyrometers (for very high temperatures).
- **Mercury** thermometers: usable range about −39 °C to 357 °C. **Alcohol** thermometers measure lower temperatures (down to about −115 °C).
- The **constant-volume gas thermometer** is highly accurate and is used as a standard for calibration.
- **Pyrometers** measure high temperatures (e.g., furnaces) without contact, by sensing radiation.

### Pressure and Humidity (basics)
- **Humidity**: the amount of water vapour present in air.
- **Absolute humidity**: mass of water vapour per unit volume of air (kg/m³ or g/m³).
- **Specific humidity**: mass of water vapour per unit mass of dry air.
- **Relative humidity (RH)**: the ratio of the actual amount of water vapour (vapour pressure) in air to the maximum amount the air can hold (saturation vapour pressure) at the same temperature, expressed as a percentage. RH = (actual vapour pressure / saturation vapour pressure) × 100%.
- At saturation, RH = 100%. The **dew point** is the temperature at which air becomes saturated (RH = 100%) and water vapour begins to condense.
- Humidity is measured by a **hygrometer**; the **sling psychrometer** (wet-bulb and dry-bulb thermometers) is commonly used.

### Thermal Expansion
- **Thermal expansion**: the tendency of matter to change its dimensions (length, area, volume) in response to a change in temperature; most substances expand on heating.
- **Linear expansion** (1-D, rods/wires): ΔL = α · L₀ · ΔT, and final length L = L₀(1 + α ΔT).
  - **α** = coefficient of linear expansion. Unit: **per kelvin (K⁻¹)** or per °C.
- **Area (superficial) expansion** (2-D, sheets): ΔA = β · A₀ · ΔT, and A = A₀(1 + β ΔT).
  - **β** = coefficient of area (superficial) expansion. Unit: K⁻¹.
- **Volumetric (cubical) expansion** (3-D, solids/liquids): ΔV = γ · V₀ · ΔT, and V = V₀(1 + γ ΔT).
  - **γ** = coefficient of volumetric (cubical) expansion. Unit: K⁻¹.
- **Relation among coefficients (for an isotropic solid)**: **α : β : γ = 1 : 2 : 3**, i.e., **β = 2α** and **γ = 3α**.
- Typical α for steel ≈ 12 × 10⁻⁶ /°C; for aluminium ≈ 23 × 10⁻⁶ /°C; for copper ≈ 17 × 10⁻⁶ /°C.
- **Anomalous expansion of water**: between 0 °C and 4 °C water contracts on heating; it has maximum density at 4 °C. This is why ice floats and ponds freeze from the top.
- Practical effects: expansion gaps in railway tracks/bridges, bimetallic strips in thermostats, overflow of liquids in containers.

### Pure Substances and Phase Change
- **Pure substance**: a substance that has a fixed (homogeneous and invariable) chemical composition throughout (e.g., water, nitrogen). A mixture of phases of the same substance (e.g., ice + water + steam) is still a pure substance.
- **Phases**: solid, liquid, and gas (vapour). **Phase change** is the transformation between these phases.
- Phase change terms: melting/fusion (solid→liquid), freezing/solidification (liquid→solid), vaporization/boiling (liquid→vapour), condensation (vapour→liquid), sublimation (solid→vapour directly), deposition (vapour→solid directly).
- **Latent heat**: heat absorbed or released during a phase change at constant temperature.
  - Latent heat of fusion of ice = **334 kJ/kg** (≈ 80 cal/g).
  - Latent heat of vaporization of water = **2257 kJ/kg** (≈ 540 cal/g) at 100 °C.
- **Sensible heat**: heat that changes the temperature of a substance (no phase change). Q = m·c·ΔT, where c = specific heat capacity.
- **Specific heat capacity (c)**: heat required to raise the temperature of unit mass by 1 K. SI unit: **J/(kg·K)**. Specific heat of water ≈ **4186 J/(kg·K)** (≈ 4.186 kJ/kg·K).
- During a phase change at the saturation pressure, temperature stays **constant** while heat is added/removed.
- Terminology for water vapour: **saturated liquid**, **wet vapour** (liquid + vapour mixture), **dry saturated vapour**, and **superheated vapour**.
- The **triple point** of water is the unique state where solid, liquid, and vapour coexist in equilibrium: T = 0.01 °C (273.16 K), P = 0.611 kPa.
- The **critical point** of water: T ≈ 374 °C, P ≈ 22.06 MPa; above this, liquid and vapour phases are indistinguishable.

### Entropy (concept)
- **Entropy (S)**: a thermodynamic property that measures the degree of disorder (randomness) of a system, or the amount of thermal energy not available to do work.
- Change in entropy (reversible process): **dS = δQ_rev / T**. SI unit of entropy: **J/K** (specific entropy: J/(kg·K)).
- **Second law of thermodynamics (entropy statement)**: The total entropy of an isolated system (or the universe) always increases for any spontaneous/irreversible process and remains constant only for a reversible process. ΔS_universe ≥ 0.
- Entropy of a system increases when heat is added and decreases when heat is removed.
- Entropy is a measure of irreversibility; for a real (irreversible) process, entropy is generated.

---

## Heat Transfer

### Definition
Heat transfer is the science of the transfer (flow) of thermal energy due to a temperature difference. Heat always flows from a region of higher temperature to a region of lower temperature. There are three modes: **conduction, convection, and radiation**.

### Conduction
- **Conduction**: transfer of heat through a material by direct molecular interaction (vibration and free-electron drift) **without bulk movement of the material**. It is the dominant mode in solids, especially metals.
- **Fourier's law of heat conduction**: **Q = −k · A · (dT/dx)**.
  - Q = rate of heat transfer (W); k = thermal conductivity (W/m·K); A = cross-sectional area (m²); dT/dx = temperature gradient (K/m).
  - For a plane wall of thickness L: **Q = k · A · (T₁ − T₂) / L**.
  - The negative sign indicates heat flows in the direction of decreasing temperature.
- **Thermal conductivity (k)**: SI unit **W/(m·K)**. Higher k = better conductor.
  - Silver/copper have very high k (copper ≈ 385–400 W/m·K); air and insulators have very low k (air ≈ 0.024 W/m·K).
  - Metals conduct heat well (free electrons); gases and insulators conduct poorly.
- **Thermal resistance** (conduction, plane wall): R = L / (k·A); unit K/W. Heat flow Q = ΔT / R (analogous to Ohm's law).

### Convection
- **Convection**: transfer of heat between a solid surface and an adjacent moving fluid (liquid or gas); heat is carried by the **bulk motion of the fluid**.
- **Newton's law of cooling**: **Q = h · A · (T_s − T_∞)**.
  - Q = rate of convective heat transfer (W); h = convective heat transfer coefficient (W/m²·K); A = surface area (m²); T_s = surface temperature; T_∞ = surrounding fluid temperature.
- **Convective heat transfer coefficient (h)**: SI unit **W/(m²·K)**.
- Types:
  - **Natural (free) convection**: fluid motion caused by density (buoyancy) differences from heating (e.g., warm air rising).
  - **Forced convection**: fluid motion driven by an external means such as a fan, pump, or blower.
- Newton's law of cooling also implies the rate of heat loss of a body is proportional to the temperature difference between the body and its surroundings (for small differences).

### Radiation
- **Radiation**: transfer of heat by electromagnetic waves (infrared); it requires **no medium** and can occur through a vacuum (e.g., heat from the Sun).
- **Stefan–Boltzmann law**: the energy radiated per unit area by a black body is proportional to the fourth power of its absolute temperature. **E = σ · T⁴** (black body); for a real surface **E = ε · σ · T⁴**.
  - σ = Stefan–Boltzmann constant = **5.67 × 10⁻⁸ W/(m²·K⁴)**.
  - T = absolute temperature in **kelvin (K)**; ε = emissivity (0 ≤ ε ≤ 1; ε = 1 for a perfect black body).
- Net radiant heat exchange between a body (T₁) and surroundings (T₂): **Q = ε · σ · A · (T₁⁴ − T₂⁴)**.
- A **black body** is a perfect emitter and perfect absorber (absorptivity = emissivity = 1). A perfect reflector has ε = 0.
- **Emissivity (ε)** is dimensionless. Dark, rough surfaces radiate/absorb better; shiny, polished surfaces reflect more and radiate less.
- Radiation is the only mode that does not need a material medium; conduction and convection both require matter.

### Quick comparison
- Conduction → solids, no material movement, Fourier's law (Q = kAΔT/L).
- Convection → fluids, bulk fluid movement, Newton's law of cooling (Q = hAΔT).
- Radiation → no medium needed, EM waves, Stefan–Boltzmann law (Q ∝ T⁴).

---

## Refrigeration and Air Conditioning

### Definition
- **Refrigeration**: the process of removing heat from a confined space or substance to lower and maintain its temperature below that of the surroundings; the heat is rejected to a higher-temperature surroundings.
- A refrigerator is a device that transfers heat from a low-temperature region to a high-temperature region using external work input (it is a reversed heat engine).

### Vapour Compression Refrigeration Cycle (main components)
The most common refrigeration cycle. Four basic components and their functions:
1. **Compressor**: compresses the low-pressure, low-temperature refrigerant vapour into high-pressure, high-temperature vapour. **Work (electrical energy) is input here.**
2. **Condenser**: the high-pressure vapour **rejects heat** to the surroundings and condenses into a high-pressure liquid. (Heat rejection; outside/back of the fridge.)
3. **Expansion device (expansion valve / throttle / capillary tube)**: reduces the pressure of the liquid refrigerant, lowering its temperature (throttling process).
4. **Evaporator**: the low-pressure liquid refrigerant **absorbs heat** from the space being cooled and evaporates into vapour. (Heat absorption; the cooling effect happens here.)
- Flow order: Compressor → Condenser → Expansion valve → Evaporator → (back to) Compressor.
- The **refrigerant** absorbs heat in the evaporator (cooling effect) and rejects it in the condenser.

### Coefficient of Performance (COP)
- **COP**: the performance index of a refrigerator/heat pump; the ratio of the desired effect (heat transferred) to the work input.
- **COP of a refrigerator** = Refrigerating effect / Work input = **Q_L / W**, where Q_L = heat absorbed from the cold space.
- **COP of a heat pump** = Q_H / W, where Q_H = heat delivered to the hot space.
- Relation: **COP_heat pump = COP_refrigerator + 1**.
- COP is **dimensionless** and is usually **greater than 1** for refrigerators.
- Higher COP means a more efficient (more economical) refrigeration system.

### Unit of Refrigeration (Ton)
- **Ton of refrigeration (TR)**: the standard unit of refrigerating capacity; the rate of heat removal equal to the heat required to melt 1 short ton (2000 lb ≈ 907 kg) of ice at 0 °C in 24 hours.
- **1 TR = 3.5 kW = 3500 W (≈ 3.517 kW) = 12000 BTU/hour = 211 kJ/min** (≈ 3024 kcal/hour).
- Refrigerating effect / cooling capacity is the rate at which heat is removed from the refrigerated space.

### Common Refrigerants
- A **refrigerant** is the working fluid in a refrigeration cycle that absorbs and rejects heat through phase changes (evaporation and condensation).
- Common/important refrigerants:
  - **R-12** (CFC, dichlorodifluoromethane) — older, now phased out (ozone-depleting).
  - **R-22** (HCFC, chlorodifluoromethane) — older AC refrigerant, being phased out.
  - **R-134a** (HFC, tetrafluoroethane) — common in refrigerators and car air conditioners; no chlorine, ozone-friendly.
  - **R-410A** and **R-32** — modern AC refrigerants.
  - **R-717 (Ammonia, NH₃)** — used in large industrial refrigeration; excellent properties but toxic.
  - **R-744 (Carbon dioxide, CO₂)** and **R-290 (Propane)** — natural refrigerants.
- **CFCs** (chlorofluorocarbons) deplete the ozone layer and are banned under the Montreal Protocol. Refrigerant impact measures: **ODP** (Ozone Depletion Potential) and **GWP** (Global Warming Potential).
- A good refrigerant should have a high latent heat of vaporization, suitable boiling point, non-toxic, non-flammable, non-corrosive, and chemically stable properties.

### Air Conditioning (basics)
- **Air conditioning**: the simultaneous control of temperature, humidity, air purity (cleanliness/filtration), and air circulation/distribution in an enclosed space for human comfort or industrial processes.
- The four functions of an air conditioner: control of (1) temperature, (2) humidity, (3) air cleanliness (filtering), and (4) air motion/circulation.
- An air conditioner uses the same vapour compression cycle: the **evaporator (cooling coil)** absorbs heat from room air; the **condenser** rejects heat outdoors.
- **Comfort air conditioning** maintains conditions comfortable for people; **industrial air conditioning** maintains conditions required by a process or product.
- Typical human comfort conditions: temperature about **22–27 °C** with relative humidity about **40–60%**.
- **Psychrometry** is the study of the properties of moist air (air–water vapour mixtures) used in air-conditioning design; properties are read from a **psychrometric chart**.
- Air conditioners are rated in tons of refrigeration (e.g., a "1.5 ton" AC ≈ 5.27 kW of cooling capacity).
