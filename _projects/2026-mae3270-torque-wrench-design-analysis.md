---
layout: project
title: MAE 3270 - Torque Wrench Design and Analysis
---

## 5.1 The Baseline Design

![Baseline torque wrench design schematic]({{ "/assets/images/torque-wrench-baseline-schematic.png" | relative_url }}){: style="display: block; margin: 0 auto; width: 100%; max-width: 700px; padding: 8px; border: 2px solid #d0d0d0; border-radius: 8px; background: #fff; box-shadow: 0 2px 8px rgba(0, 0, 0, 0.12); box-sizing: border-box;"}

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

<div style="display: grid; grid-template-columns: 1fr; gap: 24px; align-items: start; width: 100%; max-width: 800px; margin: 20px auto;">
  <figure style="margin: 0; padding: 8px; border: 2px solid #d0d0d0; border-radius: 8px; background: #fff; box-shadow: 0 2px 8px rgba(0, 0, 0, 0.12);">
    <img src="{{ '/assets/images/Max_Normal_Stress_Base_Design.png' | relative_url }}" alt="Maximum normal stress in the baseline torque wrench design" style="width: 100%; height: auto; display: block; border-radius: 4px;">
  </figure>
  <figure style="margin: 0; padding: 8px; border: 2px solid #d0d0d0; border-radius: 8px; background: #fff; box-shadow: 0 2px 8px rgba(0, 0, 0, 0.12);">
    <img src="{{ '/assets/images/Base_Design_Total_Deflection.png' | relative_url }}" alt="Total deflection in the baseline torque wrench design" style="width: 100%; height: auto; display: block; border-radius: 4px;">
  </figure>
</div>

From the FEA performed in ANSYS, the maximum normal stress on the handle near the $\frac{3}{8}\,\mathrm{in}$ drive is $33{,}551\ \mathrm{psi}$, and the maximum deflection at the end of the torque wrench is
$0.4667\ \mathrm{in}$.

### 5.1.2 Questions

1. How do the maximum normal stresses from the FEA and hand calculations compare? If they differ significantly, why?

The hand calculation gives a maximum normal stress of $35{,}556\ \mathrm{psi}$, compared with $33{,}551\ \mathrm{psi}$ from the ANSYS result near the drive. The values are reasonably close, with the hand calculation slightly higher. Some difference is expected because the hand calculation idealizes the handle as a uniform cantilever, while the FEA model includes the actual geometry, fillets, and applied boundary conditions.

2. How do the displacements from the FEA and hand calculations compare? If they differ, why?

The hand calculation predicts a load-point deflection of $0.421\ \mathrm{in}$, while ANSYS reports a maximum total deflection of $0.4667\ \mathrm{in}$. The FEA result is about 11% higher. This difference may come from the idealized beam assumptions and the details of the model's geometry, boundary conditions, and mesh. A mesh-convergence study would help determine whether the FEA result is sufficiently resolved.

## 5.2 Your Design

### 5.2.1 Results

1. **CAD model:**

   ![Torque wrench CAD model with dimensions: length 20 inches, width 0.6 inches, and thickness 0.4 inches]({{ "/assets/images/torque-wrench-design-cad.png" | relative_url }}){: style="display: block; margin: 16px auto; width: 100%; max-width: 800px; padding: 8px; border: 2px solid #d0d0d0; border-radius: 8px; background: #fff; box-shadow: 0 2px 8px rgba(0, 0, 0, 0.12); box-sizing: border-box;"}

   ![Close-up CAD view of the torque wrench drive with 0.375-inch, 0.4-inch, and 0.1-inch dimensions]({{ "/assets/images/torque-wrench-cad-drive-dimensions.png" | relative_url }}){: style="display: block; margin: 16px auto; width: 100%; max-width: 800px; padding: 8px; border: 2px solid #d0d0d0; border-radius: 8px; background: #fff; box-shadow: 0 2px 8px rgba(0, 0, 0, 0.12); box-sizing: border-box;"}

   My designed torque wrench is very similar to the original design but with minor tweaks to fit into the design criteria. In order to make sure that the end of the torque wrench deflected at least 1in (one of the design criteria), the length of the wrench increased so it would be easier to hit this. Both of the b, and h dimensions also changed. b = 0.6in and h = 0.4in. Again this was to make it easier to hit the design criteria. In order to reduce stress concentrations at the drive, a 0.1in fillet was added and the material around the drive was turned into a circle. This helps with the torsion and shear forces that the drive experiences. 

2. **Material:** The selected material for the designed torque wrench is **ADI 900 Austempered Ductile Cast Iron**. Although this may seem like an unconventional choice, it was selected by comparing raw material cost with resistance to fatigue and fracture. Material indices were derived for both fatigue-versus-cost and fracture-versus-cost objectives.

#### Material Selection and Material Indicies

