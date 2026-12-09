# Blog Post Research Pipeline: Design

## Purpose and scope

An autonomous research agent turns a client's website and profile into ranked, research-backed briefs, one per planned page, that the blog builder writes from.

**In scope:** understanding the client's existing site, finding and sizing keywords, grouping them into topics, proposing topics and titles for the client to pick from, analysing the pages that rank today, collecting verified facts and writing the brief. For car dealership clients it also covers drafting the post, building its images from the dealer's website, checking it against the client rules, and delivering it in the formats the client asks for (Stages 9 to 13).

**Out of scope:** publishing to the client's website without their approval, link building, and the scheduling and approval rules, which are agreed separately.

**Ground rules**

- Code does every count, score and grouping. The LLM reads pages, labels intent, judges against fixed checklists and explains its decisions.
- The unit of work is a topic (one planned page), not a single keyword.
- No paid SERP APIs. Google data comes from the free autocomplete endpoint, a headless browser, Keyword Planner and Search Console.
- Every recommendation in a brief shows its evidence and whether it was measured or judged.

## The flow at a glance

Cheap sources run first, and Google searches and page fetches run only on the shortlist, so the agent stays under its daily search cap.

&#91;embedded content: research flow · 8 stages, 3 cost zones\]

Related searches found in Stage 4 go back to Stage 3 as new candidate terms; everything else flows one way, ending in one brief per topic. For dealership clients the flow carries on through Stages 9 to 13 to a finished, checked post in the formats the client asks for.

## Inputs: client profile and sitemap

Each website gets one structured profile, filled in once and updated when the business changes. A fixed format keeps the agent's reading consistent from run to run; free-text context does not.

| Field | Example | Used for |
| --- | --- | --- |
| Business summary | Used-car dealership, two yards | Relevance filter, intent mapping |
| Services and products | Sales, finance, servicing, trade-ins | Seed keywords, call to action per topic |
| Locations served | Suburbs or cities served | Local keywords, Google location setting |
| Market, language, spelling | Australia, English (AU spelling) | Keyword Planner and Google settings, variant merging |
| Audience | First-car buyers, families | Intent and reading level |
| What counts as a win | Enquiry form, call, booking | Business-fit score |
| Priority services and seasons | Servicing before winter, EOFY sales | Priority weights, publish timing |
| Topics to avoid | Services not offered, legal limits | Hard filter |
| Known competitors | Domains | Competitor sitemap mining |
| Brand voice notes | Plain, friendly, no hype | Passed to the brief, not used to pick topics |
| Protected pages | Home, key service pages | Never competed with or refreshed without approval |
| Accounts | Search Console property, Google Ads customer ID | Data access |

**Sitemap.** The agent takes the sitemap URL from the profile, re-reads it at the start of every run, and builds the site inventory from it (Stage 1).

**Dealership fields.** Car dealership clients also need these fields, confirmed from the dealer's own website at the start of every run.

| Field | Example | Used for |
| --- | --- | --- |
| Dealership name, address and dealer licence | Southland Kia, 1212 Nepean Hwy, Cheltenham VIC 3192, LMCT 1715 | Dealer details at the end of every post |
| Department phones and hours | Service (03) 9581 8200, Monday to Friday 7:30 am to 5:30 pm | Dealer details; flag any department with no listed number |
| Brand and manufacturer website | Kia, kia.com/au | The only source for prices, specs, warranty and servicing facts |
| Models in stock | Sportage 60, Stonic 35, Tasman 12 | Weighting topics to what the dealer actually sells |
| Current offers and end dates | Cashback on diesel Sportage and Sorento | Timely sales topics, every offer dated |
| Dealer pages that own a keyword | /capped-price-servicing, /warranty, /pages/guaranteed-future-value-gfv | Cannibalisation check: link to them, never target their keyword |
| Stock pages per model | /search/ford/f-150, /search/ford/ranger-super-duty, found in the dealer's sitemap-search.xml | Internal links for vehicle and model mentions; the general stock listing when a model has none |
| Service, parts and contact pages | /service, /parts, /contact, /book-test-drive | Internal links for calls to action, each opened to confirm it is live |
| Image source pages | /service, /pages/kia-genuine-parts, model pages | Stage 11 images |
| Other dealerships already written for | Alan Mance Kia, Southland Kia, Jefferson Ford: topics, keywords and layouts used | No repeated topics, keywords, titles or layouts across dealerships |

## Stage 1: Site inventory

The agent fetches every page on the client's site and stores one record per URL, so it knows what already exists before it plans anything.

**Finding pages:** the sitemap, plus the site's internal links, to catch pages the sitemap misses or lists wrongly.

