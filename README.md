# [![PolyU AI & Robotics Club · ABU Robocon 2027 · Mechanical Track · The Pursuit of Mustika Nusantara](.github/readme/robocon.svg)](#reference-answer)

<div align="center">

[![Tutorial 1 files](.github/readme/files.svg)](./Tutorial%201/)
[![Reference answer](.github/readme/reference.svg)][example]
[![Submit Tutorial 1](.github/readme/submit.svg)][submit]
[![Review other groups’ designs](.github/readme/review.svg)][reviews]

</div>

## Tutorial 1 · AI-assisted CAD

Build a part in **FreeCAD with MCP**. Then show how your **Transporter (TR)** will pass blocks and the Mustika ball to your **Builder (BR)** in area H.

**Suggested deadline** &nbsp; 19 Dec 2026 (optional)

| Resource | Where to start |
| :-- | :-- |
| [3D field workshop][workshop] · PPTX | Build-off brief on slide 21, design review on slides 24–25. |
| [FreeCAD setup][setup] · DOCX | Follow sections 4 and 10, then test the connection in section 11. |
| [Wheel module][parts] · FCStd | Download the [chassis plate][plate], [motor bracket][bracket] and [wheel][wheel]. |
| [Match briefing][briefing] · PPTX | Rules on slide 7, robot routes on slides 31–35. |
| [CAD self-study guide][guide] · PDF | Choose a CAD tool and try the exercise on page 3. |

## Reference answer

**Can the Builder turn a Sky cube without putting it down?** In the [instructor’s Sky gripper design][example], a 210 mm cube clears the rail by 13.5 mm at 45°. The next test is whether the pads slip on a real block.

| [![Front view of the open jaws around a 210 mm cube][open]][open] | [![Front view of the pads gripping a 200 mm cube][grip]][grip] | [![Side view of a 210 mm cube rolled 45 degrees][roll]][roll] |
| :--: | :--: | :--: |
| **Open**<br>19 mm per side | **Grip**<br>200 mm cube | **Roll 45°**<br>210 mm cube |

[FreeCAD model (ZIP)][model] · [Area H handover][handover] · [13 pose checks][poses] · [All reference files][reference]

## Submit your design

Sign in to GitHub and submit both parts in **one group post** using the [submission form][submit]. If you submit in stages, choose **Part A only** first and **Part B only** later. Edit existing posts for corrections.

1. **Part A · Build a part.** Start with the [wheel module][parts]. Model a wheel guard, battery tray, Sky-cube finger or a part you propose. Include your prompt log, corrections and measured checks for clearance and interference.
2. **Part B · Present both robots.** Label each mechanism on your sketches with its task, rule and working height. Include a handover drawing, mass and cost estimates, and a plan to test your biggest assumption.
3. **Pitch · Make the case.** Back three claims with evidence. Compare two designs under the same load, pose and success criteria. Name a weakness and the test result that would make you switch.

<details>
<summary><strong>Post title and attachment checklist</strong></summary>

- Use `[T1][Group <n>] <one-line pitch>` as the title.
- Drag a ZIP of your editable `.FCStd` model into a text box (25 MB maximum).
- Attach at least two PNG or JPG screenshots showing your part on its own and in the assembly.
- Check every mechanism against the ABU Robocon 2027 rulebook V1.1 and the field appendix, then tick the three boxes in the form.

</details>

## Peer review template

Each member must review **at least two other groups** and answer every question on their own group’s post. [Upvote the designs you would build][reviews]. The groups with the most votes present first.

<details>
<summary><strong>Copy the Markdown template into a reply</strong></summary>

Give each criterion a score from 1 to 5. Cite a measurement, sketch or rule to explain your score.

```markdown
### Review by [your name], Group [number]

| Criterion | Score (1–5) | Evidence |
| --- | --- | --- |
| Rules — Does the action count under V1.1? | | |
| Function — Will it work at the stated height, load and pose? | | |
| Build and cost — Can we make it within the mass and cost limits? | | |
| Pitch — Does the evidence support each claim? | | |

**Most convincing point**

**Hardest question or biggest risk**

**Would I build this instead of our design?** Yes / No / With changes
```

</details>

---

[Ask a question][qa] &nbsp; · &nbsp; [Back to Tutorial 1](#tutorial-1--ai-assisted-cad)

<sub>PolyU AI &amp; Robotics Club · Mechanical track training materials · All rights reserved.</sub>

[workshop]: ./Tutorial%201/Robocon%202027%20-%203D%20Field%20Workshop%20%28MCP%20live%20build%29.pptx?raw=true
[setup]: ./Tutorial%201/MCP_CAD_guide/Connecting-MCP-to-CAD-Tools.docx?raw=true
[parts]: ./Tutorial%201/Wheel%20Module%20Parts/
[plate]: ./Tutorial%201/Wheel%20Module%20Parts/Chassis%20Plate.FCStd?raw=true
[bracket]: ./Tutorial%201/Wheel%20Module%20Parts/Motor%20Bracket.FCStd?raw=true
[wheel]: ./Tutorial%201/Wheel%20Module%20Parts/Wheel.FCStd?raw=true
[briefing]: ./Tutorial%201/match%20principle/Robocon_2027_Student_Training_Exam_Adjusted_EN.pptx?raw=true
[guide]: ./self%20study%20resources%20for%20CAD/pdf/Robocon_CAD_Self_Study_Guide.pdf
[example]: https://github.com/PolyU-FENG-AI-Robotics-Club/AI-RoboticsClubMecha2027/discussions/9
[reference]: https://github.com/PolyU-FENG-AI-Robotics-Club/AI-RoboticsClubMecha2027/tree/main/Tutorial%201/Reference%20answer
[model]: https://github.com/PolyU-FENG-AI-Robotics-Club/AI-RoboticsClubMecha2027/raw/main/Tutorial%201/Reference%20answer/SkyGripper_Module_v2_FCStd.zip
[open]: https://raw.githubusercontent.com/PolyU-FENG-AI-Robotics-Club/AI-RoboticsClubMecha2027/main/Tutorial%201/Reference%20answer/images/04_v2_front_open210.png
[grip]: https://raw.githubusercontent.com/PolyU-FENG-AI-Robotics-Club/AI-RoboticsClubMecha2027/main/Tutorial%201/Reference%20answer/images/03_v2_front_grip200.png
[roll]: https://raw.githubusercontent.com/PolyU-FENG-AI-Robotics-Club/AI-RoboticsClubMecha2027/main/Tutorial%201/Reference%20answer/images/05_v2_side_roll45_210.png
[handover]: https://github.com/PolyU-FENG-AI-Robotics-Club/AI-RoboticsClubMecha2027/blob/main/Tutorial%201/Reference%20answer/images/B2_transfer_H.png
[poses]: https://github.com/PolyU-FENG-AI-Robotics-Club/AI-RoboticsClubMecha2027/blob/main/Tutorial%201/Reference%20answer/drawings/envelope_check.md
[submit]: https://github.com/PolyU-FENG-AI-Robotics-Club/AI-RoboticsClubMecha2027/discussions/new?category=tutorial-submission
[reviews]: https://github.com/PolyU-FENG-AI-Robotics-Club/AI-RoboticsClubMecha2027/discussions/categories/tutorial-submission
[qa]: https://github.com/PolyU-FENG-AI-Robotics-Club/AI-RoboticsClubMecha2027/discussions/categories/q-a
