# Handoff: Jefferson Ford blog post (F-150 vs Ranger Super Duty)

Date: 25 November 2026. Read this alongside `Blog_Post_Research_Pipeline_Design.md` (the updated pipeline, which holds all the rules).

## Where things stand

| Stage | Status |
| --- | --- |
| 9. Topics and titles | Done. 20 Ford topics, then 20 F-150 topics. Client chose: **Ford F-150 vs Ranger Super Duty: Which Big Ford Fits?** |
| 10. Outline and draft | Done. About 1,900 words, in a Claude Doc |
| 11. Images | Done. 5 images from the dealer's own site, none in the FAQ |
| 12. Checks | Done, including the new internal linking and source link rules |
| 13. Exports | A4 PDF (10 pages, all 5 images) and a WebP zip delivered |

Nothing is waiting on me. Open items are under "Waiting on the client".

## The dealer

- **Jefferson Ford**, 58 Nepean Hwy, Mentone VIC 3194. https://www.jeffersonford.com.au/
- Phone (03) 9581 2525 (one number on the site for every department)
- Hours: Sales Mon to Sat 8:30 am to 5:30 pm; Service Mon to Fri 7:30 am to 5:00 pm; Parts Mon to Fri 7:30 am to 4:30 pm
- Licence: LMCT 5199 on most pages, but LMCT 10170 on the parts page (unconfirmed, see below)
- Site platform: Dealer Studio. Images on edge.dealerstudio.com.au, resized through res.cloudinary.com/total-dealer
- Stock pages (from https://www.jeffersonford.com.au/sitemap-search.xml):
  - /search/new-used-and-demo-cars (general listing)
  - /search/ford/f-150 (3 cars on 25 Nov 2026)
  - /search/ford/ranger-super-duty (5 cars on 25 Nov 2026)
- Other verified pages: /service, /book-test-drive, /pages/tyre-guarantee, /pages/guaranteed-future-value
- Outdated pages, don't use: /pages/ranger-super-duty, /pages/big-deal-on-f-150

## Where the work lives

- **Claude Doc** (master copy): https://claude.ai/artifact/MboxTzXs745i15hiSXJpU3
  - Tab "Blog post": the post
  - Tab "Approval sheet": SEO, keyword map, internal links, fan-out map, facts and sources with full URLs, left out and why, judgement calls, images, format register
  - The client deleted the date chip in the byline. Leave it deleted.
  - The Claude Docs connector is a claude.ai tool and may not be available in VS Code. If it isn't, ask the client to export the doc (Export menu: Word, PDF or Markdown) and work from that file.
- **Files delivered in chat**: `Ford-F-150-vs-Ranger-Super-Duty-Jefferson-Ford.pdf`, `jefferson-ford-f150-vs-ranger-super-duty-webp.zip` (5 WebP files, 1200 x 675, under 200 KB, in post order)

## The post

**SEO**
- Title (53 characters): Ford F-150 vs Ranger Super Duty: Which Big Ford Fits?
- Slug: /blog/f150-vs-ranger-super-duty
- Meta description (142 characters): F-150 vs Ranger Super Duty: both tow 4,500kg, but payload, size, fuel and licence rules differ. See which big Ford suits your work or touring.
- Main keyword: f150 vs ranger super duty
- Secondary keywords: difference between ranger and f150; ranger super duty payload; ranger super duty gvm; ranger super duty xlt

**Structure** (kept unique against the Southland Kia and Alan Mance Kia posts)
1. H1 and opening, with the link "compare them in stock"
2. Hero image (red F-150, plain crop)
3. On paper: where the two Fords line up (spec table with a "What it means for you" column), then the Super Duty creek image
4. Under load: what's left after hitching 4,500kg (weight budget table: 403kg, 254kg, 697kg), then the boat ramp image
5. On your licence: why the Super Duty's 4,500kg GVM matters
6. In the driveway: size, cabin and tub (F-150 Platinum interior image; H3s for F-150 grades and Ranger Super Duty grades; F-150 stock page link)
7. At the pump and the workshop (service link)
8. Five questions that settle it (numbered list)
9. Both are parked at Jefferson Ford in Mentone (Ranger Super Duty stock link, white F-150 image with a "Ford F-150" card, plain-text stock table)
10. F-150 or Super Duty: the short answers (6 FAQs, no images)
11. Jefferson Ford departments (Sales with the Book a test drive link; Service and Parts in plain text)
12. Checked sources (Ford Australia, Victorian Government, Jefferson Ford; every source linked)

**The 5 body links**, about 200 words or more apart:

| Anchor | Section | URL |
| --- | --- | --- |
| compare them in stock | Opening | https://www.jeffersonford.com.au/search/new-used-and-demo-cars |
| F-150 stock page | In the driveway | https://www.jeffersonford.com.au/search/ford/f-150 |
| service centre in Mentone | At the pump and the workshop | https://www.jeffersonford.com.au/service |
| Ranger Super Duty trucks | Stock section | https://www.jeffersonford.com.au/search/ford/ranger-super-duty |
| Book a test drive | Dealer details | https://www.jeffersonford.com.au/book-test-drive |

## Verified facts (all checked 25 November 2026)

**F-150** (Ford Australia MY2024 spec sheet)
- 3.5L twin-turbo V6, 298kW, 678Nm, 10-speed auto, 4,500kg braked towing, 70mm tow ball
- GVM 3,315kg SWB / 3,360kg LWB; GCM 7,365kg / 7,410kg
- Kerb weight SWB: XLT 2,462kg, Lariat 2,546kg, Platinum 2,611kg (LWB 2,482 / 2,566 / 2,636kg)
- Payload SWB 853 / 769 / 704kg; LWB 878 / 794 / 724kg
- Length 5,894mm SWB / 6,194mm LWB; width 2,030mm; height 1,995mm; tub floor 1,700mm / 2,000mm
- 136L tank, 12.5L/100km, 5 seats; XLT tyres 275/60R20
- Remanufactured locally to right-hand drive (Ford F-150 page FAQ)
- Ford offer: XLT Black Edition from $118,000 drive-away

**Ranger Super Duty Double Cab Pick-up** (Ford Australia 2027MY spec sheet)
- 154kW, 600Nm, 10-speed auto, full-time 4WD, locking diffs, 4,500kg towing
- GVM 4,500kg, GCM 8,000kg, kerb 2,803kg, payload 1,697kg (cab-chassis payload up to 1,982kg)
- Length 5,447mm, width 2,035mm, height 1,975mm, tub floor 1,453mm
- 130L tank, AdBlue, DPF, HVO compatible, 5 seats
- No official fuel consumption figure on the spec sheet, so none is given

**Weight budget at a 4,500kg tow** (calculated: GCM minus 4,500kg minus kerb weight)
- F-150 XLT SWB 403kg; F-150 Platinum SWB 254kg; Super Duty 697kg
- Ford's calculator assumes 10% tow ball weight

**Other**
- Warranty: 5 years / unlimited km, up to 7 years when serviced with Ford, for vehicles whose warranty starts on or after 1 September 2026
- Victoria: a car licence covers vehicles up to 4.5t GVM (Department of Transport and Planning)

**Jefferson Ford stock** (drive-away, listed 25 November 2026)
- F-150: JH57 $139,950; KZ7Q $164,000; J3T6 $155,000
- Ranger Super Duty: RP6R $89,990 (cab-chassis with tray); RP6P $93,500; W34K $98,000 (pick-up); VFNJ XLT demo $125,000 (pick-up); RN7Y $103,500

## Left out on purpose

Ford list prices (the price tool showed none for 3194), Super Duty fuel use, service intervals and prices, ANCAP, the RMA Mickleham conversion detail (media only), size against a standard Ranger. Chasing Cars and CarsGuide rank for the keyword, so they were reviewed but never cited.

## Waiting on the client

1. Dealer licence: LMCT 5199 or 10170?
2. Body styles of RP6P and RN7Y (pick-up or cab-chassis)
3. The real value of REVLINE_LINK_MIN_WORDS. About 200 words was used. If it's lower, more links can go back in (for example a parts page link).
4. Author name for the byline, if wanted

## Rules learned this session (already in the pipeline and the house rules skill)

- No false claims. Say "listed in stock on 25 November 2026", never "on the lot right now". Give offers and warranties with their conditions.
- Bold about 5 to 10 phrases of 1 to 3 words, at most one per section. Use H3s, not bold, for pseudo-headings.
- About 5 images, at most one per section, never back to back, never in the FAQ section. Plain hero image. Caption card text must be true of the photo.
- Internal links: absolute dealer-domain URLs only, checked live, model stock pages (never single-vehicle pages), spaced out, one link at most in clustered blocks, plain text when there's no suitable page.
- Sources: link every source, but never a competitor's URL.
- Never repeat the layout or design of earlier posts (Southland Kia: caravan towing, brake pads, EV charging; Alan Mance Kia: V2L, DPF, Seltos vs Corolla Cross, EV3 vs EV5; Jefferson Ford: this post).

## Format register line for this post

Opens on the shared 4,500kg towing figure; spec table with a "What it means for you" column; weight budget table; numbered five questions; plain-text stock table; 6 H3 FAQs; dealer departments as H3s; sources grouped by type with links; navy caption strip with a blue left edge (Inter); A4 PDF from the doc export.

## Image capture method that worked

- Source: the dealer's 1920px WebP gallery images on edge.dealerstudio.com.au
- Resize through the dealer's own Cloudinary: `https://res.cloudinary.com/total-dealer/image/fetch/c_fill,w_1200,h_675,f_jpg,q_95/c_crop,w_1200,h_675,g_north/<edge webp url>`. Without the c_crop step the page didn't load.
- Capture in Claude in Chrome with the window in front, using zoom (save to disk) after moving the mouse out of the frame
- Caption card: navy (11,31,58) strip 62px high, blue (64,152,240) 8px left edge, title in Inter SemiBold 26, "Jefferson Ford, Mentone" in Inter Medium 18
- Doc images JPEG (the PDF export drops WebP); web copies WebP under 200 KB
