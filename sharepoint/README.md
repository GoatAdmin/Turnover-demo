# Put all three demos on one SharePoint page

This worked on the unit's test site on 23 Dec 2026.

## Steps

1. Open [all-demos-paste.txt](all-demos-paste.txt) and press **Copy raw file**.
2. Paste into Notepad. **File > Save as**, name it `all-demos-paste`. Notepad adds .txt.
3. Upload it to the site's **Documents**, not inside a folder.
4. Make a page with the **Modern Script Editor** web part and press **Edit markup**.
5. Open [one-paste.txt](one-paste.txt), press **Copy raw file**, and paste it in. Save.
6. Give the page a title and **Publish**. Refresh once.
7. For the home page: **Site contents > Site Pages**, the three dots beside the page, **Make homepage**.

To update the demos, replace the file in Documents. Limit who can edit that file, because the page runs whatever is in it.

## What can go wrong

| What you see | Fix |
| --- | --- |
| "Still editing? This message is normal" | Save and view the page. Code never runs while editing |
| It shows, then disappears | Too much code was pasted. Put the big file in Documents and paste only the small one |
| Message 2 | The file isn't in Documents, is in a folder, or has a different name |
| Message 4 | The file was cut off. Copy it again. The last line is `<!-- END OF FILE -->` |
| Home shows a 404 | Publish the page, then press **Make homepage** again. Do this after any rename too |
| No + to add a web part | It is a one-web-part page. Use **New > Page** for a normal one |
| The bottom is cut off | Change `950px` near the top of the file in Documents |
