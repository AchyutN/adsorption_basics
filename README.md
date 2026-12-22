# Adsorption Basics

Small Python models of how an adsorption bed fills up, built one step at a time. The goal is a full fixed-bed column simulator that predicts breakthrough curves.

| Folder | What it models | Status |
|---|---|---|
| [Week1 Solve_IVP](Week1%20Solve_IVP/IVP.py) | Loading at one spot, with the fluid concentration held constant | Done |
| [Week1 Single_Slice](Week1%20Single_Slice/PDE.py) | One well-mixed slice of bed, where concentration and loading change together | Done |
| Multi-slice column | Many slices in a row, each feeding the next | Next |

## The model

**Equilibrium loading (Langmuir isotherm):** how much the solid can hold at a given concentration

$$W^* = \frac{W_{max} K C}{1 + K C}$$

**Uptake rate (linear driving force):** how fast the solid fills

$$\frac{dW}{dt} = k\left(W^* - W\right)$$

**Mass balance on the fluid in one slice:** flow in, minus flow out, minus what sticks to the solid

$$\frac{dC}{dt} = \frac{u_0}{\varepsilon\,\Delta z}\left(C_{in} - C\right) - \frac{\rho_{bed}}{\varepsilon}\frac{dW}{dt}$$

| Symbol | Meaning | Units |
|---|---|---|
| $C$ | Concentration in the fluid | mg/m³ |
| $C_{in}$ | Concentration entering the slice (the feed, `Co`, for a single slice) | mg/m³ |
| $W$ | Loading on the solid | mg/g |
| $W^*$ | Equilibrium loading at $C$ (`Wsat` in the slice code) | mg/g |
| $W_{max}$ | Maximum loading | mg/g |
| $K$ | Langmuir constant | m³/mg |
| $k$ | Uptake rate constant | 1/min |
| $u_0$ | Superficial velocity | m/min |
| $\varepsilon$ | Void fraction of the bed | none |
| $\rho_{bed}$ | Adsorbent mass per volume of bed | g/m³ |
| $\Delta z$ | Slice thickness (`l` in the slice code) | m |

The Week1 Solve_IVP script calls the loading `q` instead of `W`, and `qsat` is its equilibrium loading.

## Results so far

- **Constant concentration:** the numerical solution matches the exact one, $q = q^*(1 - e^{-kt})$, to within about 0.0005 mg/g.
- **Single slice:** the outlet concentration stays near zero for about 50 minutes, then rises to the feed concentration as the solid fills.

## Assumptions

- Constant temperature and flow rate
- One adsorbate
- Each slice is well mixed
- Parameters are practice numbers, not real data

## Run it

```
python -m pip install numpy scipy matplotlib
python "Week1 Solve_IVP/IVP.py"
python "Week1 Single_Slice/PDE.py"
```
