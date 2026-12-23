# Turnover-demo
A web part for sharepoint linked to microsoft list and aircraft trackers to provide sufficient turnover through shifts.


## Status: demo only

The sentence above is the goal. This version is a one-page demo that is not linked to SharePoint or a Microsoft list yet. All aircraft, names and jobs are made up.

**Do not enter real data.** This is not an official system. Official records stay in their system of record.

- `index.html` is the whole app. It has no build step and loads nothing from other sites. Keep `pptxgen.bundle.js` beside it.
- What you type stays in your own browser. Nobody else sees it, and it is not sent anywhere.
- To put it online: Settings > Pages > Deploy from a branch > `main` > `/ (root)` > Save.
- `pptxgen.bundle.js` is PptxGenJS 4.0.1 (MIT licence, https://github.com/gitbrent/PptxGenJS). It makes the PowerPoint slide in the browser and only loads when someone clicks that button.
- `sharepoint/all-demos-paste.txt` puts all three demos on one SharePoint page. Steps are in [sharepoint/README.md](sharepoint/README.md).
