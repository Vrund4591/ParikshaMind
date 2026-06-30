import asyncio

import memory


async def main():
    for topic in ["Circuit Protection", "Diodes"]:
        q = await memory.generate_quiz(topic, n=2)
        print(f"\n{topic}: {len(q)} MCQs")
        if q:
            print("  Q:", q[0]["question"])
            print("  options:", q[0]["options"])
            print("  answer idx:", q[0]["correct_index"])


if __name__ == "__main__":
    asyncio.run(main())
