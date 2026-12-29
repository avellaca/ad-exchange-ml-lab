# Assumptions

Status: proposed, before any simulator exists. **All data will be synthetic.** Each item is marked **[Public]** (from public documentation, see [product notes](../learning/01-product-selection.md)) or **[Assumption]** (chosen by us).

## Exchange and auction

- [Public] First-price auction; floors and bids in CPM; requests follow OpenRTB; a `tmax` deadline applies.
- [Assumption] Currency is USD only.
- [Assumption] One impression per request.
- [Assumption] Every won auction becomes a billable impression (no render failures) in the first version.
- [Assumption] One flat take rate. The value is an open decision.

## Traffic-shaping target

`y = 1` if, for a given request and DSP, a **valid** bid is received **within the deadline**; otherwise `y = 0`.

- [Assumption] **Valid** means: well-formed, price at or above the floor, and passing block rules (advertiser, category, creative).
- [Assumption] **Within the deadline** means response latency ≤ `tmax`. Late bids are negatives.
- [Assumption] No-bids, timeouts and invalid bids are all `y = 0`, but the reason is stored separately for diagnostics.
- [Assumption] Only information available before sending the request may be a feature. Response latency of the current request is not; past latency of the DSP is.

## Data

- [Assumption] Start with about 100,000 auction opportunities. Request-DSP rows are roughly that times the number of DSPs. Scale only if a question needs it.
- [Assumption] The first dataset logs full fan-out (every eligible DSP receives every request). Real exchanges rarely have this; after shaping, outcomes of skipped pairs are never observed.
- [Assumption] DSP behavior is generated from rules we write, plus seeded noise.

## Limitations

- A model can only rediscover patterns that we put into the simulator. Good scores do not show the approach works in reality.
- DSPs do not react to our policy unless we simulate it: no budget pacing or learning by bidders in the first version.
- Serving cost per request is invented, so gross-profit results depend on it. Report sensitivity to it.

## Secondary exercise: dynamic floors

Separate from traffic shaping.

- [Assumption] The simulator knows each DSP's underlying value; the floor model may **not** use it, only what an exchange could log.
- [Assumption] In the first version DSPs do not change their shading when floors change.
- Limitation: bids below the floor may never be observed (censored data).
- Limitation: ignoring DSP reaction is likely to make gains look larger than they would be.
- Limitation: results are valid only inside the simulator.

## Open decisions

| Decision | Stage | Starting suggestion |
|---|---|---|
| Number of DSPs and how they differ | Simulator | 8 DSPs with distinct preferences and latency |
| Request fields to simulate | Simulator | format, app category, country, OS, connection, floor, time |
| `tmax` value | Simulator | 250 ms, following the public DSP example |
| Take rate and serving cost | Simulator | to be agreed; vary them in sensitivity checks |
| Exploration share | Features | 5% of traffic |
| Acceptable gross-profit and fill loss | Evaluation | to be agreed before seeing results |
| Floor objective and guardrails | Floors | to be agreed |