The torque wrench is modeled as a cantilevered beam of length $L$, thickness $b$, and width $h$. A lateral handle force $P = M/L$ produces a maximum bending moment of $M = 600\ \mathrm{in\mbox{-}lbf}$ at the drive end. Using beam theory and the rectangular-section moment of area, the load-point deflection and maximum normal bending stress are:

$$
\begin{aligned}
\delta &= \frac{M L^2}{3 E I}
       = \frac{4 M L^2}{E b h^3}, \\
\sigma_{\max} &= \frac{M(h/2)}{I}
       = \frac{6 M}{b h^2}.
\end{aligned}
$$

The design must **maximize handle deflection**, with $\delta \ge 1\ \mathrm{in}$ at $M = 600\ \mathrm{in\mbox{-}lbf}$, while minimizing cost and weight and satisfying three structural failure constraints:

- **Static strength ($X_o \ge 2$):** $\sigma_{\max} \le \sigma_f/2$, where $\sigma_f$ is the yield strength $\sigma_y$ for ductile materials or the ultimate tensile strength $\sigma_u$ for brittle materials.
- **Fully reversed fatigue at $10^5$ cycles** $\sigma_{\max} \le \sigma_{\mathrm{fat}}/1.5$.

- **Fracture from an edge crack of depth $a = 0.04\ \mathrm{in}$ ($X_K \ge 2$, $F = 1.12$):**

  $$
  \begin{aligned}
  \sigma_{\max}
  &\le \frac{K_{IC}}{X_K F \sqrt{\pi a}} \\
  &\approx \frac{K_{IC}}{0.794\ \mathrm{in}^{1/2}}.
  \end{aligned}
  $$

Because all three failure modes bound the same peak bending stress, we can write three bounding equations for each failure mode:

$$
\sigma_{\mathrm{allow}}
= 
    \frac{\sigma_f}{2},\,
    \frac{\sigma_{\mathrm{fat}}}{1.5},\,
    \frac{K_{IC}}{2 F \sqrt{\pi a}}
.
$$

##### 2. Derivation of Material Indices

We can say that for our torque wrench, we can set a constant L and find b and h as a function of L and material properties. This means $(b,h)$ are treated as design variables, setting $\sigma_{\max} = \sigma_{\mathrm{allow}}$ at a target deflection $\delta$ allows us to find b and h.

Taking the ratio $\delta/\sigma_{\max}$ gives the width $h$:

$$
\begin{aligned}
\frac{\delta}{\sigma_{\max}}
&= \frac{2 L^2}{3 E h}, \\
h &= \frac{2 L^2}{3\delta}
     \left(\frac{\sigma_{\mathrm{allow}}}{E}\right).
\end{aligned}
$$

Substituting $h$ into $\sigma_{\max} = 6M/(b h^2)$ gives the required thickness $b$:

$$
\begin{aligned}
b &= \frac{6 M}{\sigma_{\mathrm{allow}} h^2} \\
  &= \frac{27 M \delta^2}{2 L^4}
     \left(\frac{E^2}{\sigma_{\mathrm{allow}}^3}\right).
\end{aligned}
$$

To now include cost as a variable in our material index, we must find a way to relate the physical dimensions of the material to the cost/lb of the material. 

The handle volume is $V = Lbh$, its mass is $m = \rho V$, and its raw material cost is $C = C_m m$, where $C_m$ is the material price per pound. Substituting the design relations separates the functional requirements from the material properties:

$$
\begin{aligned}
C &= \left(\frac{9 M \delta}{L}\right)
     \left(\frac{C_m \rho E}{\sigma_{\mathrm{allow}}^2}\right).
\end{aligned}
$$

Rearranging for $\delta$ shows that maximizing deflection sensitivity for a given volume, weight, or budget yields the same indices as minimizing volume, weight, or cost for $\delta = 1\ \mathrm{in}$. Optimal materials therefore **maximize** the following indices:

| Design objective | Material index (maximize) | Physical meaning |
| :--- | :---: | :--- |
| **Minimum material cost** | $M_C = \dfrac{\sigma_{\mathrm{allow}}^2}{E\rho C_m}$ | Lowest raw material cost achieving $\delta \ge 1\ \mathrm{in}$ without failing |

##### 3. Active Failure Regimes and Granta EduPack Selection

Granta EduPack was used in a two-stage screening and ranking workflow:

1. **Limit stage (qualitative screening):** Candidates were limited to materials marked Recyclable, with Acceptable or Excellent freshwater corrosion resistance and Average or better machinability.
2. **Chart stage:** The deflection indices ($\sigma_{\mathrm{fat}}^2/E$ and $K_{IC}^2/E$) were plotted on the $y$-axis against cost per unit volume ($\rho C_m$) and density ($\rho$) on the $x$-axis, using logarithmic scales. 

