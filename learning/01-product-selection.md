# Reference product: BidMachine Exchange

Based on public pages retrieved on 2026-12-29. Pages may have changed since; the linked sources are authoritative.

Three kinds of information are kept separate:

1. **Developer documentation:** describes the protocol.
2. **Company website:** product positioning and published figures.
3. **Hypotheses:** ideas for this lab. They say nothing about what BidMachine actually does.

## Why this reference product

It is a mobile, in-app exchange with public developer documentation, so our simulator can follow a realistic request and response shape without needing private information.

## 1. Developer documentation

| Topic | What the docs say | Source |
|---|---|---|
| Auction type | First-price only | [DSP overview](https://developers.bidmachine.io/dsp/overview), [bid request spec](https://developers.bidmachine.io/dsp/bid-request/specification) |
| Protocol | OpenRTB (the industry standard for real-time bidding messages). DSP side lists 2.3 and 2.5; SSP side 2.5 | [DSP overview](https://developers.bidmachine.io/dsp/overview), [SSP overview](https://developers.bidmachine.io/sdk/ssp/overview) |
| Floor | `imp.bidfloor`, a required CPM value per impression, default 0 | [Bid request spec](https://developers.bidmachine.io/dsp/bid-request/specification) |
| Deadline | `tmax` in the request; the DSP example is 250 ms | [Bid request spec](https://developers.bidmachine.io/dsp/bid-request/specification) |
| Notifications | `nurl` (win), `lurl` (loss), `burl` (billing on impression) | [Bid response spec](https://developers.bidmachine.io/dsp/bid-response/specification) |
| Loss reasons | Codes such as below auction floor (100) and lost to higher bid (102) | [Enumerated lists](https://docs.bidmachine.io/docs/enumerated-lists-specification.md) |
| Minimum bid to win | A macro available in the loss notice only | [Macros](https://docs.bidmachine.io/docs/macros-for-bid-response.md) |
| Request fields | App, device, geo, connection type, ad format, floor, consent, session context | [Bid request spec](https://developers.bidmachine.io/dsp/bid-request/specification) |

**Simulator note:** OpenRTB versions and `tmax` values vary between pages and integrations. The lab assumes OpenRTB 2.5 concepts and a 250 ms deadline.

## 2. Company website

**Value proposition.** An SDK-first, in-app exchange that says it helps mobile publishers earn more and advertisers run more efficient campaigns using in-app signals, with transparent auctions. Sources: [home](https://www.bidmachine.com/), [ad exchange](https://www.bidmachine.com/ad-exchange).

**Users**

| User | What they want (our reading) | Source |
|---|---|---|
| App publishers | More revenue per impression, high fill, a good app experience | [Home](https://www.bidmachine.com/) |
| DSPs and agencies | Relevant, high-quality supply through efficient paths | [For DSPs](https://www.bidmachine.com/for-dsps-agencies) |
| Advertisers | Efficient campaigns | [Home](https://www.bidmachine.com/) |

**Products and formats.** Exchange, SDK, mediation, user acquisition and private marketplace. Formats include banner, interstitial, video, rewarded and native. Sources: [about](https://www.bidmachine.com/about-bidmachine), [ad exchange](https://www.bidmachine.com/ad-exchange), [private marketplace](https://www.bidmachine.com/private-marketplace).

**Scale figures.** "500+" publishers, "600M+" users, "1T+" ad requests per month ([home](https://www.bidmachine.com/)). These are company-published figures.

**Machine learning.** "ML-driven automation" and "real-time learning and optimization" ([for DSPs](https://www.bidmachine.com/for-dsps-agencies), [mediation](https://www.bidmachine.com/ad-mediation)).

## 3. Hypothetical ML use cases

| Use case | Who benefits | Decision | Label | Success measure | Main risk |
|---|---|---|---|---|---|
| **Traffic shaping (main)** | Exchange, DSPs | Send this request to this DSP or not | Valid bid received before the deadline (yes/no) | QPS saved at little or no loss of gross profit and fill | Filtered DSPs stop generating data, so the model cannot learn it was wrong |
| Dynamic floors (secondary) | Publishers, exchange | Which floor to set | Bid prices, partly unobserved | Publisher revenue per opportunity, fill rate | DSPs shade bids differently in response |
| Win-rate prediction | Exchange | Prioritize demand | Bid won (yes/no) | Calibration, gross profit | Outcome depends on competitors |
| Anomaly detection | Operations | Alert on a drop in bids or a rise in timeouts | Mostly unlabeled | Time to detect, false alarms | Alert fatigue |

## Out of scope of the public pages

Traffic-shaping controls, pricing, model details and floor-optimization rules are not covered by the pages reviewed, so everything this lab does in those areas is its own assumption.
