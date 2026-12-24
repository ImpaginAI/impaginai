# Plan: ImpaginAI for the public

Status: **proposed, 24 December 2026.** The "Decided" table is the owner's
answers. Everything else is a proposal, and the open questions are at the end.
Follows [`first-release.md`](first-release.md); its remaining steps are used
here, not repeated.

## Decided

| Question | Answer |
|---|---|
| How the public uses it | **All three:** the self-hosted app stays free and complete, a paid AI gateway serves it, and a website opens it to everyone. |
| What is sold | **Both:** pay once per book, or subscribe. |
| Who it is for first | **Families and travellers.** |
| What is proven today | **Nothing yet:** no real album designed by a real model, no book printed. |

## The plan in short

1. **Prove the book** with real albums and a real print. Nothing is sold before.
2. **Make it something people want to show:** better pages, a web album, a demo.
3. **Sell it by hand to ten families** before building any service.
4. **Open the gateway:** accounts, payment, metered AI. The self-hosted app is
   its first customer.
5. **Open the website** on the same accounts, payment and gateway.
6. **Sell the printed book.** Probably what families want to pay for most.

Each stage ends in a gate. If a gate fails, the next stage does not start.

## What would stop a family today

| Finding | Evidence |
|---|---|
| The pages look sparse. | The test album rendered for this plan: 39% of an average page empty, 4 of 24 pages blank, captions tiny. It is a hand-written fixture, not a model's design, so it shows the floor, not the usual result. |
| Fonts depend on the machine. | `phase0/assets/style.css` still has the TODO; the render above fell back to a generic serif. |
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

**The rule: charge only for what costs us something each time** (AI, hosting,
storage, paper). Nothing in the open-source app is removed or locked, and using
your own key or a local model stays free.

A **premium request** is a unit people understand: a *design* (the whole album
planned) or a *revision* (one comment applied). Never tokens. Failed requests
and our own schema retries are not counted.

| | Free | Book, once | Plus, yearly or monthly | Self-hosted, own key |
|---|---|---|---|---|
| Price (to test) | €0 | **€12** | **€49 a year or €7.90 a month** | €0 |
| Designs | 1 in total | 5 for that book | 40 a year / 5 a month | no limit |
| Revisions | 2 | 20 for that book | 160 a year / 20 a month | no limit |
| Planning model | the best | the best | the best | your choice |
| Preview | watermarked | clean | clean | clean |
| Print-ready PDF and cover | – | yes | every book | yes |
| Web album link | 30 days | 1 year | while subscribed | export the files |
| Photographs kept | 30 days | 90 days after export | while subscribed | on your disk |
| Family adds photos and captions | – | – | yes | – |

- **The free design uses the best planning model.** It is the sales pitch; a
  weak first book loses the customer.
- **A subscription needs a reason to exist in February.** Families make one or
  two books a year, so "more requests" alone will be cancelled. What recurs:
  a *year book* that grows month by month, albums that stay online, and
  relatives adding photographs and captions. These are new features (stage 5).
  Until they exist, sell books and offer Plus quietly.
- **Lead with the yearly price.** A monthly subscriber can make their one book
  and leave, and small payments lose more to fees.
- When a subscription ends, albums become read-only and can be downloaded for
  60 days. Books already paid for are never locked.

### Do the numbers work?

From the README's **estimates** (100 photographs, `cloud-best`): $0.24 per
design, $0.073 per revision. These were never measured on a real album; stage 1
does that. Assumes 19% VAT inside the price, a payment fee of 5% + 0.50, and
$1 = €1. Hosting and support are not included.

| | Kept after VAT and fee | AI cost if all is used | Left |
|---|---|---|---|
| Book, €12 | €8.98 | €2.67 | **€6.32** |
| Plus, €7.90 a month | €5.74 | €2.67 | **€3.08** |
| Plus, €49 a year | €38.23 | €21.33 | **€16.89** |

**The free tier is the risk.** A free user costs up to $0.39, so about 4.5% of
them must buy a book just to cover the AI. If Haiku proves good enough for
annotation and revisions, that falls to $0.15 and about 1.7%. Stage 1 tests
exactly this with `bench_model.py`.

