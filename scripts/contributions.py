"""Reads the GitHub GraphQL contribution calendar on stdin, writes an animated SVG to stdout."""
import json
import sys

COLORS = {
    "NONE": "#17414b",
    "FIRST_QUARTILE": "#6e4640",
    "SECOND_QUARTILE": "#a3533f",
    "THIRD_QUARTILE": "#d25f45",
    "FOURTH_QUARTILE": "#ff6b4a",
}
PITCH = 21

calendar = json.load(sys.stdin)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
weeks = calendar["weeks"]
total = calendar["totalContributions"]
assert weeks and sum(d["contributionCount"] for w in weeks for d in w["contributionDays"]) == total

label = f"{total:,} contribution{'' if total == 1 else 's'} in the last year"
left = (1200 - len(weeks) * PITCH + 4) // 2
columns = []
for i, week in enumerate(weeks):
    cells = "".join(
        f'<rect x="{left + i * PITCH}" y="{88 + d["weekday"] * PITCH}" width="17" height="17" rx="4" fill="{COLORS[d["contributionLevel"]]}"/>'
        for d in week["contributionDays"]
    )
    columns.append(f'<g class="w" style="animation-delay:{i * 0.05:.2f}s">{cells}</g>')

print(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 264" role="img" aria-labelledby="t">
<title id="t">{label}</title>
<style>
.w{{animation:wave 9s ease-in-out infinite}}
@keyframes wave{{4%{{opacity:.1;transform:translateY(14px)}}10%{{opacity:1;transform:none}}}}
@media (prefers-reduced-motion:reduce){{.w{{animation:none}}}}
</style>
<rect width="1200" height="264" rx="20" fill="#0d2b33"/>
<text x="{left}" y="56" fill="#e6f1ef" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="28" font-weight="600">{label}</text>
{chr(10).join(columns)}
</svg>''')