| Field | Used for |
| --- | --- |
| Page type: blog, service, product, category, other | Which pages a post can link to and must not compete with |
| Title, meta description, H1 and H2s | The page's topic |
| Main topic and intent (LLM label) | Matching new topics against existing pages |
| Main terms, entities, questions answered | Coverage gaps across the site |
| Word count, publish and update dates | Thin or outdated pages to refresh |
| Links in and out | Internal link planning, pages nothing links to |
| Noindex, canonical, status code | Excluding pages Google won't index, catching broken pages |
| Schema types | Structured data already in place |
| Search Console queries and clicks for the page | What the page actually ranks for |
| Date fetched | Re-fetching only what changed |

**Crawl rules**

- One request every few seconds, so real visitors aren't slowed down.
- First run fetches everything; later runs fetch only new pages, removed pages and pages whose sitemap date changed.
- Respect robots.txt and record pages that fail to load.

**Duplicate check.** A planned topic is compared with each page's title, headings, main terms and Search Console queries. A close match turns the topic into a refresh of that page instead of a new post.

## Stage 2: Collect keywords

This stage gathers candidate terms from cheap sources only; no Google results page is loaded yet.

| Source | What it gives | Notes |
| --- | --- | --- |
| Seeds from the profile and site inventory | Service names, products, locations, page topics | The agent writes its own seed list |
| Google autocomplete endpoint | Suggestions per seed | Expand with a–z and question words: how, what, why, best, vs, cost, near me |
| Search Console | Queries the site already gets impressions for | Strongest source: real demand for this site |
| Competitor sitemaps | Topics and clusters competitors already cover | From known competitors and domains found in Stage 4 |
| Forums, Reddit, Q&A sites | Real questions and wording | Questions only, never facts |
| Keyword Planner keyword ideas | Related terms from a seed or a URL | Also returns volume, used in Stage 3 |

**Search Console pulls**

- Queries at positions 8 to 20: close to page 1.
- Queries with impressions but no page dedicated to them.
- Pages losing clicks over the last 3 months: refresh candidates.
- Queries where two of the client's pages take turns ranking: pages competing with each other.

**Expansion limits:** suggestions of suggestions go one level deep at most, with a cap on terms per seed set in the run settings.

## Stage 3: Clean, size and shortlist

Only the shortlist goes on to Google searches, which keeps the daily search cap for terms worth the cost.

**Clean**

1. Remove duplicates and merge variants: plurals, word order, spelling (tyre and tire), and year modifiers.
2. Drop terms that match "topics to avoid" or fall outside the services and locations in the profile.
3. LLM labels each remaining term's likely intent: learn, compare, buy, local, or navigate to a brand.

**Size**

| Signal | Source | Note |
| --- | --- | --- |
| Monthly volume and 12-month trend | Keyword Planner | May come as ranges without ad spend; use the range midpoint and keep the range |
| Impressions and current position | Search Console | Real demand for this site |
| Seasonality and rising interest | Google Trends | Publish 6 to 8 weeks before a peak |
| Autocomplete presence and position | Stage 2 | Fallback for long-tail terms Keyword Planner has no data for |

**Shortlist score (rough).** Demand, business fit and an opportunity bonus for Search Console terms at positions 8 to 20, each scaled 0 to 1 and weighted in the run settings. Winnability is unknown until Stage 6, so it joins the final priority score there.

**Cut-off:** the top N terms by shortlist score, where N fits the daily search cap.

## Stage 4: Search Google for shortlisted terms

Each shortlisted term is searched once in a headless browser, and everything on the results page is saved in one pass.

| Captured | Used for |
| --- | --- |
| Top 10 organic URLs, titles and snippets | Topic grouping (Stage 5) and the top 5 analysis (Stage 6) |
| Related searches | New candidate terms, sent back through Stage 3 |
| People Also Ask questions | Must-answer questions for the brief |
| Features present: featured snippet, AI Overview, videos, map pack, images, shopping | Format Google rewards; AI Overview lowers expected clicks |
| Sources cited in an AI Overview | Who Google trusts on the topic |
| The client's own position, if in the top 10 | Refresh instead of new post |
| Raw HTML of the page | Fixing selectors and replaying without searching again |

**Location.** Google tailors results to the searcher's location. The browser sets country and language on every search, and local terms ("near me", a suburb) also set the city. If the browser runs from a server outside the client's country, results may still differ from what a local searcher sees, so this is tested in build phase 1 before anything else is built on it.

**Running safely at low volume**

- One search at a time, with a random 5 to 15 second pause.
- A daily search cap per run (for example, 100).
- Cache each results page for 7 days.
- Stop the run and send an alert on a CAPTCHA or a block; never try to get past it.
- Selector checks on every run: if related searches or results come back empty, stop and alert instead of saving empty data.

