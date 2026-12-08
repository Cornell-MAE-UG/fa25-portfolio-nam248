---
layout: project
title: MAE 3270 - Torque Wrench Design and Analysis
---

## 5.1 The Baseline Design

![Baseline torque wrench design schematic]({{ "/assets/images/torque-wrench-baseline-schematic.png" | relative_url }}){: style="display: block; margin: 0 auto; width: 100%; max-width: 700px;"}

The baseline torque wrench handle is modeled as a uniform rectangular cantilever beam of length $L$, thickness $b$, and width $h$, subjected to a rated torque of $M = 600\ \mathrm{in\mbox{-}lbf}$ (equivalent to a lateral force $P = M/L = 37.5\ \mathrm{lbf}$ applied at the load point).

The material is M42 tool steel, with

$$
\begin{aligned}
L &= 16.0\ \mathrm{in}, &
h &= 0.45\ \mathrm{in}, &
b &= 0.50\ \mathrm{in}, &
E &= 32 \times 10^6\ \mathrm{psi}.
\end{aligned}
$$


### 5.1.1 Results

1. **Hand calculations:** 

To calculate the base design's maximum normal stress, we must find the normal stress at the clamped end of the torque wrench. We can use beam theory, the material, and the dimensions of the torque wrench to calculate this.

The rectangular cross-section's second moment of area is

$$
\begin{aligned}
I &= \frac{b h^3}{12} \\
  &= \frac{(0.50\ \mathrm{in})(0.45\ \mathrm{in})^3}{12} \\
  &= 3.797 \times 10^{-3}\ \mathrm{in^4}.
\end{aligned}
$$

**Maximum Normal Stress ($\sigma_{\max}$):** The maximum normal bending stress occurs at the outer fibers ($y = \pm h/2$) at the fixed root of the handle ($x = 0$):

$$
\begin{aligned}
\sigma_{\max}
&= \frac{M(h/2)}{I}
 = \frac{6M}{b h^2} \\
&= \frac{6(600\ \mathrm{in\mbox{-}lbf})}
        {(0.50\ \mathrm{in})(0.45\ \mathrm{in})^2} \\
&= 35{,}556\ \mathrm{psi}
 \approx \mathbf{35.56\ \mathrm{ksi}}.
\end{aligned}
$$

**Load-Point Deflection ($\delta$):** Modeling the handle as a cantilever beam with a tip load $P = M/L$,

$$
\begin{aligned}
\delta
&= \frac{P L^3}{3EI}
 = \frac{M L^2}{3EI} \\
&= \frac{(600\ \mathrm{in\mbox{-}lbf})(16.0\ \mathrm{in})^2}
        {3(32 \times 10^6\ \mathrm{psi})(3.797 \times 10^{-3}\ \mathrm{in^4})} \\
&= \mathbf{0.421\ \mathrm{in}}.
\end{aligned}
$$

2. **Finite element analysis (FEA):**

<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; align-items: start; width: calc(100vw - 32px); max-width: 1400px; margin-left: 50%; transform: translateX(-50%);">
  <figure style="margin: 0;">
    <img src="{{ '/assets/images/Max_Normal_Stress_Base_Design.png' | relative_url }}" alt="Maximum normal stress in the baseline torque wrench design" style="width: 100%; height: auto; display: block;">
  </figure>
  <figure style="margin: 0;">
    <img src="{{ '/assets/images/Base_Design_Total_Deflection.png' | relative_url }}" alt="Total deflection in the baseline torque wrench design" style="width: 100%; height: auto; display: block;">
  </figure>
</div>

From the FEA done in ANSYS, we can see that the 

### 5.1.2 Questions

1. How do the maximum normal stresses from the FEA and hand calculations compare? If they differ significantly, why?
2. How do the displacements from the FEA and hand calculations compare? If they differ, why?

## 5.2 Your Design

### 5.2.1 Results

1. **CAD model:** Add images of the model showing all key dimensions.
2. **Material:** Describe the material and its relevant mechanical properties.
3. **FEA setup:** Add a diagram showing how loads and boundary conditions were applied to the model.
4. **Stress contour:** Add the FEA contour plot of maximum normal stress.
5. **FEA summary:** Report the maximum normal stress (anywhere) and load-point deflection.
6. **Practical considerations:** Give the design's weight in pounds and cost in USD; summarize its recyclability, machinability, and corrosion resistance.

### 5.2.2 Reflection

Address each question in a few lines.

1. What other environmental, economic, safety, or aesthetic factors would you consider in a design that you were going to manufacture and sell?
2. What additional information, knowledge, and skills would you need to acquire to fully design, cost, and manufacture such a torque wrench?
3. Beyond Google searches and AI queries, if your job depended on it, how would you acquire the requisite knowledge and skills, and where might you find the information you need?
4. As you consider the above questions, why do you think lifelong learning is essential for engineers? How do you envision yourself approaching continuous learning throughout your career?
