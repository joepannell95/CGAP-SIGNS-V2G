# Specs photo rollout, part 2 (started Dec 31, 2026)

Goal (Joseph, Dec 31, 12:30 PM): add the per-sign specs photo to the older Amazon signs that lack it.
Amazon slot: PT02 = `other_product_image_locator_2[marketplace_id=ATVPDKIKX0DER]#1.media_location`.
The first rollout (another chat, Dec 17 to 18) did b000 to b026 and stopped at CGAP-V334696-812.
Checked Dec 31 through Amazon's image API: V334696 has PT02 live; V334697, V335705, V500001, X01001, Y003647, Y120000, Z011782, Z100000 do not.
The new photo format (1000 x 1000 PNG, 16 colours, drawn by gen27/render.py spec()) is live in PT02 on 8 of 8 A series listings checked.

## Batches
- `batches/bNNN.tsv` = sku, repo, path of the sign's main art. 9,900 signs each.
- b027 to b032: X series (CGAP-CAST `mega/`, highest `-rN` revision wins), 58,592 signs; b032 ends with the first 808 late V signs.
- b032 to b052: late V, V334697 to V609789 (195,162 signs; CGAP-SIGNS-V2C img2, V2D img, V2E img).
- b052 to b068: Y (160,165; V2D img3, V2F img3). b068 to b084: Z (157,931; V2F img4, V2G img4 which is the local clone /home/claude/cgap-signs-v2g).
- b085: W series, 4,956 signs with art (CGAP-CAST `signs/cgap-wNNNNN-812.jpg`).
- Total 576,806 signs in 59 batches. Not covered, no art on GitHub: N, I, C series and about 10,000 W signs.

## Make a batch (cloud workspace, no Chrome needed)
`cd /home/claude/sp2 && python3 -I make.py --budget=500 b033 b034 b035 b036 b037`
- About 2 minutes a batch. Skips batches that have a file in `done/`. Run it in the foreground with a 10 minute timeout, 4 or 5 batches a call.
- It fetches the art (blobless clones in /home/claude/art, one fetch per batch), draws the photos, commits them to /home/claude/sphost2 and pushes to branch `sp2` of CGAP-SIGNS-V2G, checks GitHub serves the last photo, then removes the working copies.
- Photo link: `https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/sp2/bNNN/cgap-x01001-812.png`. Sign list: `bNNN/skus.json`.
- Never run two make.py at once (they share the git repo).

## Send a batch to Amazon (needs Chrome on Joseph's computer, signed in to Seller Central)
In the Seller Central tab (https://sellercentral.amazon.com/listing/reports):
`eval(await (await fetch('https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/sp2/specsend.js',{cache:'no-store'})).text()); await window.__specReady`
then start, without awaiting: `window.__specAuto(['b027','b028',...]); 'started'`
and poll: `JSON.stringify(window.__specState())`
- One feed about every 70 seconds, named `Specs_V2_bNNN.txt`. Only signs that are Active in the Dec 31 All Listings Report go in. A batch already on Amazon's feed list is not sent twice.
- Results: `__feedlist(/Specs_V2_b/)` (name / batch id / state / counts) and `__psum(batchId)`. Watch for code 100238 (photo rejected). If it shows up, stop sending and tell Joseph.
- If the tab shows a sign-in page, stop. Joseph signs in himself.

## After Amazon finishes a feed
- Check 3 signs of the batch with `/imaging/manage-api/product/images-status?asin=ASIN&ou=1` (PT02 merchantImageIsLive true). ASINs: `window.__lite` rows are sku, asin, price, qty, status.
- Only then take the batch off GitHub, at least 6 hours after its feed finished:
  `cd /home/claude/sphost2 && git rm -r --cached --sparse -q b027 && sha=$(git commit-tree $(git write-tree) -m "specs photo hosting") && git update-ref refs/heads/sp2 $sha && git push -f origin sp2:refs/heads/sp2`
- Branch `a27` (A series art and store CSV files) must stay until the store import of all 20 files is done and Amazon has finished the A27 feeds.

## Log
- Dec 31, 12:59 PM CT: b027 made (9,900 signs, X01001 to X13300).
- Dec 31, 1:11 PM CT: b028 to b032 made (X done, first 808 late V). specsend.js, make.py and these notes pushed to branch sp2 (tools/).
- Dec 31, 1:23 to 1:57 PM CT (wake-up 1): b033 to b047 made (late V up to V542635). 21 of 59 batches on GitHub, 207,900 signs. Chrome not connected at 1:24 PM and 1:57 PM, so nothing sent to Amazon yet. Store import: 2,141 A27 products at 1:55 PM (about 29 a minute). Joseph said yes at 1:28 PM and the theme was published at 1:35 PM.
- Dec 31, 2:16 to 2:43 PM CT (wake-up 2): b048 to b062 made (late V done, Y up to Y102646). 36 of 59 batches on GitHub, 356,400 signs. Chrome not connected at 2:16 PM. Store import: 2,781 A27 products at 2:16 PM.
- Dec 31, 3:04 to 3:31 PM CT (wake-up 3): b063 to b077 made (Y done, Z up to Z090981). 51 of 59 batches on GitHub, 504,900 signs. Chrome not connected at 3:04 PM.
- Dec 31, 3:52 to 4:07 PM CT (wake-up 4): b078 to b085 made. ALL 59 BATCHES ARE ON GITHUB: 576,806 signs, 0 skipped, 8.5 GB of photos on branch sp2. Chrome not connected at 3:52 PM, so no feed has been sent. The 3:56 PM check of the A27 feeds could not be read for the same reason; it is folded into these wake-ups.
- To send everything once Chrome is back: `window.__specAuto(Array.from({length:59},(_,i)=>'b'+String(27+i).padStart(3,'0')))` (about 70 minutes, one feed every 70 seconds).