**When Google shows a robot check.** In live runs the results page often comes back as a robot check. Stop and never try to get past it. Fall back to Google autocomplete (country au, language en-AU) for the sub-questions, and a web search tool for the top-ranking Australian pages, and note the fallback in the editor notes.

## Stage 5: Group into topics and decide format

Keywords that share most of their top 10 results are one topic, because Google already treats them as one; each topic becomes one planned page.

**Grouping (code).** Two terms join the same topic when they share at least 4 of their top 10 URLs (a starting value, tuned in testing). The term with the highest demand becomes the topic's main keyword; the rest are secondary keywords.

**Clusters (code, LLM names them).** Topics whose results differ but that sit under one parent theme, such as one service, are grouped into a cluster: one pillar page plus supporting posts.

**Format decision**

| Decision | Rule |
| --- | --- |
| Refresh an existing page | The topic matches a page in the site inventory, or the client already ranks in the top 10 |
| Service or product page | Most of the top 5 are service, product or category pages, and the intent is buy or local |
| Cluster: pillar plus supporting posts | A parent theme with 5 or more distinct topics tied to a priority service |
| Stand-alone post | A single informational topic with no wider theme |
| Skip | Off-profile, intent the client can't serve, or the top 5 can't realistically be beaten |

**Final priority score.** Calculated in code once Stage 6 is done, with weights shown in every brief:

- **Demand:** volume or range midpoint, Search Console impressions, trend.
- **Business fit:** link to a priority service and to what counts as a win.
- **Winnability:** from the top 5 analysis (Stage 6).
- **Effort:** new page or refresh, length and depth needed, client inputs required.
- **Click discount:** applied when an AI Overview or other feature takes most clicks.

## Stage 6: Top 5 analysis per topic

The goal is not to copy what ranks but to find the minimum a page must cover, what none of the top pages covers, and how beatable they are.

**1. Classify each result first.** Article, service page, product or category page, video, forum thread, directory, reference site (such as Wikipedia), or government page. If most are not articles, Stage 5 changes the topic's format. Article analysis uses the top 5 articles; the rest are recorded but not analysed in depth.

**2. Fetch and extract.** Headless browser plus a text extractor. Paywalls, blocks, JavaScript-only pages and PDFs are recorded with the reason and replaced by the next result.

**3. Analyse**

| Dimension | Method | Output |
| --- | --- | --- |
| Coverage | LLM lists the subtopics and questions each page answers; code counts across pages | Must-cover: covered by 3 or more of 5. Gaps: covered by none |
| Entities and terms | Code extracts people, products, places, terms; counts across pages | Entities the post should mention |
| Format and structure | Code reads heading outline and content type | Winning format: guide, list, comparison, how-to |
| Content elements | Code detects tables, images, videos, calculators, FAQs, schema types | Elements the post needs |
| Length | Code counts words | A range, used as a guide, never a target |
| Freshness | Publish and update dates | Whether being current is an edge |
| Trust signals | Checklist below; LLM marks yes or no with a quoted line as evidence | A count per page |
| Keyword placement | Code checks title, H1, URL, first 100 words | A light check only |
| Reading level | Code readability score | Target reading level for the audience |

**Trust checklist (per page):** named author with credentials · publish and update dates · original photos · first-hand statements ("we tested", "our technicians") · specific numbers and prices · cited sources · tables or tools · contact or business details.

**Winnability signals:** forums or Reddit in the top 5, outdated pages, thin pages, few trust signals and intent mismatches make a topic easier. Big brands, government sites and deep, current, well-sourced pages make it harder. The signals add up to a score in code.

**What is not taken from competitors:** their vocabulary, phrasing and voice. The client's voice comes from the profile. Only derived notes go to the brief, never competitor text.

## Stage 7: Fact research

The agent collects the facts a post on this topic needs and stores each with its source, so the blog builder only writes facts that can be traced.

**Source tiers (set per niche in the profile)**

| Tier | Examples | Allowed for |
| --- | --- | --- |
| 1. Official | Government, regulators, manufacturers, standards bodies | Facts, figures, rules, specs |
| 2. Industry | Industry associations, established trade publications | Facts with a date, background |
| 3. General | Reputable news and reference sites | Background, cross-checks |
| 4. Community | Forums, Reddit, Q&A sites | Questions and wording only, never facts |
| Client | Profile and client-supplied inputs | Prices, offers, first-hand details |

**Fact record:** the statement, source URL, source tier, date published, date checked, and an expiry for facts that change (prices, specs, rules).

