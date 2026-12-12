# Tutorial 1 · AI-assisted CAD and the two-robot concept

> **ABU Robocon 2027 — The Pursuit of Mustika Nusantara** · PolyU AI & Robotics Club, mechanical track

<p align="center">
  <a href="https://github.com/AndyPawn/AI-RoboticsClubMecha2027/discussions/new?category=tutorial-1-submissions"><b>📮 Submit Tutorial 1 · 提交作业</b></a>
  &nbsp;·&nbsp;
  <a href="https://github.com/AndyPawn/AI-RoboticsClubMecha2027/discussions/categories/tutorial-1-submissions"><b>👀 See all submissions and review them · 查看与互评</b></a>
</p>

| Deadline | What | |
|---|---|---|
| **Sat 2 Jan 2027, 23:59** | Post your group submission (Part A + Part B + pitch) | ⏳ |
| **Thu 7 Jan 2027, 23:59** | Peer reviews done; every question on your post answered | 💬 |
| **Sat 9 Jan 2027** | Full online review: the most-upvoted pitches present first | 🏆 |

---

## 1 · What we covered

| Material | Use it for |
|---|---|
| [3D Field Workshop slides (MCP live build)](./Robocon%202027%20-%203D%20Field%20Workshop%20%28MCP%20live%20build%29.pptx) | Field heights, scoring, concept reviews, the live build, the build-off brief (slide 21) |
| [Student training briefing](./match%20principle/Robocon_2027_Student_Training_Exam_Adjusted_EN.pptx) | Game tasks, key rules, team roles, timing estimates |
| [Connecting MCP to CAD tools](./MCP_CAD_guide/Connecting-MCP-to-CAD-Tools.docx) | Step-by-step setup guide |
| [Wheel module parts](./Wheel%20Module%20Parts/) | `Chassis Plate.FCStd`, `Motor Bracket.FCStd`, `Wheel.FCStd`: **your starting point for Part A** |
| [CAD self-study guide](../self%20study%20resources%20for%20CAD/pdf/Robocon_CAD_Self_Study_Guide.pdf) | Learning a second CAD package |

**Numbers you will need again**

- Field heights from ground: transfer area H and L1 at **600 mm**, L2 at **900 mm**, central pillar rim at **1,700 mm**, ground pickup pillar rim at **500 mm**.
- Transfer area H: **1,000 × 1,000 mm**. The ramp run is 3,500 mm; the stairs are 4 × 150 mm rises.
- Robot size: start inside **700 × 700 × 700 mm**; in-game envelope **1,400 × 1,000 × 1,200 mm** (L × W × H).
- Mass: both robots, with batteries, in-match cables and manual operating devices, **≤ 60 kg**.
- Capacity: TR carries at most **3** blocks, BR at most **2**. TR may be manual; BR is autonomous. No robot-to-robot communication.
- Objects: Earth **350 mm**, Sky **200 mm** nominal (allow **+5 %**).

**FreeCAD + MCP setup (slide 19).** Done when the assistant can call `get_connection_status` and FreeCAD answers.

1. FreeCAD **1.1.4+**
2. Python 3.11+ venv → `pip install freecad-robust-mcp` (release 0.7.x)
3. Unzip the matching 0.7.x workbench into `%APPDATA%\FreeCAD\v1-1\Mod` (it is not in the Addon Manager)
4. `freecad-mcp --pair-bridge`, from the same Windows account that runs FreeCAD
5. Copy the club entry into `.codex\config.toml` and change both paths to your own
6. In FreeCAD: *Robust MCP Bridge* workbench → *Start MCP Bridge*, then run `freecad-mcp --check`

Stuck? Slide 20 has the error → cause → fix table.

---

## 2 · The assignment

One submission per group, posted as **one Discussion**. It has three parts.

### Part A · Build-off: add the part the wheel module still needs *(pairs inside your group)*

Open the three wheel-module parts and add **one** of these with FreeCAD + MCP:

| | Part | Requirements |
|---|---|---|
| **A** | Wheel guard | 3 mm bent plate over the top of the tyre. **≥ 5 mm** clear of the tyre. Bolts onto the plate grid. |
| **B** | Battery tray | Holds a **140 × 45 × 30 mm** pack with **1 mm** clearance and two strap slots. Must clear the motor. |
| **C** | Sky-cube finger | One jaw of a gripper for a **200 mm** cube that may be **210 mm**. **2 mm** pocket for a TPU pad. |

Rules, as in class:
1. **Plan:** write **at most six prompts**. One feature each, every size in mm.
2. **Build:** send them in order and ask for a screenshot after every feature.
3. **Prove:** ask for the sizes and a clash check against the whole module.
4. **Score:** **+1** per check passed, **−1** per correction prompt.

**Deliver:** zipped editable `.FCStd`, 2 or more screenshots, the prompt log, the correction you needed and the number that was missing, and the measured proof checks.

### Part B · Concept pack *(whole group)*

What slide 25 asks you to bring to the concept check:

- **Annotated TR and BR sketches.** Label every mechanism with its task, the rule that decides whether it counts, and the field height it works at.
- **Shared transfer drawing** for area H: the unload order, and how BR supports the Mustika ball before TR lets go.
- **First mass and cost estimates:** quantity × price, make / buy / reuse, unquoted items marked *TBQ*, checked against the 60 kg limit and the spending limit.
- **The riskiest open assumption**, with how, when and by whom it will be tested.

### 🎯 The pitch · Convince the other groups *(the core of this assignment)*

In the real competition only one design gets built. Your post has to make a sceptical engineer from another group say *"yes, build that one."* The form asks for:

1. **One-sentence pitch.** What your design does better, with a number in it.
2. **Three highlights, each with evidence:** a measured number, a screenshot, a rule clause or a cost line. **A highlight without evidence scores 0.**
3. **Why this concept and not your alternative.** Same load, same pose, same success condition (slide 24).
4. **Known weaknesses, and the test result that would make you switch.** Honest limits make a pitch more convincing, not less.

---

## 3 · How to submit

1. Click **[📮 Submit Tutorial 1](https://github.com/AndyPawn/AI-RoboticsClubMecha2027/discussions/new?category=tutorial-1-submissions)**. You need a GitHub account with access to this repository.
2. Title: `[T1][Group 3] <your one-line pitch>`.
3. Fill in every section. **Attach files by dragging them into a text box:** zip `.FCStd` files first (max 25 MB); images go in directly.
4. Post. **One post per group.** To change something, click `···` → *Edit* on your post. Do not post again.

---

## 4 · Peer review · 互评

Every member reviews **at least 2 submissions from other groups**, as a reply on their Discussion, using this template:

```markdown
### Review by <name>, Group <n>

| Criterion | Score (1–5) | Why |
|---|---|---|
| Rule compliance: does it actually count under V1.1? | | |
| Function: will it work at the stated height, load and pose? | | |
| Build and cost: can we make it, within mass and budget? | | |
| Persuasiveness: is every highlight backed by evidence? | | |

**Most convincing point:**
**My hardest question / biggest risk I see:**
**Would I build this instead of our own design? (yes / no / with change):**
```

Rules:

- **Be specific.** "Looks good" is not a review. Point to a number, a sketch or a rule.
- **Ask the hard question.** The best reviews find the one assumption that could break the design.
- **Authors must answer every question** on their post before **7 Jan**. Defending your design is part of persuading.
- **Vote:** ⬆️ upvote the submissions you would actually build. Do not upvote your own group's post. The most-upvoted pitches open the 9 Jan review.

---

## 5 · Scoring

| Component | Weight | What earns marks |
|---|---|---|
| Part A + Part B work | 50 % | Build-off score (+1 per check, −1 per correction), completeness and correctness of the concept pack |
| Pitch | 25 % | Highlights backed by evidence, a fair comparison, honest weaknesses |
| Reviews you gave | 15 % | Specific, evidence-based, at least one hard question |
| Answers to reviews | 10 % | Every question answered, with data, or with a design change |

*References: ABU Robocon 2027 rulebook V1.1 and official field appendix. This phase uses CAD and simulation only. Formal procurement follows design review and faculty approval.*
