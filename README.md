# Pooya Sanat Maham · Visual identity

[![Example checks](https://github.com/Diyanjrvs/psm-brand-identity/actions/workflows/checks.yml/badge.svg)](https://github.com/Diyanjrvs/psm-brand-identity/actions/workflows/checks.yml) · [Run locally](#run-locally) · [Changes](CHANGELOG.md) · [Contributing](CONTRIBUTING.md)

**[Explore the monogram ↗](https://diyanjrvs.github.io/duora-studio/#identity)** · [ساختار لوگو](https://diyanjrvs.github.io/duora-studio/#identity) · [Project board](https://github.com/users/Diyanjrvs/projects/1) · [Implementation notes](https://github.com/Diyanjrvs/psm-brand-identity/issues/1) · [Diyan Manouchehri](https://github.com/Diyanjrvs)

[![Official Pooya Sanat Maham monogram and project cover](./cover.png)](https://duoradesign.com/work/pooya-sanat-maham/)

**Logo design and art direction by Diyan Manouchehri** · DUORA  
[Explore the five-stage presentation](https://duoradesign.com/work/pooya-sanat-maham/) · [See the website application](https://psm-industries.com/)

## My role · Diyan Manouchehri

<a href="https://github.com/topics/svg"><img src="https://raw.githubusercontent.com/github/explore/main/topics/svg/svg.png" width="32" height="32" alt="svg" title="svg"></a> &nbsp; <a href="https://github.com/topics/html"><img src="https://raw.githubusercontent.com/github/explore/main/topics/html/html.png" width="32" height="32" alt="html" title="html"></a> &nbsp; <a href="https://github.com/topics/css"><img src="https://raw.githubusercontent.com/github/explore/main/topics/css/css.png" width="32" height="32" alt="css" title="css"></a> &nbsp; <a href="https://github.com/topics/javascript"><img src="https://raw.githubusercontent.com/github/explore/main/topics/javascript/javascript.png" width="32" height="32" alt="javascript" title="javascript"></a> &nbsp; <a href="https://github.com/topics/python"><img src="https://raw.githubusercontent.com/github/explore/main/topics/python/python.png" width="32" height="32" alt="python" title="python"></a>

I designed the PSM logo, chose the relationship between the letterforms and directed its presentation on the manufacturing website. I used the same mark at header scale and in the larger brand story.

| Area | My contribution |
| --- | --- |
| Logo & brand identity | Developed the P and M monogram, adjusted proportions and reviewed negative space and silhouette. |
| SVG | Used the original outline to explain the five contours and the relationship between the strokes. |
| HTML, CSS & JavaScript | Presented the design in five interactive stages on DUORA, with keyboard selection, reading progress and reduced-motion handling. |
| Python | Added a separate verification script to check the SVG paths and bounds. Python verifies the geometry. The artwork comes from the original design. |

<p dir="rtl">طراحی نشان، تناسب حروف، فضای منفی و کاربرد لوگو در سایت کار من بود. برای نمایش روند طراحی، یک روایت تعاملی پنج‌مرحله‌ای آماده کردم و هندسه فایل اصلی را با پایتون بررسی کردم.</p>

## From letterforms to a structural mark

I designed the mark around the P and M. The shared upright lets the letters read as one object. Angled edges suggest folded metal, while the open spaces keep the letters distinct in a single color.

| Stage | Design question |
| --- | --- |
| Concept | Which strokes can the two letters share? |
| Construction | How can the diagonals follow a common angle? |
| Proportion | Where does the M need more open space? |
| Refinement | Does the silhouette still hold without a metal texture? |
| Application | Can the same mark work in a website header and a large presentation? |

The interactive case study reconstructs the design process around the final mark. The early stages are explanatory illustrations.

## Construction detail

<img src="outline.svg" width="220" alt="Contour of the PSM monogram from the studio presentation">

[Related website project](https://github.com/Diyanjrvs/pooya-sanat-maham) · [DUORA](https://duoradesign.com/)

## Reading the construction

The five paths in [outline.svg](outline.svg) are the contours used for the presentation. The large upper path draws the bowl of the P. The smaller diagonal and right upright define the M. The gap between those pieces keeps its counter open. The [cover](cover.png) shows the finished mark in context.

| Review | What to look for |
| --- | --- |
| At header size | Are the diagonals still separate from the vertical strokes? |
| At presentation size | Do the sloping edges line up without uneven gaps? |
| In one color | Can the P and M be distinguished without highlights? |

The contour is a construction reference. For final applications, use the approved logo artwork and preserve its proportions.

### Inspect the source

Run `python3 inspect.py` from the repository. The [inspection script](inspect.py) checks five closed paths and 44 vertices inside the original 498 × 533 viewBox. In file order, the paths must have **11, 4, 4, 6 and 19 vertices**. Moving a vertex from one path to another still totals 44, but fails the per-path check. If a check fails after an SVG export, compare the reported path with the corresponding `d` attribute in [outline.svg](outline.svg). The script checks bounds and counts. A point can move within those bounds without triggering an error, so review the silhouette visually.

<p dir="rtl">لوگوی پویا صنعت مهام را با ترکیب هندسی حروف P و M طراحی کردم. در این پروژه نشان می‌دهم که زاویه‌ها و فضای خالی بین خطوط چطور به خوانایی نشان در ابعاد مختلف کمک می‌کنند.</p>

## Run locally

From a clean checkout, use Python 3.10+. The commands use the standard libraries and sample inputs.

```sh
python3 inspect.py
```

**Manual check** · Inspect the five paths at small and large sizes. Confirm the gaps between strokes stay open. The Python check verifies coordinate bounds, while the visual check covers legibility.