**Rules**

- Facts used for numbers or rules need a tier 1 or 2 source.
- Two sources that disagree are flagged in the brief, not resolved by the LLM.
- Expired facts are re-checked before a brief is reused.

## Stage 8: The brief

One brief per topic, exported as JSON for the blog builder and as a readable report for review.

| Field | Contents |
| --- | --- |
| Topic and format | Main keyword, secondary keywords, decision (new post, refresh, pillar, supporting post) and cluster |
| Priority | Final score, each factor's value and weight |
| Intent and reader | Who searches this, what they want, funnel stage |
| Call to action | The client service the post leads to |
| Recommended title and outline | H2s and H3s, answer near the top |
| Must cover | Subtopics and People Also Ask questions most top pages answer |
| Gaps to fill | What none of the top 5 covers, and why it matters |
| Entities and terms | To mention naturally, not as density targets |
| Format and elements | Format, length range, tables, images, FAQs, schema |
| Fact list | Facts with source, tier and date; only these may be stated |
| Client inputs needed | Prices, photos, staff views, local details to request |
| Internal links | Pages to link to and from, with suggested anchor text; absolute URLs on the dealer's domain, each checked live |
| Pages to avoid competing with | URLs from the site inventory |
| Voice and reading level | From the profile and Stage 6 |
| Results page notes | Features present, AI Overview sources, freshness |
| Evidence | Top 5 URLs, data dates, and a measured or judged label per recommendation |
| Refresh trigger | When to re-check: fact expiry, year in the keyword, seasonality |

## Client rules for every post

These rules come from the client and override every default. A post that breaks one isn't delivered.

**Facts and sources**

- Every price, spec, product detail, warranty and servicing fact comes from the manufacturer's Australian website or its documents: spec sheets, owner's manuals, terms and conditions. Date every price and say whether it's drive-away or before on-road costs.
- No wrong information, false facts or false claims. If a fact can't be checked against an official source, leave it out and say why in the editor notes. Never give a km, mm, price or range figure from memory.
- Open every page a fact comes from. A search snippet isn't a source.
- Prefer the brand's Australian site. If only an overseas page from the same manufacturer supports a general technical point, say so in the editor notes.
- End every post with a Sources list and the date the sources were checked, grouped by type (manufacturer, government, dealer, motoring publication).
- Link every source in the Sources list to its full https URL. If a source is a competitor, never use its URL: name it in plain text only. The internal linking rules below cover the post body, not the Sources list.
- Write only what the source says. Say 'listed in stock on 25 November 2026', not 'on the lot right now'. Give a warranty or offer with its conditions and start date. Leave out any claim that sounds plausible but has no source.

**Brand view**

- Think like the manufacturer: the dealership won't publish anything that would upset it. Topics, titles, headings and openings show the brand, its cars and the dealership positively: launches, ratings, features, warranty and servicing programs, comparisons within the brand, getting the most from the car.
- Never build a title, heading or opening on a problem (a battery going flat, a breakdown, a warning light, 'not working', voided cover, recalls). Reframe problem searches as care topics or drop them.
- True limits and conditions stay in the body, each followed by the practical step or the dealer's help.

**Competitors**

- Don't mention any competitor: no other dealerships, no other brands and no competing websites. Comparisons are only between the manufacturer's own models or grades.
- Never use a competitor as a source. Allowed sources are manufacturer websites, official bodies (ANCAP, ATO, ACCC, state transport authorities, Green Vehicle Guide) and well-known Australian motoring publications that don't rank against the post.

**Dealer details**

- End every post with the dealer's name, address and dealer licence, the phone number and hours of each relevant department (service, parts, sales), and booking or contact links. Use only details from the dealer's website and flag any gaps.
- Promote the dealer with facts from its own site: models listed in stock with dated drive-away prices, its departments and its services (video walkarounds, delivery, trade-ins). No invented claims about the dealer.

**Internal links**

- Body links use absolute https URLs on the dealer's own domain only. Never relative paths, and never links to other websites in the body.
- Never invent or guess a URL. Use only pages found on the dealer's site or its sitemap, and open each one to confirm it is live.
- Never link to the website platform's own hosts or to localhost.
- When there is no suitable URL, write the call to action in plain text.
- The homepage is always safe to link.
- Link a listed vehicle, and any 'see more' or model-wide mention, to that model's stock page. Never link to a single vehicle's own page. When a model has no stock page, link the general stock listing page.
- Service and parts calls to action link to the verified service or parts page. When there is none, link the contact page or write plain text.
- Space links out: after a link, write at least the platform's minimum word gap (REVLINE_LINK_MIN_WORDS) of your own text before the next link. Closer links are removed on publishing, so use fewer links rather than crowd a call to action. When the minimum isn't known, keep links about 200 words apart.
- In clustered blocks (stock tables, FAQ answers, the dealer details) keep at most one link and write the rest as plain text.
- List every internal link on the approval sheet: anchor text, section, full URL and the date it was checked.

