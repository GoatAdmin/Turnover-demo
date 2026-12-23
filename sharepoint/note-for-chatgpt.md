# Note for ChatGPT: where the SharePoint demo problem stands

Paste this into the chat. Made-up data only.

**Problem:** the demo block is pasted into the Modern Script Editor web part. After the page is saved it shows for about a second, then disappears. The cause on the real site is not proven yet.

**Known**
- Scripts run on the site. A small test script ran, and at 11:11 on 23 Dec 2026 the block itself loaded before it disappeared.
- In edit mode the web part only previews the HTML. Scripts don't run there.
- The public web part source sets `domElement.innerHTML` to the pasted code, then runs each plain script.

**Two versions, tested in Chrome on a page that copies the web part, not on the real site**

| What the page does to the web part | `Chat GPT Code` | `all-demos-paste.txt` |
| --- | --- | --- |
| Runs the code again | Recovers | Recovers |
| Moves it | Recovers | Recovers |
| Swaps in a copy, in the first 15 seconds | Recovers | Recovers |
| Swaps in a copy, after 15 seconds | Stays blank | Recovers |
| Empties it completely | Stays blank | Recovers |

The difference: `Chat GPT Code` stops checking after 15 seconds and never rebuilds a removed web part. Its `srcdoc` frame is the stronger idea when the page is only moved, because the browser reloads it.

**Next step:** don't change either block yet. Paste `what-happened-test.txt` first and use its RESULT line.

| Result | Meaning | Look at |
| --- | --- | --- |
| A | Everything in the web part was removed | What on the page empties it. Ask the site admin before forcing it back |
| B | It is there but hidden | Page section, web part height, audience settings |
| C | The original text was put back without running the code | Keep checking and rebuild |
| D or E | Frames were emptied | Use a `srcdoc` frame and keep checking |
| F | The srcdoc frame is blocked | Use a written frame |
| G | It was redrawn and recovered | Either block should work. Retest it |
| H | Nothing was removed | The big block itself: its size, a cut-off paste, or a Console error |

**Update, 12:28 on 23 Dec 2026: the result was H on the real site**
- The page reloaded 0.7 seconds after the first run. After the reload the small test (5 KB) ran and stayed for the full 25 seconds. Nothing was moved, emptied or blocked, and both kinds of frame worked.
- So the block that vanished probably ran once from the browser's memory, then the page reloaded from the saved copy and the demos didn't come back.
- Best guess, not proven: the 140 KB paste isn't saved whole. A code fault that only shows after the reload is still possible.
- Next: paste `paste-3-d23.txt` (45 KB) alone. If it stays after a refresh, add the other two in their own web parts.

**Update, 12:33 on 23 Dec 2026:** the 45 KB D23 paste stayed on the real site, so the 140 KB paste being too long is now the likely cause. This page has no + for a second web part. `one-paste.txt` (2 KB) now loads `all-demos-paste.txt` from the site's own Documents library. Not yet tried on the real site.
