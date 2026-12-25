# Plan: ImpaginAI for the public

Status: **proposed; revised 25 December 2026** after the owner's answers and the
[market, hosting and company research](../research/2026-12-25-market-hosting-company.md). The "Decided" table is the owner's
answers. Everything else is a proposal, and the open questions are at the end.
Follows [`first-release.md`](first-release.md); its remaining steps are used
here, not repeated.

## Decided

| Question | Answer |
|---|---|
| How the public uses it | **All three:** the self-hosted app stays free and complete, a paid AI gateway serves it, and a website opens it to everyone. |
| What is sold | **The printed book, and also the file alone.** No subscription at launch. Prices to test: CHF 9.90 for the file, CHF 59 and CHF 79 for the delivered book. |
| Who it is for first | **Families and travellers.** |
| What is proven today | **Nothing yet.** The owner is testing the first real design. |
| Where the service code lives | A **separate private repository**; it exists and is empty. |
| Where it runs | Managed Kubernetes. **Exoscale is tried first.** |
| Who sells | The owner in person for now, in Zurich. A company if there are good reasons. |
| Where we sell | The file worldwide. The printed book in Switzerland, and **in the EU at the same time if two conditions are met**; see "Where we sell". |

## The plan in short

1. **Prove the book** with real albums and a real print. Nothing is sold before.
2. **Make it something people want to show:** better pages, a web album, a demo.
3. **Sell it by hand to ten families** before building any service.
4. **Open the gateway:** accounts, payment, metered AI. The self-hosted app is
   its first customer.
5. **Open the website** on the same accounts, payment and gateway.
6. **Automate the printed book.** It is the main product from stage 3 on, first
   ordered by hand.

Each stage ends in a gate. If a gate fails, the next stage does not start.

## What would stop a family today

| Finding | Evidence |
|---|---|
| The pages look sparse. | The test album rendered for this plan: 39% of an average page empty, 4 of 24 pages blank, captions tiny. It is a hand-written fixture, not a model's design, so it shows the floor, not the usual result. |
| There is no web album. | `README.md` promises one in its first paragraph; no code makes it. |
| Phones are an afterthought. | There is a small-screen layout (`phase2/static/index.html`), but the browser test only runs at desktop size and uploads cannot resume after a dropped connection. Phones are where the photographs are. |
| The editor speaks only English. | Books can be German; the buttons cannot. |
| It must be installed, and needs an API key. | Families will do neither. This is what the website is for. |

### What makes it different