**SEO**

- One main keyword per post, never targeted by another post or by an existing dealer page. Link to that page instead.
- No keyword stuffing: the main keyword goes in the SEO title, slug, meta description and introduction, then only where it reads naturally.
- Each secondary keyword has one home: one H2 or one table.
- Use query fan-out: map every sub-question people search to a section, a table row, a FAQ or 'link only'. Follow the seven-step method in `CLAUDE.md` (`scripts/fan_out.py`). Sub-questions without a dealer or manufacturer source are left out and listed on the approval sheet.
- Every post has a FAQ section of 5 to 8 short answers covering fan-out questions the body doesn't already answer. The FAQ heading changes from post to post.
- Deliver a keyword map, fan-out map, SEO title (60 characters or less), slug and meta description (160 characters or less) with every post.

**Layout**

- No two posts share a template. Vary the opening, the H2 style (questions or statements), the number and type of tables and lists, the FAQ heading and the format of the dealer details. Check against every earlier post for that dealer and its sister dealerships.
- Fill every table cell.

**Writing**

- Australian English throughout: spelling (tyre, colour, kilometre, callipers), terms (bonnet, boot, ute, drive-away, logbook service, rego) and units (kW, Nm, L/100km, km/h). Single quotes. No US terms, no slang such as servo, prang or dodgy, and no hype.
- No em dashes, and semicolons rarely.
- Bold only a few short phrases, about 1 to 3 words each and around 10 per post. Never bold whole sentences.
- 1,500 to 2,000 words of article content.
- No invented experience, quotes, test drives, staff names or customer stories.
- Write as the dealership ('we', 'our service team'), about 5 to 15 uses of we, our or us per 1,000 words, only for help, advice and published facts.
- Natural rhythm: average sentence about 18 to 22 words, about one in ten to one in five over 30 words, varied paragraph length. Never add errors or typos to sound human.
- Follow each true limit with the helpful step; add accurate local Victorian detail; one or two confident lines about the dealership from its own site; a 'Last checked' date; a named author only when the client supplies one.

**Images**

- Use images from the dealer's website only, with variations made to fit each section (Stage 11). Never alter the vehicle and never use AI-generated vehicles.
- Don't use too many images: about 5 per post, at most one per section, never two back to back.
- Never put images in the FAQ section.

## Stage 9: Topics and titles for the client

The client picks topics and titles before any writing starts.

