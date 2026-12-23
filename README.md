# ADHD cleaning checklists by room and energy level

Twelve very short cleaning checklists: four rooms, three energy levels, three or four items each. Print them, paste them in your notes, or get one from the command line.

| Room | Checklist |
| --- | --- |
| Kitchen | [checklists/kitchen.md](checklists/kitchen.md) |
| Bathroom | [checklists/bathroom.md](checklists/bathroom.md) |
| Bedroom | [checklists/bedroom.md](checklists/bedroom.md) |
| Living room | [checklists/living-room.md](checklists/living-room.md) |

Prefer to click? The [ADHD cleaning checklist generator](https://www.do-pami.com/adhd-cleaning-checklist) uses the same lists, free and without an account.

## How to use them

1. **Pick the room** you are in, or the one that bothers you most.
2. **Pick the energy you have**, not the energy you wish you had.
3. **Read the first line only** and do it.
4. **Stop or go on.** One item is a full session.

If nothing on the list feels possible, go down one energy level.

## Why so short

A 20-item list asks you to rank, order and estimate everything before you move. With ADHD, that planning can cost more than the cleaning. Three or four items for one room leave almost nothing to decide, and the end is visible from the start.

## Data format

[checklists.json](checklists.json) is one object: room, then energy level, then an ordered list of tasks.

```json
{
  "kitchen": {
    "low": ["Put dishes into one place", "Wipe one visible counter", "Throw away obvious trash"]
  }
}
```

Rooms: `kitchen`, `bathroom`, `bedroom`, `living-room`. Levels: `low`, `medium`, `high`.

## Command line

```sh
python checklist.py kitchen low
python checklist.py --surprise low     # picks the room for you
python checklist.py bedroom low --one  # first item only
```

Python 3.9 or later, no dependencies.

## About

Made by the [Dopami](https://www.do-pami.com/) team, who build ADHD tools with a community of people with ADHD. Want another room, or a task that is easier to start? Open an issue.

Related: [How to clean with executive dysfunction](https://www.do-pami.com/how-to-clean-with-executive-dysfunction).