![Granta EduPack fatigue-strength versus density-price chart highlighting ADI 900]({{ "/assets/images/granta-fatigue-cost-adi900.png" | relative_url }}){: style="display: block; margin: 16px auto; width: 100%; max-width: 1000px; padding: 8px; border: 2px solid #d0d0d0; border-radius: 8px; background: #fff; box-shadow: 0 2px 8px rgba(0, 0, 0, 0.12); box-sizing: border-box;"}

![Granta EduPack fatigue-strength versus density-price chart comparing highlighted material candidates]({{ "/assets/images/granta-fatigue-cost-comparison.png" | relative_url }}){: style="display: block; margin: 16px auto; width: 100%; max-width: 1000px; padding: 8px; border: 2px solid #d0d0d0; border-radius: 8px; background: #fff; box-shadow: 0 2px 8px rgba(0, 0, 0, 0.12); box-sizing: border-box;"}

Sliding this slope-1 selection line toward the upper-left identified ADI 900 austempered ductile iron as a good material choice. It combines a lower elastic modulus than steel with high fracture toughness and fatigue strength, along with low raw material cost.

###### Python Script to Validate the Material

<a href="{{ '/assets/downloads/torque_wrench_script.py' | relative_url }}" download>Download the Python validation script</a>

![Python script output validating the selected ADI 900 torque wrench design, including dimensions, deflection, stress, safety factors, weight, and cost]({{ "/assets/images/material-script-results.png" | relative_url }}){: style="display: block; margin: 16px auto; width: 100%; max-width: 800px; padding: 8px; border: 2px solid #d0d0d0; border-radius: 8px; background: #fff; box-shadow: 0 2px 8px rgba(0, 0, 0, 0.12); box-sizing: border-box;"}

![Feasible handle design space graph for the ADI 900 torque wrench design]({{ "/assets/images/material-design-space.png" | relative_url }}){: style="display: block; margin: 16px auto; width: 100%; max-width: 800px; padding: 8px; border: 2px solid #d0d0d0; border-radius: 8px; background: #fff; box-shadow: 0 2px 8px rgba(0, 0, 0, 0.12); box-sizing: border-box;"}

3. **FEA setup:**

   ![ANSYS boundary conditions showing a displacement constraint at the wrench drive and a 30 lbf force at the handle tip]({{ "/assets/images/fea-boundary-conditions.png" | relative_url }}){: style="display: block; margin: 16px auto; width: 100%; max-width: 800px; padding: 8px; border: 2px solid #d0d0d0; border-radius: 8px; background: #fff; box-shadow: 0 2px 8px rgba(0, 0, 0, 0.12); box-sizing: border-box;"}

In Ansys, the setup had simple fixed-free boundary conditions. I set the 3/8in drive to have zero displacement while a point load was added to the end face of the torque wrench with a load magnitude of 30lbf in the x-direction.

4. **Stress contour:**

   ![ANSYS normal stress contour for the ADI 900 torque wrench design]({{ "/assets/images/adi900-stress-contour.png" | relative_url }}){: style="display: block; margin: 16px auto; width: 100%; max-width: 800px; padding: 8px; border: 2px solid #d0d0d0; border-radius: 8px; background: #fff; box-shadow: 0 2px 8px rgba(0, 0, 0, 0.12); box-sizing: border-box;"}

   ![ANSYS total deformation contour for the ADI 900 torque wrench design]({{ "/assets/images/adi900-total-deformation.png" | relative_url }}){: style="display: block; margin: 16px auto; width: 100%; max-width: 800px; padding: 8px; border: 2px solid #d0d0d0; border-radius: 8px; background: #fff; box-shadow: 0 2px 8px rgba(0, 0, 0, 0.12); box-sizing: border-box;"}

5. **FEA summary:** Report the maximum normal stress (anywhere) and load-point deflection.

The maximum normal stress, ignoring the stress concentration at the drive, was found located extremely close to the clamped end of the torque wrench which is expected. This value is cited as 36246Psi which validates the python script's value of 37500Psi using beam theory. The deflection in ANSYS is also very close to the calculated value in the python script. This value came out to be 1.072in while in the script this value was calculated to be 1.059in. 

6. **Practical considerations:** Give the design's weight in pounds and cost in USD; summarize its recyclability, machinability, and corrosion resistance.

This design heavility optimized the cost while considering the mechanical criteria of the wrench. From a pure material cost standpoint, 

### 5.2.2 Reflection

Address each question in a few lines.

1. What other environmental, economic, safety, or aesthetic factors would you consider in a design that you were going to manufacture and sell?
2. What additional information, knowledge, and skills would you need to acquire to fully design, cost, and manufacture such a torque wrench?
3. Beyond Google searches and AI queries, if your job depended on it, how would you acquire the requisite knowledge and skills, and where might you find the information you need?
4. As you consider the above questions, why do you think lifelong learning is essential for engineers? How do you envision yourself approaching continuous learning throughout your career?
