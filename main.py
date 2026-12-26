"""Watch stall guest book: three days at the counter, written to /output/entry.txt."""

import os

ENTRY = """My uncle left me his watch stall for three days with a tin of batteries and one rule: don't lose the screws.

Monday, Mr. Han, a retired bus driver, brought in a fogged Seiko. As I loosened the clamp, a screw pinged off my tweezers and vanished. Two hours on my knees sifting dust turned up nothing.

Tuesday brought rain and a night-shift nurse needing a battery by seven. Mid-change, the tube popped and the breaker tripped. Holding my phone flat to the floor to trace the cord, I caught a pinhole glint by a baseboard nail—Mr. Han's screw. I finished her watch in the glow; she checked the seconds hand, nodded, and hurried out.

Wednesday, Mr. Han checked his dry, ticking Seiko against the wall clock, set it two minutes fast out of habit, and left two tangerines on the mat. At dusk, I pulled the shutter down. Behind the steel, twelve clocks ticked out of step. I locked up without checking when my uncle's train got in."""

OUTPUT_FILE = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
