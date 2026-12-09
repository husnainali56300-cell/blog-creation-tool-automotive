# Dealer blog posts

Read `PIPELINE.md` before any blog work; it is the master process. `HANDOFF-jefferson-ford-f150.md` covers the F-150 post. The user's later instructions below override both, and the pipeline overrides the writing skills.

## Always

- Every time the user asks for a blog, first re-read this file, `PIPELINE.md` and the three skills in `rules/` from disk, even if they were read earlier in the session. Then check the post register. Only then start, and say in one line that they were read.
- Work to the pipeline and every rule here, on every post. Before handing over, run the Stage 12 checks and report anything that fails or was skipped.
- Save everything in this project folder, never only in chat or the scratchpad. Each post gets its own folder with `blog-post.md`, `approval-sheet.md`, `webp/`, `jpeg/` and the zip. Topics, outlines and sources go in `research/`, scripts in `scripts/`, and copies of the writing skills in `rules/`.
- The Claude Doc stays the master copy. After any change there, export it again to the post's folder.
- After each post or new instruction, update this file: rules, post register and open questions.

## User's instructions

- Australia and the Australian automotive industry only. Never mention New Zealand or another country. Australian English and everyday Australian vocabulary throughout (bicarb soda, rear demister, gearbox, rego, earth not ground, owner's manual).
- Length: 1,300 to 2,000 words for every post. Count before handing over.
- Promote the dealership a little, using only facts from its own website.
- Never use or repeat the formatting and design of an earlier post. Follow the design mix below.
- Bold the important words: about 10 phrases of 1 to 3 words per post, never whole sentences. Bold the inventory page links too.
- Add internal links to inventory pages: the model's stock page, never a single vehicle, about 200 words apart, each checked live.
- Images: about 5 from the dealer's website, matched to their section, at most one per section, never back to back, none in the FAQ. Plain hero. Other images may have a truthful label. Never alter a vehicle and never use AI-generated vehicles. WebP 1200 x 675 under 200 KB, with descriptive file names and accurate alt text.
- **Real facts only (user's rule, 25 November 2026; must never be broken).** Every price, fact, claim, figure and offer must be real and taken from the dealership's own website or the manufacturer's Australian website. Nothing false, made up, estimated or from memory. Safety ratings come from ANCAP only (existing rule; the user is being asked whether this stays).
  - Prices: quote them exactly as published, with the basis (drive-away), the date and all the main conditions. Never publish a calculated price, price gap, saving or combined offer. Never set a stock car against an offer price as like for like, or imply that offers stack.
  - Other figures: a simple subtraction of two published figures from like-for-like rows is allowed if listed on the approval sheet. No worked examples on assumed distances, no comparisons where the two sources define the figure differently.
  - No comfort, feel or benefit claims without a source. Anything unsupported is left out and listed on the approval sheet.
  - **Facts are checked before writing, never after (user's rule, 25 November 2026).** Order for every post: (1) list every fact the post needs in `research/<dealer>/facts-<post>.json`, each with its source page and the exact source wording; (2) run `python scripts/verify_facts.py <facts.json> --fetch`, which downloads every source fresh and must show 0 problems; (3) sort out conflicts between sources and drop anything that fails; (4) only then write, using the passed facts only. Each fact's check must be specific enough to fail on a wrong figure.
  - After any rewrite, run it again with `--post` (it also flags the numbers in numbered headings, which is harmless) (no number may be without a verified fact), then have a separate checker match each sentence to the verified claims. Never hand over a version that hasn't passed. Never offer to check it later.
  - Before handing over: re-open every price page live, match each figure to its page, and have a separate checker compare every claim with its source. Recheck prices on the day of publishing.
- **Query fan-out on every post (user's rule, 25 November 2026).** Do it twice: a quick pass before offering topics, and a full pass before the outline.
  1. Run `python scripts/fan_out.py "<main keyword>" "<shorter rephrasing>"` and save the output in `research/<dealer>/fan-out/`. Add People Also Ask and related searches only if they can be read without getting around a robot check.
  2. Sort the sub-questions into the types: rephrasing, question, attribute, hidden buyer situation, freshness, adjacent comparison, local and buying. Merge ones that mean the same. Mark each 'seen' (autocomplete) or 'inferred' (our own). Google doesn't publish its fan-out queries, so never call the list complete or exact.
  3. Drop rival brands, other countries and sub-questions that belong to another post or dealer page ('link only').
  4. Check each one for a dealer or manufacturer source before the outline. No source means it isn't answered: list it on the approval sheet. Fan-out never overrides the real-facts rule. Sourced answers go into the facts file.
  5. Give every kept sub-question exactly one home: a section, a table row, an FAQ or a link. The headings come from the fan-out, so the structure is new for each post; don't write one heading per query.
  6. Answer each one in the first sentence or two of its home, in a passage that makes sense alone (name the model, not 'it').
  7. Put the fan-out map (sub-question, type, seen or inferred, home, source) in the outline and on the approval sheet. Before handing over, check every row against the finished post.
- **All information comes from the dealership's website (user's rule, 26 November 2026).** On this post it was absolute: nothing from the manufacturer's site or its PDFs. Ask the user before using any other source. Where a PDF the dealer links would contradict or limit the dealer's page, don't state the dealer's claim more strongly than the page does, turn the warning into a question for the reader, and tell the user in the approval sheet.
- **Manufacturer's offers first (user, 9 December 2026; a separate rule, overrides 'dealer website only' for offers).** Before using any offer in a topic or post, check the manufacturer's Australian offers pages first: which offers are current, which are new, what each covers, its conditions and when it ends (from its terms). Then check the dealer's offer pages against them. Record both, with any difference (price, end date, model, conditions), on the approval sheet. An offer the manufacturer no longer shows isn't used.
- No competitors in the post or the sources. Motoring clubs that sell the same product (RACV, NRMA and RACQ for batteries) count as competitors.
- **Positive brand view (client feedback, 9 December 2026).** Think like the manufacturer: the dealership fears anything that would upset it. Every post shows the brand, its cars and the dealership in a positive light.
  - Topics come from the manufacturer's side: launches and updates, ANCAP ratings, features and technology, warranty, servicing and roadside programs, comparisons between the brand's own models or grades, and getting the most from the car.
  - No titles, headings or openings built on a problem ('keeps going flat', 'not working', 'stuck', 'void', 'recall', 'warning light'). The client named 'my battery is running flat' as the kind of post that's not good. Problem searches are reframed as care and ownership topics; recall and fault topics are dropped.
  - True limits and conditions stay (the real-facts rule and consumer law need them), but inside the post, never in the title or opening, and each one ends in the practical step or the dealer's help.
  - Test before offering a topic and before handing over: would the manufacturer be happy to see this on a franchised dealer's site?
- **Vectors in every post (client, 9 December 2026).** The client liked the vector in the roadside post ('which clock' diagram) and wants vectors in future posts, but they must be very relevant. Each post gets one vector that shows the post's main question better than words can, built only from verified facts. Never draw cars, people or scenes. Put the vector idea in the outline for approval. If nothing in a post is genuinely better as a diagram, tell the user instead of forcing one. Save the SVG in the post's `vector/` folder and use a PNG copy in the Claude Doc. A vector doesn't count as one of the photos.
- **Booran techniques, adopted (user, 9 December 2026).** The client pointed to booran.com.au/blog as a good competitor blog that scores 50% or less on an AI detector. Study: `research/booran/analysis.md`. Adopt only what helps us; never copy their typos, grammar slips, contradictions, unsourced figures, hype, rival brands, overseas sources, repeated templates or missing sources list. Never cite, link, name or copy Booran's wording, headings or layouts.
  - **Dealer voice.** Write as the dealership: 'we', 'our service team', 'our advice', 'ask us'. Aim for roughly 5 to 15 uses of we, our or us per 1,000 words. 'We' only offers help, advice or published facts; it never claims tests, workshop observations or customer stories nobody supplied.
  - **Natural rhythm.** Average sentence about 18 to 22 words with a real mix: some short sentences, and about one in ten to one in five running past 30 words where an explanation needs it. Vary paragraph length too. Plain English still comes first.
  - **Negatives end in help.** Each true limit is followed by the practical step or the dealer's offer to help ('bring your phone on the test drive', 'ask our service team to confirm your plan').
  - **Local detail.** Tie advice to real Melbourne and Victorian roads, places and conditions near the dealer, only where accurate and relevant.
  - **One confident dealer line.** One or two lines promoting the dealership, using only facts from its own website.
  - **Authority signals.** A 'Last checked [date]' line with the sources. A named author or reviewer only when the client supplies a real person (ask for one; never invent one).
  - **Positive post types.** Prefer manufacturer-side angles: new model or update news, ANCAP rating explainers, warranty and servicing program explainers, rankings within the brand's own range ('Hyundai SUVs ranked by boot space'), owner benefits.
  - **Clusters.** Plan related posts that link to each other through the dealer's own live blog pages, within the usual link spacing.
  - Check: run `python scripts/style_stats.py <blog-post.md>` on every draft and report sentence average, long-sentence share and we/our rate on the approval sheet. AI-detector scores aren't promised; detectors disagree with each other.
- Topics and titles first. Show an outline and wait for approval before drafting, unless told to write.

## Design mix (always follow, agreed 25 November 2026)

Mix and match so no post looks like it came from the same template. For each post pick one option from most rows, at random but suited to the topic (a jump-start guide needs steps, a comparison needs a table). Use extras only where they help.

| Part | Options to rotate |
| --- | --- |
| Opening | Straight answer, short scenario, key number, quick Q&A, what's new (scenarios are never invented customer stories; 'common mistake' and 'myth to bust' retired on 9 December 2026 under the positive brand view) |
| Summary | Key takeaways, at a glance, quick verdict, 'in short' line, none |
| Main structure | Step by step, time order, comparison, buyer types, myth vs fact, cost breakdown, numbered list, checklist |
| Headings | Questions, statements, numbered, by situation, short labels |
| Tables | None to three: spec, cost, symptom, schedule, yes/no |
| Extras | Pros and cons, tip box, worked example, decision list, jargon explained ('warning box' retired on 9 December 2026) |
| FAQ | New heading each time, with H3 questions, a Q and A list or a table |
| Ending | Verdict, next step, checklist, 'which one are you?' |
| Dealer details | Table, contact card, short paragraph, by department |
| Image labels | New shape, colour, font and position, or no labels |

- Key takeaways: about one post in three, 3 to 5 specific facts, not a recap. This overrides the skill that bans them.
- No repeats, across all dealers: check the post register first. The overall combination must be new, and the opening, main structure, summary and label design can't match any of the last three posts.
- Vectors: one in every post, very relevant (see 'Vectors in every post' above; first asked for on 26 November 2026). Timeline, flow or table-like diagram from verified facts only. The PDF export drops SVG, hence the PNG copy in the doc.
- Put a one-line 'Design mix' at the top of every outline so the user can swap parts before drafting.
- After each post, record its full mix in the register.
- Compare the section order, not only the parts, before drafting (user feedback, 25 November 2026: the first Santa Fe vs Palisade draft was 'very similar' to the F-150 post). Put the new outline beside the headings, tables and lists of every post in the register. A comparison may not run size table, towing, fuel, decision list, dealer stock, FAQ, departments, sources again, and no table may reuse another post's columns. The body must follow the structure option the user approved, such as buyer types as the main sections. Check titles too: avoid repeating another post's ending.
- Reverted by the user (26 November 2026), don't reuse unasked: the roadside colour-panel layout (coloured call/check/stay strip, card grid, green and orange ledger table, photos inside tables, tick-box glovebox checklist). Reason not given yet. The user still finds the roadside post's layout too similar to earlier posts. Agree an outline of any new layout with the user before building it.
- Rejected by the user, don't use again: the true-or-false quiz list with a coloured True/False answer table (25 November 2026).
- Design the whole page shape fresh each time (user asked on 25 November 2026 why every post looks alike). Record the shape in the register, and show the new shape beside the earlier ones in the outline. The FAQ, dealer details and sources must exist but their order isn't fixed. Use the doc's own variety: coloured cells, panels, charts from sourced figures, hero position.
- The user removed the date line under the title of the Santa Fe vs Palisade post (25 November 2026). Don't put it back; ask before adding one to the next post.
- Keep callout boxes short (about a third of a page), because the PDF export can't split a box across pages and leaves a blank gap. For PDFs, save the export as a doc file, download it and render every page.
- The user adds a blank line before and after each image in the Claude Doc. Do the same.
- Never mixed out: bold phrases, inventory links, image rules, FAQ, dealer details, linked sources, some dealership promotion, Australian wording, no competitors.

## Choices where the skills conflict

Follow the pipeline: about 5 images, about 10 bold phrases, FAQ always with 5 to 8 answers, no rival brands, skip photos under about 900px, PDF only when asked, no em dashes. Put JPEGs in the doc, with WebP copies in a zip. Put the post and the approval sheet in separate tabs of one Claude Doc.

## What works on this PC

- Dealer pages, sitemaps and images, and Google autocomplete (gl=au, hl=en-AU), fetch directly.
- hyundai.com/au pages, the MY26 Tucson spec sheet PDF and ancap.com.au open directly. Hyundai's Australian owner's manual site (ownersmanual.hyundai.com, en_AU) opens but loads by script; its text has not been read yet.
- accc.gov.au refuses automated fetching (403). Don't work around it, and leave out claims that need it.
- ford.com.au refuses automated fetching (403). Don't work around it. Ford's manuals on fordservicecontent.com open; use only the Australian edition.
- Images can be cropped and labelled with Python (Pillow) and exported as WebP under 200 KB.
- traralgonmazda.com.au and mazda.com.au open directly; Dealer Studio offer prices and end dates sit in page scripts (use `"raw"` sources in the facts file). Vector SVGs render to PNG with Playwright's Chromium headless (`chrome.exe --headless --screenshot`); crop and label script: `scripts/mazda6e_images.py`.

## Posts so far (check before proposing topics or layouts)

| Dealer | Post | Layout used |
| --- | --- | --- |
| Alan Mance Kia | V2L, DPF, Seltos vs Corolla Cross, EV3 vs EV5 | Not supplied |
| Southland Kia | Caravan towing, brake pads, EV charging | Not supplied |
| Jefferson Ford | F-150 vs Ranger Super Duty, https://claude.ai/artifact/MboxTzXs745i15hiSXJpU3 | Spec table, weight budget table, arrow verdict list, navy strip card |
| Jefferson Ford | Ford Ranger Battery Keeps Going Flat: What to Check First, https://claude.ai/artifact/Vp6mmieCTprAadKcG2dgBy | Opening: straight answer. Summary: none. Structure: time order. Headings: mostly statements, by time. Tables: storage schedule, symptom. Extras: jump-start steps, checklists. FAQ: H3 questions, 'Quick answers before you call'. Ending: next step. Dealer details: table. Label: white rounded box, top left, Bahnschrift |
| Jefferson Hyundai | Hyundai Santa Fe vs Palisade: Pick by Your Family (first titled 'Which Family SUV Fits?'), https://claude.ai/artifact/KEQxehWHHzh1yK48XGmgUx | Page shape: short answer, hero, chapter on each car, load-it checks, size chart, price and dealer panel, switch sides, FAQ table, source table. Opening: common mistake (seat count isn't the whole answer). Summary: none. Structure: one chapter per car. Headings: short labels with H3s. Tables: FAQ, sources. Extras: size bar chart from sourced figures, price and dealer panel. FAQ: two-column table, 'Still wondering?'. Ending: when to switch sides. Dealer details: inside the panel. Label: charcoal tab hanging from the top right, Georgia |
| Jefferson Hyundai | Buying a Used Hyundai: 5 Warranty Checks to Make First, https://claude.ai/artifact/LYR7M1wcFEGNpMgpZKGGCN | Page shape: key number opening, hero, key takeaways, five numbered checks each built differently, Hyundai Promise section, Q and A list, dealer paragraph, numbered sources (the user removed the 'Copy this message to the seller' ending on 26 November 2026: don't restore it or reuse that ending unasked). Opening: key number. Summary: key takeaways. Structure: checklist. Headings: numbered questions. Tables: one, cover limits. Extras: short warning quote box, jargon explained. FAQ: Q and A list in italics, 'Before you sign'. Ending: Q and A. Dealer details: paragraph. Labels: none (4 plain images) |
| Jefferson Hyundai | Stuck on the Roadside? Check Whether You're Still Covered, https://claude.ai/artifact/Jua9Pr6zcCXodn7o338vW6 | Page shape: hero, quick Q and A, 'in short' line, 'Which clock' section with vector diagram, breakdowns by situation, values table, 'Read these' bullets, service section, H3 FAQ 'Five quick answers', next step, contact table, grouped sources. Opening: Q. and A. lines. Summary: in short. Structure: by situation. Headings: by situation. FAQ: H3, 'Five quick answers'. Ending: next step. Dealer details: two-column contact table. Labels: outlined pill, lower right, Segoe UI (2 of 4 photos) |
| Traralgon Mazda | Mazda 6e vs CX-6e: Electric Hatch or Electric SUV? (9 December 2026), https://claude.ai/artifact/UbusKRB5zK1GivVoELCvR5 | Page shape: H1, plain hero, what's-new opening with CX-6e stock link, quick verdict box, 'what they share' with overlapping-panels vector, range and charging with tip box, room, cabin, Atenza and Azami lists, price table (Price / Mazda 6e / Mazda CX-6e / Basis and date) with offer conditions, 'Try both on one visit' checklist, H3 FAQ, dealer by department, grouped sources with 'Last checked'. Opening: what's new. Summary: quick verdict. Structure: comparison by question. Headings: questions. Tables: one price table. Extras: tip box, vector. FAQ: H3, 'Asked about Mazda's two electric cars'. Ending: checklist. Dealer details: by department. Labels: dark translucent band along the bottom, left, Trebuchet MS Bold (2 of 5 photos) |

Topics offered to Jefferson Ford on 25 November 2026 and still unused (main keywords): ford everest sport vs platinum; ford ranger phev vs v6 diesel; transit custom vs transit; ford tourneo custom boot space; ford mustang gt vs dark horse; ford ranger roof rack weight limit; ford ranger tub liner; ford transit custom racking; ford ranger oil change interval; ford mustang service schedule; ford ranger wheel alignment; ford deep sleep mode; ford ranger spanner light; ford ranger drive modes; why does my ford ranger beep twice; does ford ranger need adblue; ford everest child seat anchor points; ford everest wading depth.

Topics offered to Jefferson Hyundai on 25 November 2026 and still unused (titles and dealer facts in `research/topics-jefferson-hyundai-2026-11-25.md`): hyundai tucson hybrid vs petrol; hyundai tucson elite vs premium; hyundai venue vs kona; hyundai staria load hybrid fuel consumption; hyundai tucson boot liner; hyundai wiper service position; hyundai dash cam australia; hyundai first service; hyundai tucson hybrid service cost; hyundai i30 spark plug replacement interval; hyundai smart cruise control conditions not met; hyundai i30 air con not working; hyundai wireless charger not working; hyundai idle stop and go not working; hyundai tucson spare tyre; can hyundai i30 take e10; hyundai digital key australia; hyundai take a break warning; hyundai auto hold button.

Round 2 topics offered to Jefferson Hyundai on 25 November 2026 (titles, source status and overlaps in `research/topics-jefferson-hyundai-round-2-2026-11-25.md`): hyundai tucson n line vs premium; hyundai kona hybrid vs tucson hybrid; hyundai kona vs i30; hyundai inster cross; hyundai staria load dimensions; hyundai spare parts warranty; hyundai kona roof rack weight limit; hyundai tucson tow bar; hyundai software update australia; hyundai recall check australia; hyundai hybrid battery warranty australia; (used: roadside assistance); hyundai tyre mobility kit; hyundai lost key replacement; (used: warranty transfer, merged into the used Hyundai post); hyundai bluelink cost australia; hyundai tucson towing capacity australia. Offer only topics whose main facts are on an opened dealer or manufacturer page.

Under the positive brand view (9 December 2026), the unused topics above are re-sorted before offering any again. Drop: hyundai recall check australia, why does my ford ranger beep twice. Reframe as a care or how-to-use topic, never with a problem title: ford deep sleep mode, ford ranger spanner light, hyundai smart cruise control conditions not met, hyundai i30 air con not working, hyundai wireless charger not working, hyundai idle stop and go not working, hyundai take a break warning, hyundai lost key replacement, hyundai tyre mobility kit. The rest are positive as they stand.

## Open with the user

- Traralgon Mazda, 6e vs CX-6e post (9 December 2026): which EV drive-away end date is right (dealer shows 31 December 2026 on offers 47358/47331 and 5 January 2027 on 48314/48315; Mazda shows none)? The CX-6e news calls the 6e a 'sedan sibling' while the 6e pages say hatchback (post says hatchback). Is MLP before on-road costs? May we use ancap.com.au and more of mazda.com.au? A real author? The dealer's CX-6e model page still says 'almost here'. H1 kept as the SEO title and no byline, by default. Possible cluster partner: the unwritten 6e price post.
- Traralgon Mazda's site photos: many CX-6e cabin photos are left-hand drive and the model-page colour shots are studio cut-outs; use the gallery and news photos, right-hand drive only.
- Client feedback, 9 December 2026: should the earlier problem-led posts (Ranger battery, roadside, used Hyundai warranty checks, Everest warranty with its 'myth' opening) be rewritten under the positive brand view? Left as they are until the client says.
- Booran techniques (adopted 9 December 2026): which AI detector gave the 50% figure; can the client supply a real author or reviewer; are rival brands still banned (default yes); is a repeatable series template ever allowed (default no); are manufacturer and ANCAP sources allowed again alongside the dealer's site (needed for ANCAP and launch explainers).
- Ford Everest 7-year warranty post (3 December 2026) is not in the post register and has no approval sheet or facts file.

- Jefferson Ford licence: LMCT 5199 (every page scanned) or 10170? Jefferson Hyundai's own site shows LMCT 10170 (25 November 2026), so 10170 looks like the Hyundai licence. Still to be confirmed.
- Value of REVLINE_LINK_MIN_WORDS.
- Win a Mustang: does Jefferson Ford take part, and is the wording fine under the full terms?
- Battery post: is the generic engine-bay photo acceptable?
- Bodies of stock RP6P and RN7Y, and author names.
- F-150 post, reported but not fixed: the 'kilo for kilo' towing claim is wrong for the F-150, 'Both are parked at Jefferson Ford' and 'compare them in stock' imply current stock, the $118k offer is undated, 'trucks' wording, approval sheet out of date.
- The earlier 20 Ford and 20 F-150 topics, plus Kia keywords, titles and layouts.
- Jefferson Hyundai: are the service and parts hours on its contact page right (Mon to Fri only), and is one phone number correct for all departments? Is stock 320484234 (new Tucson Hybrid Elite) really $39,990 when the other new Hybrid Elites are $49,990 to $50,490?
- Roadside post (26 November 2026): the user asked to mention what's available on the Jefferson Hyundai website, so it was rewritten from the dealer's pages, with Hyundai's linked terms only where the dealer's page alone would mislead. Earlier version: `research/roadside-still-covered-hyundai-terms-version.md`. Is plan length 12 or 24 months on older battery electric Hyundais, and can the service team confirm a customer's plan status? The user asked for 4 photos, plus a vector if needed.
- Used Hyundai warranty post: does the used-car team sell Hyundai Promise cars, and can it check warranty records for buyers? No byline or date line added. The user asked for 4 images on this post only.
- Santa Fe vs Palisade: after 'surprise me', the title and layout were changed (quiz rejected, now one chapter per car) and the dealer details moved into the mid-post panel. User to confirm, and to say whether ANCAP stays as a source under the real-facts rule. Earlier version saved as `research/santa-fe-vs-palisade-families-version.md`.