**A PDF alone is a hard sell to families.** Printing it at Saal starts around
[€75](https://www.saal-digital.de/en/photo-book), so our €12 comes on top,
while competitors design for free and earn on the print. Hence stage 6, and
hence asking for money in stage 3 before building anything.

## Stages

Sizes are relative: S, M, L. One pull request per row.

### Stage 1. Prove it

| # | What | Size |
|---|---|---|
| 1.1 | Vendor the fonts (`first-release.md` step 3). First, because it changes every page. | S |
| 1.2 | Ten real albums on the real model, from at least five households, with their consent. Record cost, number of revisions, and "would you order this?" | owner, M |
| 1.3 | Compare model mixes on those albums: best everywhere, cheap annotation, cheap revisions. | S |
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

Ask half for €12 for the file, and half for one price for a delivered book.
This decides stage 6 for the cost of a few evenings.

**Gate:** at least 5 of 10 pay. If they pay only for the delivered book, stage
6 moves ahead of stage 5's subscription features.

### Stage 4. The gateway: accounts, payment, premium requests

A small separate service that speaks the OpenAI `/chat/completions` contract.
The app already accepts any such address with a key, so a self-hosted user picks
an "ImpaginAI" preset, pastes a key, and is done.

| # | What | Size |
|---|---|---|
| 4.1 | Accounts: sign-in by email link, no passwords. Keys can be revoked. | M |
| 4.2 | Payment through a merchant of record, which is the seller and files the VAT. | M |
| 4.3 | Metering: count designs and revisions per album; record the real cost of every call. | M |
| 4.4 | Limits: allowance per account, a daily spending cap for the whole service, and a stop switch. | S |
| 4.5 | In the app: the preset, "3 of 5 designs left", and a plain sentence when they run out. | S |

- **Allowances are also capped in money.** The contract is generic, so somebody
  will try to use the key as a cheap general-purpose model. The cap limits what
  that can cost.
- **The gateway stores no photographs and no prompts,** only counts and costs.
- The gateway chooses the model, so models change in one place.

**Gate:** a stranger subscribes, designs, cancels and is refunded without help,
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
image is contained. The price is memory per open album and a few seconds to
start; idle containers stop.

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
| 5.9 | Reasons to stay subscribed: year book, family contributions, lasting web albums. | L |

Web albums carry a small "Made with ImpaginAI" link (removable in Plus). For a
family product, that is the cheapest advertising there is.

**Gate for opening:** the beta runs a month with no lost album and no cross-
account access, and a deletion request has been carried out and checked.

### Stage 6. The printed book

"Order this book" in the editor, one price, delivered.

- **Prodigi** lists a [layflat book](https://www.prodigi.com/products/books-and-magazines/layflat-photo-book/)
  with a print API: 21 × 21 and 29.7 × 29.7 cm, from £17.53 wholesale. A
  large Popsa hardcover is reported from €49, so there may be room. Delivery to Switzerland, customs and paper are **not
  confirmed**; #18 asks the same questions of other labs.
- Saal: no ordering API was found. It stays the choice for people who upload
  the PDF themselves.
- **Physical goods need a second payment route.** Paddle
  [excludes them](https://paddle.com/support/aup/), and Stripe's managed
  service is reported to cover digital products only. We would then be the
  seller: our own VAT, returns and complaints about print.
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
| Families will not pay for a file | Stage 3 asks for money first; stage 6 is the fallback. |
| Free users or a stolen key run up a bill | Money caps per account and per day (4.4). |
| Photographs leak | One container per album, no keys inside, short retention, outside review. |
| One person runs it all | Merchant of record, few moving parts, no phone support, limited beta places. |
| Somebody else hosts the open code | AGPL makes them publish their changes. Our advantage is the prompt tuning, print partners and trust. |

## Questions for the owner

1. **Where does the service code live?** Proposed: a separate private
   repository; the album engine stays here under AGPL.
2. **Where does the website run?** Proposed: a rented server in Switzerland or
   the EU, not the homelab: a home connection should not hold strangers' family
   photographs.
3. **Who is the seller?** A private person or a company. Affects liability,
   payment sign-up and the CLA. Needed before stage 3.
4. **Are the prices right to test:** €12 a book, €49 a year, €7.90 a month?
5. **Is the printed book a goal,** with you as the seller of a physical product,
   or do we stop at the file?

## Not verified

- Competitor, lab and payment facts come from web searches on 24 December 2026.
  The vendors' own pages could not be opened from the development sandbox.
  Check each before relying on it.
- Payment: Paddle is reported at 5% + $0.50. Stripe Managed Payments is reported
  to accept Swiss sellers, at 3.5% on top of normal fees. Lemon Squeezy is
  reported to be closing: do not build on it.
- AI costs are the README's estimates.