"AI makes your photo book" is taken: Popsa and Journi lay out automatically,
and Mixbook launched [Story Mode](https://petapixel.com/2026/06/11/mixbook-story-mode-lets-you-describe-how-you-want-a-photo-book-to-look/)
in June 2026, which takes a description of the book in plain words. That
weakens "revise in plain language" as our main claim. What is left, and true:

- **Your words, never rewritten.** Others generate captions; we typeset yours.
- **It looks designed.** Only once stages 1 and 2 make it so.
- **Your photographs stay yours.** Open source, can run at home, no training,
  deleted on a date you can see.
- **The file is yours.** A print-ready PDF for a lab of your choice.

Working line: *"Your photos and your words, designed into a book. You never
move a box."*

## What is free and what is paid

**People pay for the book, not for the design.** Popsa reports $58 million a
year from printed books with free design. Swiss photo shops charge CHF 15–20 to
design one by hand, always with the print. Small AI tools ask $8–20 for a file,
with no sign yet that many people buy. Sources are in the
[research](../research/2026-12-25-market-hosting-company.md).

| | Free | File | **Printed book** | Self-hosted, own key |
|---|---|---|---|---|
| Price to test, in Switzerland | 0 | **CHF 9.90** | **CHF 59 delivered** | 0 |
| Designs by the best model | 1 | 5 for that book | 5 for that book | your choice |
| Designs by the cheap model | 2 | – | – | your choice |
| Revisions | 10, cheap model | 20, best | 20, best | no limit |
| Preview | watermarked | clean | clean | clean |
| Print-ready PDF and cover | – | yes | yes | yes |
| Web album link | 30 days | 1 year | 1 year | export the files |
| Photographs kept | 30 days | 90 days after export | 90 days after delivery | on your disk |

CHF 59 is for 21 × 21 cm layflat, the smallest page count.

- **The rule: charge only for what costs us something each time** (AI, hosting,
  storage, paper). Nothing in the open-source app is removed or locked.
- **A premium request** is a *design* or a *revision*, never tokens. Failed
  requests and our own schema retries are not counted.
- **Free users do not get "free" models.** Google's free tier is reported not to
  allow Swiss users, and free models elsewhere may train on the photographs.
  Cheap paid models cost about $0.02 an album instead. The first design comes
  from the best model, because it is what sells the book.
- **Self-hosted users** can buy the CHF 9.90 pack for the gateway: the same
  designs and revisions, no key to set up.
- **No subscription at launch.** The only family subscription found, Chatbooks,
  sells a printed book every month. If ours comes, it should too: for example a
  year book that fills up month by month and is printed in December.

### Do the numbers work?

AI costs are the README's **estimates** for 100 photographs, about $0.46 an
album; stage 1 measures them. Assumes sales in Switzerland below the VAT
threshold, a card fee of 2.9% + 0.30, and one dollar, euro and franc being equal.

| | Price | Card fee | Print and delivery | AI | Left |
|---|---|---|---|---|---|
| File | 9.90 | 0.59 | – | 0.46 | **about 8.90** |
| Printed book | 59.00 | 2.01 | 31, of which **10 for delivery is a guess** | 0.46 | **about 25.50** |

A customer who uses every design and revision costs 2.70 in AI instead of 0.46,
still well covered. A free user costs up to about 0.20. So one free user in 45 must buy a file, or
one in 130 a printed book, to pay for the AI. A subscription is not needed to
make this work.

The print price is Prodigi's published starting price (about €21). The price of
extra pages and of delivery to Switzerland is unknown, and decides the margin.

## Stages

Sizes are relative: S, M, L. One pull request per row.

### Stage 1. Prove it

| # | What | Size |
|---|---|---|
| 1.1 ✔ | Vendor the fonts (`first-release.md` step 3). Done in https://github.com/zioalex/impaginai/pull/53. | S |
| 1.2 | Ten real albums on the real model, from at least five households, with their consent. Record cost, number of revisions, and "would you order this?" | owner, M |
| 1.3 | Compare model mixes on those albums: best everywhere, cheap annotation, cheap everything. Decides what a free user may be shown. | S |
| 1.4 | Print the calibration book at Saal, measure it, replace the `VERIFY` values. | owner, S |
| 1.5 | Print the same book at a lab with an ordering API. Prodigi is the candidate (see stage 6). It needs its own `phase0/labs/` file. | M |
| 1.6 | Tag v0.1.0 (`first-release.md` steps 5 and 6). | S |

**Gate:** 7 of 10 households would order their book after at most three
revisions, one printed book has its spine and trim right, and the cost per
album is measured.

### Stage 2. Make it appealing

| # | What | Size |
|---|---|---|
| 2.1 | Fuller pages: justified pages and safe crop (B1 in [`clips-and-fuller-pages.md`](clips-and-fuller-pages.md)). The biggest visible gain. | L |
| 2.2 | Typography (B2): larger captions, pull quotes, three font pairings to choose from. | M |
| 2.3 | Web album: a static folder from the same layout JSON, good on a phone. Location data removed. | M |
| 2.4 | Travel map (B3). Travellers look for it, and Journi has one. | M |
| 2.5 | Landing page: photographs of the *printed* book, one real album to flip through without signing up, a sample PDF, prices, a waiting list. | M |
| 2.6 | README first screen with real pictures. | S |

2.5 needs a family that agrees in writing to have its album shown.

**Gate:** five people who have never seen it look at the landing page and can
say what it does and what they would get.

### Stage 3. Sell ten by hand

The owner makes books for ten waiting-list families with today's editor and
charges the real price. No accounts and no service: a payment link, an agreed
way to receive the photographs, and a promise to delete them that is kept.

In Switzerland, because the owner orders each print by hand and should be able to
talk to all ten families.

| Offer | To whom |
|---|---|
| The file, CHF 9.90 | everyone, as the smaller choice |
| The printed book, delivered, CHF 59 | five families |
| The printed book, delivered, CHF 79 | the other five |

Show the finished design first, then the price, and write down what they say
when they decline. Ten families prove nothing statistically, but they will tell
us which of the two products people reach for.

Also show one Swiss photo shop that designs books by hand what the tool does.

**Gate:** at least 5 of 10 pay, and we know for what. If nobody takes the printed
book, stop and rethink before building stage 4.

### Stage 4. The gateway: accounts, payment, premium requests

A small separate service that speaks the OpenAI `/chat/completions` contract.
The app already accepts any such address with a key, so a self-hosted user picks
an "ImpaginAI" preset, pastes a key, and is done.

| # | What | Size |
|---|---|---|
| 4.1 | Accounts: sign-in by email link, no passwords. Keys can be revoked. | M |
| 4.2 | Card payment. One ordinary provider for file and book in Switzerland; a merchant of record, which files foreign VAT, only when we sell files abroad (it does not cover printed goods). | M |
| 4.3 | Metering: count designs and revisions per album; record the real cost of every call. | M |
| 4.4 | Limits: allowance per account, a daily spending cap for the whole service, and a stop switch. | S |
| 4.5 | In the app: the preset, "3 of 5 designs left", and a plain sentence when they run out. | S |

- **Allowances are also capped in money.** The contract is generic, so somebody
  will try to use the key as a cheap general-purpose model. The cap limits what
  that can cost.
- **The gateway stores no photographs and no prompts,** only counts and costs.
- The gateway chooses the model, so models change in one place.

**Gate:** a stranger buys a pack, designs, and is refunded without help,
and recorded cost matches the provider's bill.

### Stage 5. The website

**Keep the rule "one album, one process, one user".** The editor holds its album
in one global `STATE` and drives the renderer by swapping `sys.argv`; making it
multi-user means rewriting it. Instead, the service starts **one isolated
container per open album** from the image that already exists:

```
browser ─> front door (login, payment, album list) ─> one editor container per open album
                     │                                   only that album's folder
                     └─ storage, one folder per album    no key, only a short-lived gateway token
                                                         network: the gateway and nothing else
```

One customer's photographs are never in another's process, and a malicious
image is contained. An open album was measured at about 60 MB of memory and a
render at about 500 MB for 8 seconds, so albums stay open cheaply and rendering
runs as a separate job.

**Where:** managed Kubernetes at **Exoscale in Zurich**, using only plain
Kubernetes, S3 storage and Postgres so that it can move. It is a choice to test,
not a certainty: the alternatives are in the
[research](../research/2026-12-25-market-hosting-company.md). Before building on
it, one trial day with the existing image must show that:

- an album opens within 10 seconds, and a real 100-photograph book renders;
- an album is still there after its node is switched off;
- one album's container can reach neither another album nor the internet;
- a backup can be restored;
- the bill for the day matches what was expected.

If it fails, repeat the day at Infomaniak.

| # | What | Size |
|---|---|---|
| 5.1 | Editor `--hosted` mode: hides folders, keys and model choice; trusts only the front door. | M |
| 5.2 | Front door: sessions, album list, starting and stopping containers, a render queue. | L |
| 5.3 | Upload from a phone: many files, resumable, and the whole path from upload to order tried on real phones. | L |
| 5.4 | Editor in German, Italian, French and English. | M |
| 5.5 | Real deletion: on request, on schedule, and in backups. Full download at any time. | M |
| 5.6 | Backups with a tested restore, monitoring, a status page, support by email. | M |
| 5.7 | External security review of login, album isolation and upload. | S |
| 5.8 | Private beta from the waiting list, then open. | M |
| 5.9 | Relatives add photographs and captions; a year book that fills up month by month. The basis for any subscription. | L |

Web albums carry a small "Made with ImpaginAI" link. For a
family product, that is the cheapest advertising there is.

**Gate for opening:** the beta runs a month with no lost album and no cross-
account access, and a deletion request has been carried out and checked.

### Stage 6. The printed book, automated

"Order this book" in the editor, one price, delivered. Until then the owner
places each order by hand.

- **Prodigi** lists a [layflat book](https://www.prodigi.com/products/books-and-magazines/layflat-photo-book/)
  with a print API: 21 × 21 and 29.7 × 29.7 cm, from £17.53 wholesale. A
  large Popsa hardcover is reported from €49, so there may be room. Delivery to Switzerland, customs and paper are **not
  confirmed**; https://github.com/zioalex/impaginai/issues/18 asks the same questions of other labs.
- Saal: no ordering API was found. It stays the choice for people who upload
  the PDF themselves.
- **We are the seller of a physical product:** returns, damaged parcels and
  complaints about print are ours. Merchants of record do not take this over;
  Paddle [excludes physical goods](https://paddle.com/support/aup/).
- Every order is validated, and the customer approves a proof before it is sent.

## Before the first stranger's photograph

Needed by stage 3, and complete before stage 5 opens. **A lawyer should check
this list;** it is written by engineers.

- Privacy policy, terms, imprint, and data-processing agreements with the host
  and the model provider. Swiss and EU rules both apply; ask whether an EU
  representative is needed.
- Say plainly that small copies of the photographs go to a model provider,
  which one, and where. Captions, dates and place names go too. EXIF is already
  removed from the copies (`phase1/annotate.py`).
- The vision pass writes a label for people who recur (`who` in
  `annotations.json`). Ask whether that counts as biometric identification.
  Do not add face recognition.
- Photographs show children and people who never agreed. No public gallery, web
  albums are unlisted links, and there is a way to report one.
- Rules for refunds and withdrawal on digital goods.
- Name: search the trademark registers for "ImpaginAI" and register the domain
  before the landing page. A web search found no conflict, which proves little.

## Risks

| Risk | Answer |
|---|---|
| The books are not good enough | Stage 1 gate. Nothing else matters until it passes. |
| Families will not pay for a file | The printed book is the main product; stage 3 asks for money first. |
| Others already sell this: PhotoBookLab offers nearly the same for $9.99 | Compete on how the book looks and on the printed result, not on the idea or the price. |
| Free users or a stolen key run up a bill | Money caps per account and per day (4.4). |
| Photographs leak | One container per album, no keys inside, short retention, outside review. |
| One person runs it all | Managed hosting, few moving parts, no phone support, limited beta places. |
| Somebody else hosts the open code | AGPL makes them publish their changes. Our advantage is the prompt tuning, print partners and trust. |

## The seller

**Einzelfirma for stage 3, GmbH before stage 5 opens to the public.** As a
private person the owner is liable with everything they own, for strangers'
photographs and for a physical product. Costs, thresholds and what a GmbH does
*not* protect against are in the
[research](../research/2026-12-25-market-hosting-company.md).

## Where we sell

Nothing technical stops us from selling to the whole world. The two products
differ in paperwork, so they open at different speeds:

| | From when the website opens | Why |
|---|---|---|
| **File** | Worldwide | A merchant of record becomes the seller and handles foreign VAT. It costs about 0.40 more per file in fees; with 19% VAT inside the 9.90, about 6.90 is left instead of 8.90. |
| **Printed book** | Switzerland, and the EU if the two conditions below are met; then others | Nobody was found who takes this over for us. A book printed in the EU for an EU customer probably needs a VAT registration in the country it ships from. |

Selling to EU customers at all, files included, also needs an EU data-protection
representative (about CHF 600 a year), and consent before a download starts so
that it cannot be returned after use. Printed books with the customer's own
photographs are generally exempt from the 14-day return.

**The printed book opens in the EU together with Switzerland** if, by then:

1. the first ten Swiss books arrived in good quality and people paid the real
   price; and
2. the yearly cost of selling books in the EU is covered by the margin on about
   50 books: roughly €700 at a price of €55, or €1,500 at €75.

Otherwise Switzerland opens first, and the EU follows once sales cover the cost.
The only figure so far, €5,000–6,000 a year from a forum post, would fail the
second condition: it is the margin on about 400 books at €55, or 170–200 at €75.
A real quote may be much lower.

Two questions settle it. Ask both during stage 3:

- **A tax adviser:** a Swiss seller has books printed in the EU and shipped to EU
  consumers. What is needed, what does it cost a year, and does one registration
  cover sales to every EU country?
- **Prodigi:** can you be the seller to the EU customer, or handle the VAT?

## Questions for the owner

None open.

## Not verified

- Competitor, lab, payment and hosting facts come from web searches on 24 and 25
  December 2026. The vendors' own pages could not be opened from the development
  sandbox. Check each before relying on it.
- Lemon Squeezy is reported to be closing: do not build on it.
- AI costs are the README's estimates. Memory was measured with small synthetic
  photographs.
