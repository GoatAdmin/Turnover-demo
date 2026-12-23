# Put all three demos on one SharePoint page

`all-demos-paste.txt` holds the turnover log, the wheel and tire tracker and the D23 accountability demo. Everything in it is made up.

## Steps

1. Open [all-demos-paste.txt](all-demos-paste.txt) and press the **Copy raw file** button at the top right of the code.
2. On your SharePoint site: **New > Page > Blank**. Use a full-width section if offered.
3. Press **+** and add **Modern Script Editor**.
4. Open its code editor. Delete anything already in it, paste, and save the editor.
5. **Save as draft**, then look at the page outside edit mode. While you are editing, the demos never run. You only see a message saying so.
6. If all three demos open, **Publish**.

## If it doesn't work after saving

| What you see | What it means | What to do |
| --- | --- | --- |
| "Still editing? This message is normal" on the saved page | The code was saved, but the site won't run it | Ask the web part's owner or site admin. Don't try to get around the block |
| "Step 1 worked, step 2 did not" | Scripts run, but the main code didn't start | Check that the end of the pasted code is `</script>`. If it is, press F12, open Console, and send a picture of the first red error |
| "This demo could not start:" and a reason | One demo hit an error | Send a picture of the message |
| The demos show, then disappear | SharePoint redrew the page. Versions from before 11:15 on 23 Dec 2026 couldn't recover | Paste the newest version. If it still happens, close the page and open it again from Site Pages |
| Nothing at all | The code wasn't saved, or is too long for the page | Edit the page and check whether the code is still in the editor |
| Only the start of the code is there | The editor cut it off | Paste a smaller block |
| The bottom is cut off | The box is too short | Change `950px` near the top |

What people type stays in their own browser. Never enter real data.

## If the demos show, then disappear

Paste `what-happened-test.txt` in place of the demo code on a test page, save, view the page and wait 25 seconds. A box at the bottom right says what happened. `note-for-chatgpt.md` explains each result and compares the two versions.

## Smaller pastes, one demo each

`paste-3-d23.txt`, `paste-1-turnover.txt` and `paste-2-wheel-tire.txt` are about 50 KB each instead of 140 KB. Put each one in its own Modern Script Editor web part. All three can sit on the same page. Add one, save, refresh, check it, then add the next.

## All three demos from one small code (use this one)

1. Download `all-demos-paste.txt` and put it in the site's own **Documents** library, not inside a folder. Keep the name. If your computer won't download it, use Copy raw file, paste into Notepad, and save it with that name.
2. Paste `one-paste.txt` into the Modern Script Editor. Save, republish and refresh.

To update the demos later, replace the file in Documents. The page code stays the same. Anyone who can edit that file can change what the page runs, so limit who can edit it. If a numbered message shows, it says what to fix.

## Making it the home page

Give the page a title and publish it first. Then go to Site contents, Site Pages, the three dots beside the page, **Make homepage**. Do this again if the page is ever renamed. If Home shows a 404, the site is probably pointing at the page's old name.
