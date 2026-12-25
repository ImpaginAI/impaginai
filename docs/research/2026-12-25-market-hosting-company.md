# Research: who we compete with, where to host, and whether to form a company

25 December 2026, for [`docs/plans/public-launch.md`](../plans/public-launch.md).

**How far to trust this.** Everything with a link comes from web-search
summaries; the pages themselves could not be opened from the development
sandbox. Many are vendors describing themselves. Check a number on its own page
before building on it. Measurements marked *measured* were made here.

## 1. Will people pay for a design?

**Yes, but as part of a printed book. A file on its own is a thin, unproven
market.**

| Evidence | What it says |
|---|---|
| Popsa reports [$58 million revenue in 2025](https://thedeadpixelssociety.com/popsa-reports-it-has-a-great-2025/), and says it has been profitable since 2022 | Automatic design plus a printed book is a real business. The design is free; the book pays. |
| Swiss photo shops design books by hand for a flat fee: [fotocharly.ch CHF 15.50](https://www.fotocharly.ch/empfehlungen/fotobuch-gestaltungsservice), [Studio Fischlin CHF 19.80](https://studiofischlin.meinfotohaendler.ch/ch/fotobuch-gestaltungsservice), each plus about CHF 5 for file preparation and the print | The best evidence for us: a local price for "design it for me", **always sold with the book.** |
| [CEWE's design service](http://www.fotobuchberater.de/fotobuch-ratgeber/249/ein-fotobuch-vom-profi-gestalten-lassen-dienstleister-im-test.html): €70.92 for a 30 × 30 book, design, print and delivery | Same. The reviewer missed being able to talk to the designer; our plain-language revisions answer that. |
| [Shutterfly](https://support.shutterfly.com/s/article/make-my-book-guidance-and-faqs) has people design the book for free, with no obligation to buy (US) | A large printer gives design away to sell paper. |
| Wedding albums: [PikPerfect $0.95 a page](https://www.pikperfect.com/album-design-service), [a freelancer $129 a book](https://adriennefletcher.com/photo-book-design-services/) | People pay far more when the event matters. |
| About half of photo-book buyers in 2008 [left at least one book unfinished](https://worldofphoto.com/growth-in-the-photo-book-market-below-potential/) | The problem is real. The figure is old, and nothing newer was found. |

No survey was found on what families would pay for a design alone. Only our own
test can answer that (stage 3 of the plan).

## 2. The real competitors

### Closest: AI design, file or link, no lab of their own

| | Price | Note |
|---|---|---|
| [PhotoBookLab](https://photobooklab.com/) | Free up to 12 photos; $9.99 per album; $19 a month | **Nearly our exact idea:** tell the story, AI lays it out, PDF for any printer. |
| [CoffeeTablePhotobooks](https://coffeetablephotobook.com/) | from $7.99 per book | Print-ready PDF, 25 × 25 cm. |
| [Pianyu](https://dev.to/pianyubook/i-built-a-photo-book-generator-that-turns-your-phones-photo-pile-into-a-printed-book-mia) | $19 per photo book | First five pages free. |
| [PhotoBookMaker.ai](https://photobookmaker.ai/) | $5 digital, from $25 printed | Preview free. |

They show that the idea is easy to copy and where the price sits: **$8–20 for a
file**. No independent reviews or customer numbers were found for any of them,
so they do not show that people buy.

### Biggest: free design, paid print

| | Printed price | Strength |
|---|---|---|
| Popsa | large hardcover from €49 | Picks photos and removes duplicates on the phone. |
| [Mixbook](https://petapixel.com/2026/06/11/mixbook-story-mode-lets-you-describe-how-you-want-a-photo-book-to-look/) | $40–130 | Story Mode: describe the book in words. |
| [Journi](https://www.journiapp.com/l/photo-books/) | from about $20 | Trips, automatic maps, layflat. |
| [Once Upon](https://onceupon.photo/en-us/photobooks) | from $21 | Families. |
| [ifolor](https://www.ifolor.ch/fotobuecher), [CEWE](https://www.cewe.ch/de/fotobuch.html) (also at Migros) | ifolor from CHF 27.95, CEWE from CHF 13.95 | Known by every Swiss family, but you do most of the design. |
| [Chatbooks](https://store.chatbooks.com/lp/monthbooks-sc-welcome-offer) | $15 a month | **The only consumer subscription found, and what recurs is a printed book.** |

### What follows

1. **Lead with the printed book, design included.** Sell the file as the
   smaller option for people who want their own lab.
2. **Do not open with a subscription.** Nobody was found selling families a
   design subscription without paper. If one comes later, it should include
   printed books.
3. **We cannot win on price** against ifolor or CEWE, nor on photo picking
   against Popsa. We can win on looking designed, on the customer's own words,
   and on revising by simply saying what is wrong.
4. **Another route worth one conversation:** Swiss photo shops do this work by
   hand. They might pay for a tool that does it in minutes.

## 3. Free models for free users

| | Verdict |
|---|---|
| Google's free Gemini tier | **Not allowed.** For users in Switzerland, the EEA and the UK its terms are reported to [permit paid services only](https://www.zerolimitai.com/free-llm-api/gemini). |
| OpenRouter `:free` models | **No.** One account shares [50 requests a day, or 1,000 after buying $10 of credit](https://openrouter.ai/pricing). Some providers behind them [may keep and train on what they receive](https://www.experientiallabs.ai/blog/openrouter-free-models), which is not acceptable for family photographs. The list also shrinks without notice. |
| **Cheap paid models** | **Yes.** `presets/cloud-cheap.yaml` is estimated at $0.02 for a whole album with three revisions. Practically free, under a paid contract. The data terms of the chosen provider still need checking. |

A good design needs the strong model once: about $0.14 for the planning call.
So a free account gets **one design by the best model, then two more and ten
revisions by the cheap one**. That costs about $0.20 per free user if all of it
is used ($0.34 with two best-model designs). Whether the cheap model is good
enough to show is what the first real albums must tell.

## 4. Hosting

### What the program needs (*measured*)

On this container, with the 22 synthetic photographs:

| | Memory | Time |
|---|---|---|
| Editor open, nothing happening | about 60 MB (290 MB while starting) | – |
| Rendering the proof | 380 MB at peak | 8 s |
| Rendering the print file | 500 MB at peak | 8 s |

Real phone photographs are larger; measure again with a real album. The lesson
holds: **open albums are cheap and rendering is short**, so rendering belongs in
a separate job. An 8 GB machine could hold dozens of open albums and render two
books at a time.

### Options

| | Rough cost a month | For | Against |
|---|---|---|---|
| **[Exoscale](https://www.eucloudcost.com/providers/exoscale/)**, managed Kubernetes | from about €91 for three nodes; control plane free without SLA | Swiss, with a **Zurich** zone; S3 storage | Fewer ready-made services than Azure |
| **[Infomaniak](https://www.eucloudcost.com/providers/infomaniak/)**, managed Kubernetes | about €60 for three nodes of 4 vCPU / 8 GB with load balancer; control plane free | Cheapest; Swiss (Geneva) | One [review](https://www.eucloudcost.com/blog/infomaniak-cluster/) reports very slow disks and nodes that fail to start |
| **Azure AKS**, Switzerland North | about [$77 per 2 vCPU / 8 GB node](https://www.devzero.io/instances/azure/Standard_B2ms), so $154 for two, plus load balancer and storage | Zurich; the owner already runs another project on Azure | Two to three times the price; US company, which matters for a privacy promise |
| **Azure Container Apps** | near zero while empty: [180,000 vCPU-seconds free a month](https://containerapps.azure.com/docs/containerapps/faq) | Nothing to operate, scales to zero | Its isolated sessions appear to keep [no files](https://learn.microsoft.com/en-us/azure/container-apps/sessions-custom-container), and an album *is* files; ties us to Azure |
| **[Hetzner](https://www.eucloudcost.com/providers/hetzner/)**, own k3s | about €8.50 per 4 vCPU / 8 GB server | Cheapest per GB | Germany or Finland; you run Kubernetes yourself; prices rose twice in 2026 |

### Recommendation

**Exoscale in Zurich, on standard Kubernetes only.** "Your photographs stay in
Zurich, with a Swiss company" is worth more to families than the €30 a month
Infomaniak saves. Keep Infomaniak as the second choice, and spend one day
running the existing image on both before deciding.

- Use only plain Kubernetes, S3 storage and Postgres, so moving is a day's work
  and Azure stays possible.
- **Nothing is needed before stage 4.** The gateway fits on one small node.
- Cost per book is not the problem: at €91 a month, about four printed books
  cover it. Scale is not the problem either. Time to run it is, so prefer
  managed over cheap.

## 5. Private person or company, in Zurich

**Start as a sole proprietorship (*Einzelfirma*) for the ten hand-made books.
Form a GmbH before the website opens to the public.**

| | Einzelfirma | GmbH |
|---|---|---|
| Liability | **Unlimited, with your private assets** | The company's assets |
| Capital | none | [CHF 20,000](https://magicheidi.ch/gmbh-gruenden-schweiz), usable by the company |
| Set-up | almost nothing | about [CHF 1,000 to 8,500](https://pfeffersack.ch/blog/was-kostet-gmbh-gruendung-schweiz), with a notary |
| Running it | simple accounts | full accounts, separate tax return |

**The reasons for a GmbH are concrete here:** you will store strangers' family
photographs, sell a physical product, and sign contracts with a lab and a model
provider. A leak or a dispute as a private person reaches your savings. It also
makes it possible to take a partner, or to sell the business.

**What a GmbH does not do:** data-protection fines, up to CHF 250,000, are aimed
at the [responsible person, not the company](https://www.pwc.ch/de/insights/regulierung/verletzungen-schutz-personendaten.html),
for deliberate breaches, and are reported not to be insurable. Doing privacy
properly is the only protection.

**Thresholds to know**

- Income tax: from the first franc.
- AHV: as a side activity next to a job, up to about
  [CHF 2,500 profit a year](https://pfeffersack.ch/lexikon/nebenerwerb) is
  charged only on request. Above that, register with SVA Zürich.
- VAT and commercial register: from
  [CHF 100,000 a year](https://fidulo.ch/ratgeber/mwst-pflicht-schweiz),
  worldwide turnover for VAT.
- If you are employed, read your contract first: side businesses may need
  consent, and some contracts claim software you write.

**Start by selling only in Switzerland.** Below CHF 100,000 that should mean no
VAT, and it avoids EU consumer VAT, the
[EU data-protection representative](https://www.sidd.swiss/en/services/eu-representative)
(about CHF 600 a year) and EU product-safety paperwork until the product has
proven itself. Import tax on books printed abroad needs checking.

An hour with a fiduciary (*Treuhänder*) and an hour with a lawyer should confirm
this section before stage 3.
