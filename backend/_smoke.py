"""Dev smoke test: prove ingest + grounded MCQ generation work on free Gemini.
Run from backend/:  .venv/bin/python _smoke.py
"""
import asyncio
import json

import cognee
import memory

PASCAL = (
    "Pascal's Law states that pressure applied to an enclosed fluid is transmitted "
    "undiminished to every portion of the fluid and the walls of the container. It is "
    "the working principle of the hydraulic press and hydraulic lift. For a hydraulic "
    "press, F2 = F1 * (A2 / A1), giving a mechanical advantage equal to the area ratio."
)
HEAT = (
    "Heat transfer occurs by three modes. Conduction is heat flow through solids without "
    "bulk motion, governed by Fourier's law Q = k*A*(dT/L). Convection is heat transfer "
    "through a moving fluid, governed by Newton's law of cooling Q = h*A*dT. Radiation is "
    "heat transfer by electromagnetic waves needing no medium, governed by the "
    "Stefan-Boltzmann law E = sigma * T^4 where sigma = 5.67e-8 W/m^2K^4."
)


async def main():
    await cognee.prune.prune_data()
    await cognee.prune.prune_system(metadata=True)

    print(">>> remember: Pascal's Law")
    await memory.ingest_syllabus_topic("Pascal's Law", PASCAL)
    print(">>> remember: Heat Transfer")
    await memory.ingest_syllabus_topic("Heat Transfer", HEAT)

    print(">>> generate_quiz: Heat Transfer (n=3)")
    quiz = await memory.generate_quiz("Heat Transfer", n=3)
    print(f"\n=== PARSED {len(quiz)} MCQs ===")
    print(json.dumps(quiz, indent=2)[:2000])


if __name__ == "__main__":
    asyncio.run(main())