1. Scan the dealer's website: stock by model, current offers, departments and hours, existing blog and news pages, and pages that already own a keyword.
2. Run Google Australia autocomplete on each model, service, part and problem seed (for example 'kia tasman towing', 'why does my kia', 'kia key fob').
3. Run a quick fan-out on each likely topic and prefer topics with several real, sourced sub-questions. Propose topics in five categories: sales; parts and accessories; service; care and ownership (getting the most from the car, replacing 'problem solving' since 9 December 2026); and how, why, when and what. Give three or more per category. Every topic must pass the positive brand view (see Client rules: Brand view).
4. Spread topics across vehicle types: ute, small and large SUV, people mover, light car, small car, hybrid, plug-in hybrid, electric and van. Don't lean on EVs alone. When the client asks for more topics, use products and services not yet covered.
5. For each topic give a search title, a curiosity title, the main keyword and the product, and mark a recommended pick per category.
6. Search titles are 60 characters or less with the keyword first. Curiosity titles must be true and answered early in the post, with no fake urgency or shock words. A title that depends on an unchecked figure is marked with an asterisk, saying what will be checked.
7. When the client asks for title variations, give 6 to 8 search titles with character counts and 7 to 8 click titles with their angle, then a recommended pairing. Each further request gets new titles, never repeats.
8. Flag overlaps: topics that would compete with each other or with a dealer page, and pairs that should link to each other.
9. Leave out topics built on competitor comparisons (such as one ute against another brand's ute), however popular the search.
10. Never reuse a topic, main keyword or title already used for another dealership.

## Stage 10: Outline and drafting

The post is drafted in a Claude Doc that the client can watch fill, edit and comment on.

1. Run fan-out for the topic first (step 2) and put the fan-out map in the outline. Agree the outline with the client before drafting, unless the client says to write the post straight away.
2. Run fan-out for the chosen topic before the outline: autocomplete on the main keyword and its question forms, plus a review of the top Australian pages for structure and gaps. Those pages are only reviewed, never cited.
3. Gather the facts first (Stage 7), then draft.
4. Main tab: the post only. Second tab, 'Approval sheet': SEO title, slug, meta description, keyword map, internal links table, fan-out map, facts and sources with full URLs, what was left out and why, judgement calls, image list with alt text, and the format register line. Notes never go on the post tab.
5. Open with the answer. When the dealer supplies first-hand facts (a service price, a technician's note), put them near the top with their source and date.
6. Fill one section per update, in reading order, so the client sees progress.
7. Put the FAQ section near the end, before the dealer details.
8. Editor notes list: missing author or reviewer, unconfirmed contact details, facts left out and why, overseas images, any non-Australian source, and what would trigger an update.
9. Read the doc again before every later change. The client's own edits always stay, even deleted bylines or images.

## Stage 11: Images from the dealer's website

Each post gets about 5 images, all made from photos on the dealer's own website: at most one per section, never two back to back, and none in the FAQ section.

1. Collect image URLs from the dealer's pages (service, parts, hybrid and model pages and their galleries) and lay them out as a contact sheet in the browser to choose from.
2. Pick photos that match each section's intent. Prefer Australian number plates, and skip photos under about 900 px wide, plain colour cut-outs on white, and photos where a third-party brand (such as a tyre maker's logo) is the focus.
3. Capture at full resolution: have the dealer's own image host crop, scale and convert each photo to a 1200 x 675 JPEG (for a Cloudinary host, a fetch URL with c_fill,w_1200,h_675,f_jpg followed by a c_crop,w_1200,h_675 step), then capture it with the browser's zoom at scale 1. Bring the Chrome window to the front and move the mouse pointer out of the frame first.
4. Make the variation: the hero image is a plain crop with no card. Others may carry a caption card naming the section's topic and the dealership; each dealership gets its own card design. Card text must be true of the photo: name the model, not 'at the dealership', unless the photo was taken there.
5. Export WebP under 200 KB, with descriptive file names and alt text that says what the photo actually shows.
6. Keep or add an 'Overseas model shown' label when plates or features suggest an overseas car, and list it in the editor notes.
7. Never alter the vehicle, and don't use AI image generation for vehicles.
8. Upload the images to the doc only after every text section is written, then place each one under its section.
9. Add one vector diagram per post, very relevant to the post's main question (client request, 9 December 2026). Build it only from verified facts, never draw cars, people or scenes, agree the idea in the outline, and say so if no diagram would genuinely help. Save the SVG in `vector/` and put a PNG copy in the doc. It doesn't count as one of the photos.

## Stage 12: Final checks

Before hand-over, check each item and fix anything that fails.

- [ ] Every fact matches a source that was opened, and no number comes from memory
- [ ] 1,500 to 2,000 words, about 5 images and a FAQ section
- [ ] Every fan-out sub-question is answered in its one home, linked, or listed as left out with the reason
- [ ] No images in the FAQ section, at most one per section, none back to back
- [ ] No competitor named and no competitor used as a source
- [ ] Body links are absolute URLs on the dealer's domain, checked live, never single-vehicle pages, spaced by the minimum word gap
- [ ] Every source in the Sources list is linked, except any competitor, which is named without a link
- [ ] Australian spelling and terms, single quotes, no em dashes, about 10 short bold phrases
- [ ] Every table cell filled
- [ ] Dealer details and the dated Sources list present, and links work
- [ ] Layout differs from earlier posts for this dealer and its sister dealerships
- [ ] The client's edits since the last read are kept
- [ ] Title, headings and opening are positive about the brand and the dealership; no problem-led framing; every limit is followed by a helpful step
- [ ] One relevant vector built from verified facts, or a note saying why none fits
- [ ] `scripts/style_stats.py` run: sentence average about 18 to 22, some sentences over 30 words, we/our about 5 to 15 per 1,000 words; figures on the approval sheet

## Stage 13: Delivery and exports

The Claude Doc is the master copy. Other formats are made from it only when the client asks.

| Format | How | Watch for |
| --- | --- | --- |
| PDF | The doc's own PDF export (A4) | The export drops WebP images, so swap them in the doc for JPEG copies first. Render every page to check the images are there and there are no blank gaps. When the client wants it 'as is', never restyle it. |
| WebP images | One zip of the WebP files (1200 x 675, under 200 KB) in post order | Descriptive file names that match the alt text |
| Google Docs | HTML to .docx (pandoc), fix image width and table styles, then upload through Google Drive so it converts to a Google Doc | Remove the HTML title tag so the title doesn't show twice. Without a Google Docs editor connector, each change means a new file and link. |
| Sharing | Google Drive share: anyone with the link can view | Only when the client asks |
| HTML | One self-contained file with images embedded, plus a ZIP of the HTML and image files | Include the SEO title and meta description |
| Website | Load into the dealer's website platform as a hidden draft | Only with the client's approval, the platform link and an author name |

After a later change, such as fewer bold words or added FAQs, update the doc first, then regenerate only the formats the client asks for.

## How the agent runs

An orchestrator runs the stages and decides what to do next within fixed limits; each stage is a tool with a clear output and a pass or fail result.

**Agent roles**

- **Orchestrator:** plans the run, calls stages, decides when research on a topic is enough.
- **Researcher:** Stages 1 to 4 and 7.
- **Analyst:** Stages 5 and 6.
- **Brief writer:** Stage 8.
- **Checker:** a separate agent that reviews each brief against its evidence before hand-off, so no stage grades its own work.

For dealership posts, the brief writer also drafts the post (Stage 10), an image builder handles Stage 11, and the checker runs Stage 12 before anything reaches the client.

**Limits per run (set per client)**

| Limit | Starting value |
| --- | --- |
| Google searches per day | 100 |
| Expansion depth | 1 level |
| Terms per seed | To be set in testing |
| Pages fetched per topic | 5 analysed, up to 3 replacements |
| LLM spend per run | To be set |
| Briefs per run | Matched to the blog builder's capacity |

**Stopping rules:** a topic's research is done when the brief's required fields are filled and the checker passes it. A run ends when the limits are reached, the shortlist is empty, or a block is detected.

**Failures:** CAPTCHA or block stops Google access for the day and sends an alert. Empty selectors stop and alert. Failed page fetches are skipped with the reason logged.

**Decision log:** every decision (term dropped, topic grouped, format chosen, page skipped) is logged with its reason and data, so every action the agent takes can be reviewed and explained.

## Data model and storage

Every run is stored per client, so results can be compared over time and reused without fetching again.

| Record | Key fields |
| --- | --- |
| Client | Profile fields, accounts, run settings, weights |
| Site page | URL, type, title, headings, topic, intent, terms, dates, links, index status, Search Console queries, fetched date |
| Run | Client, market, language, start, end, status, searches used, stop reason |
| Keyword | Term, source, parent term, autocomplete position, intent, volume or range, trend, impressions, position, shortlist score, status |
| Results page | Keyword, date, location, top 10 URLs, related searches, People Also Ask, features, AI Overview sources, raw HTML |
| Result page | URL, type, rank, title, word count, dates, fetch status, extracted text |
| Page analysis | Coverage, entities, structure, elements, trust checklist with evidence, reading level, placement |
| Topic | Main and secondary keywords, cluster, format decision, priority score and factors, winnability, matched site page |
| Cluster | Parent theme, pillar topic, supporting topics |
| Fact | Statement, source URL, tier, published, checked, expiry |
| Brief | Topic, all brief fields, version, checker result |
| Decision log | Run, object, decision, reason, data used |

**Storage:** SQLite to start, Postgres once several people or clients share it. Results pages and articles are cached for 7 days; competitor text is kept only for analysis and never exported.

## Risks and mitigations

The largest risk is the free Google route: it can be blocked, it breaches Google's terms, and its results may not match the client's market.

| Risk | Effect | Mitigation |
| --- | --- | --- |
| Google blocks or shows CAPTCHAs | Runs stop | Low volume, caching, stop and alert; Stages 1–3 and 7 keep working without Google results pages |
| Automated searches breach Google's terms | Account or IP risk | Acknowledged and signed off before launch; all Google access sits behind one interface so it can be swapped out |
| Results don't match the target market | Wrong topics and competitors | Location test in phase 1 before building further |
| Layout changes break selectors | Empty or wrong data | Selector checks each run, raw HTML stored for replay |
| Keyword Planner gives ranges without ad spend | Coarse demand scores | Use midpoints, Search Console and Trends; test with the real account early |
| Keyword Planner access setup | Delays phase 2 | Google Ads account, developer token and OAuth arranged up front |
| No backlink data | Winnability is a partial estimate | Treat the score as a guide; mark it judged, not measured |
| LLM judgments drift between runs | Inconsistent analysis | Fixed checklists, yes or no with evidence, code does totals |
| Results change over time | Briefs go stale | Results page date stored; re-check before writing if older than 30 days |
| Client inputs missing | Generic posts | Brief lists the inputs needed; blog builder flags any not supplied |

**Found in live runs (Alan Mance Kia and Southland Kia, November 2026)**

| Risk | Effect | Mitigation |
| --- | --- | --- |
| Google's results page shows a robot check | No People Also Ask or results page data | Fall back to autocomplete and a web search tool, and note it |
| The dealer and manufacturer sites block downloads from the workspace | Pages and images can't be fetched directly | Read pages and capture images through the browser |
| Dealer photos are small or soft | Blurry images | Skip photos under about 900 px, resize only slightly, and flag it in the notes |
| The doc's PDF export drops WebP images | A PDF with no images | Swap the images to JPEG copies before exporting |
| The browser extension disconnects, or several browsers are connected | Research stalls | Retry once, and ask the client which browser to use |
| Overseas photos or overseas manufacturer pages | Non-Australian content | Label the image and flag both in the editor notes |
| The same topic is written for two dealerships | Duplicate content | Check the list of topics used for other dealerships before proposing new ones |
| Image generation credits run out, or the generator alters the vehicle | Unusable images | Use dealer photos with caption cards only |

**Found in the Jefferson Ford run (November 2026)**

| Risk | Effect | Mitigation |
| --- | --- | --- |
| Browser screenshots time out when the Chrome window isn't in front, or on very large images | No image captures | Ask the client to bring Chrome to the front, and capture host-resized JPEGs rather than full-size WebP |
| The manufacturer's spec PDFs are blocked for the fetch tool | Specs can't be read directly | Open the PDF from the manufacturer's own site in the browser and read its text there |
| The manufacturer's price tool shows no prices for the dealer's postcode | No list prices | Leave list prices out, use the dealer's dated drive-away prices, and note it on the approval sheet |
| Links placed too close together, or off the dealer's domain | The platform strips them on publishing | Follow the internal linking rules and keep clustered blocks to one link |
| The dealer's site has outdated model or offer pages | Wrong offers stated as current | Use the live stock and offer pages only, and list outdated pages on the approval sheet |

**Recommended alongside this pipeline:** a Search Console check at 30, 60 and 90 days after each post goes live, feeding the results back into the scoring weights so the priorities improve over time.

## Testing and build phases

The pipeline is built in six phases, each ending in a check, and runs on its own only after it matches an SEO person's answers on a test set.

**Test set.** An SEO person picks 10 to 20 keywords for one client and decides intent, grouping, format and must-cover points by hand. Each phase's output is compared against these answers.

1. **Site inventory and profile.** Crawl one client site and fill the profile.
   - Done when: every page has a record and duplicate checks match a manual review.
2. **Google access and location test.** Autocomplete, one results page per term, related searches, People Also Ask, features.
   - Done when: results match what a searcher in the target market sees, and selectors pass on 20 searches.
3. **Keyword sources and sizing.** Search Console, Keyword Planner, Trends, competitor sitemaps, forums; cleaning and the shortlist.
   - Done when: the shortlist contains the test set's important terms.
4. **Grouping and format decisions.** Topic grouping, clusters, format rules.
   - Done when: grouping and format agree with the SEO person's answers on most of the test set.
5. **Top 5 analysis and fact research.** Classification, checklist analysis, gaps, winnability, fact records.
   - Done when: checklist results match a manual check on 5 to 10 pages.
6. **Brief, checker and hand-off.** Brief JSON and report, checker agent, link into the blog builder, limits and alerts.
   - Done when: the blog builder accepts the brief and the checker catches seeded errors.

## Change log

- 25 November 2026: added the client rules, Stages 9 to 13 (topics and titles, outline and drafting, images, final checks, delivery and exports), dealership profile fields, the robot-check fallback and the risks found in the Alan Mance Kia and Southland Kia runs. Scope now covers drafting and delivery for dealership clients.
- 25 November 2026 (Jefferson Ford run): added the internal linking rules; linked sources, with competitor URLs never used; about 5 images per post and none in the FAQ section; a plain hero image and true caption-card text; stock page and service, parts and contact page fields; the approval sheet tab; the 1200 x 675 capture method; PDF page checks and the WebP zip; new checks in Stage 12; and the risks found in this run.
- 25 November 2026 (Jefferson Hyundai run): query fan-out before topics and before the outline, with a method, a script and a final check.
- 9 December 2026 (client feedback): positive brand view (think like the manufacturer, no problem-led topics), 'care and ownership' replaces 'problem solving' in Stage 9, one relevant vector per post (Stage 11), two new Stage 12 checks. From a competitor blog study (`research/booran/analysis.md`), adopted: dealer 'we' voice, looser sentence rhythm, limits followed by help, local detail, one confident dealer line, 'Last checked' date, manufacturer-side post types, clusters, and a style check script. Not adopted: their errors, unsourced figures, rival brands, overseas sources and repeated templates.
