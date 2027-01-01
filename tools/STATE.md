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
- Dec 31, 5:10 PM CT (wake-up 5): Chrome not connected. Store still at 6,000 A27 products. Nothing new sent.
- Dec 31, 6:11 PM CT (wake-up 6): Chrome not connected. Store still at 6,000 A27 products. Nothing new sent. Check-ins while waiting are now at 7 AM, 10 AM, 1 PM, 4 PM, 7 PM and 10 PM CT.
- Dec 31, about 6:55 PM CT: the laptop came back (Joseph wrote "LAPTOP ON" at 7:05 PM CT). Both Chrome tabs were still open with their page state.
- Store import: the driver carried on by itself. File 1 marked done 6:55 PM, file 2 started 7:05 PM CT (6,272 A27 products at 7:14 PM). `window.__a27Raw` in the Shopify tab now points at commit b53cdaa46a45b7bfbf33ae5d99ffda681b247950 (files 06 and 07 there carry the Hammer Mill respelling; the driver file on branch a27 has the same SHA).
- Specs feeds: `__specAuto` for all 59 batches started 7:06 PM CT, one feed every 73 seconds, so the last goes out about 8:16 PM CT. b027 is Amazon batch 60343020819 (9,808 rows), IN_PROGRESS at 7:07 PM. Expect about 50 minutes of Amazon time per feed (about 2 days for all).
- A27 results (all 15 files finished): 117,290 processed, 25,676 live at once, 91,465 in the 48 hour review (100521), 0 with 8571, 0 with 100238. 149 not created: code 5561 "generic_keyword contains Trademarked terms [HAMMERMILL]" plus 13013 (65 in file 005, Hammermill Deck; 84 in file 006, Hammermill Feeder).
- Hammer mill fix (built 7:20 PM CT, NOT uploaded yet): signs respelled "Hammer Mill", new art with `-r2` in the name (s005, s006 on branch a27; the old 298 files removed), fix feeds `feeds/A27_fix_HammerMill_s005_65_Amazon.xlsm` and `feeds/A27_fix_HammerMill_s006_84_Amazon.xlsm` on branch a27. Upload them only after the specs run has ended (Amazon allows 5 uploads per 5 minutes), in the Seller Central tab:
  `for (const name of ['A27_fix_HammerMill_s005_65_Amazon.xlsm','A27_fix_HammerMill_s006_84_Amazon.xlsm']) { const b=await __ghBlob('feeds/'+name); const x=await __introBin(name,b); /* x.j.rowCount must be 65 and 84, and no alerts */ const s=await __submit(x.j,name,x.size,x.tok); }`
  If the page was reloaded, `__ghBlob` and `__introBin` are gone (they are not in helpers.js). Define them again:
  `window.__ghBlob = async (path) => { const r = await fetch('https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/'+path,{cache:'no-store'}); if(!r.ok) throw new Error('gh '+r.status); return await r.blob(); };`
  `window.__introBin = async (name, blob) => { const tok=(await (await fetch('/listing/retrieveCSRF?tab=upload')).json()).token; const fd=new FormData(); fd.append('selectedGCRID','A3D2ZKB3F1Z4UU'); fd.append('feed', new File([blob], name, {type:'application/vnd.ms-excel.sheet.macroEnabled.12'})); fd.append('submitType','upload'); const r=await fetch('/listing/introspect-feed?experience=upload',{method:'POST',body:fd,headers:{'anti-csrftoken-a2z':tok}}); const j=await r.json(); return {j,tok,size:blob.size,st:r.status}; };`
- Close_Temporary_Signs_25.txt (60340020818): 25 processed, 1 clean, 24 with 100238 (the old shared specs photo on those listings, not the quantity). Quantity read back as 0 on X03584, X14484, X21113, X29287 and X21110.
- Feed results by batch id: `window.__sumOne(id)` in the Seller Central tab gives processed / ok / ok with errors / failed / warnings and the error codes with counts (it reads sheet2 of the processing summary through `__procsum`). A27 batch ids step by 1,000,000: 60325020818, 60326020818, ... 60339020818.
- Dec 31, 7:25 PM CT: CHANGE OF PLAN FOR b085 (W series). Checked through the image API: the W, N, I and C series already show 6 of 6 photos live (main, size graphic, a per-sign mounting photo in PT02, a per-sign durability photo in PT03, Made in USA badge, brand banner). Sending b085 would have replaced their mounting photo, so b085 is HELD: `window.__specRes.b085` is marked sent with a note, and it must never be uploaded. The rollout is 58 feeds, b027 to b084, 571,850 signs (X, late V, Y, Z). Do not pass b085 to `__specAuto` again; use `Array.from({length:58},(_,i)=>'b'+String(27+i).padStart(3,'0'))`. The b085 folder can come off GitHub any time.
- Dec 31, 7:30 PM CT: ISO symbol signs (65 listings, `CGAP-ISO-W002-812` and so on) show only 2 live photos on Amazon (main and one more; their shared PT02 is not live). Their mounting and durability photos are on GitHub (CGAP-CAST main, `iso-signs/SKU-mnt2.jpg` and `SKU-durability.jpg`). TO SEND after the specs run has ended, with the Hammer Mill files (70 seconds apart), in the Seller Central tab:
  `const ISO='https://raw.githubusercontent.com/joepannell95/CGAP-CAST/main/iso-signs/', D='https://d92ap0lo8fr10.cloudfront.net/DescriptionImages/A3D2ZKB3F1Z4UU/', SIZE=D+'c8e758e7-1659-4d82-aaba-3d658b944d20', BADGE=D+'dc317ed0-cd24-48d5-b768-bfcd00ba303b', BANNER=D+'01f38284-619b-4ee3-9a83-30f2ef47e8fa';`
  `const skus=[...window.__skuSet.keys()].filter(k=>/^CGAP-ISO-[A-Z]\d+-812$/.test(k)&&window.__skuSet.get(k)==='Active'); const ok=[]; for (const s of skus){ const a=await fetch(ISO+s+'-mnt2.jpg',{method:'HEAD'}), b=await fetch(ISO+s+'-durability.jpg',{method:'HEAD'}); if(a.ok&&b.ok) ok.push(s); }`
  `const col=n=>['Other Image URL','other_product_image_locator_'+n+'[marketplace_id=ATVPDKIKX0DER]#1.media_location']; const rows=ok.map(s=>[s,'SIGNAGE','partial_update',SIZE,ISO+s+'-mnt2.jpg',ISO+s+'-durability.jpg',BADGE,BANNER]); const text=window.__mkfeed(await window.__hdrJ(),[1,2,3,4,5].map(col),rows); const r=await window.__upload('ISO_Photos_'+ok.length+'.txt',text);`
  Expect 65 rows. Afterwards check 3 ISO listings with images-status: 6 of 6 live.
- Dec 31, 7:25 PM CT: Google Search Console read (160K pages indexed, 181 clicks in 28 days). Numbers are in the project doc.
