# AI-Washing: Corporate AI Talk vs. Real AI Activity

## The idea

Companies talk about AI a lot in their filings. Some of that talk is concrete - products, deployments, real use. Some of it is vague. Regulators have already started fining firms for misleading AI claims. I want to measure that gap: what companies say vs what they actually do.

## Questions

- Can I separate substantive AI claims from vague ones in annual reports, and do LLMs do this better than simpler text methods?
- Do companies that talk more about AI also show more real AI activity - patents, R&D?
- Do markets reward vague talk the same as real talk?
- Did the language change after regulators started paying attention?

## Data

- SEC EDGAR 10-K filings
- SEC company facts for R&D and revenues
- USPTO AI patent data
- Stock prices

## Approach

- Pull AI-related passages from filings
- Classify them as substantive or vague, and check the classification against a sample I label myself
- Link the talk scores to patents and R&D
- Look at market reactions around filings
- Compare before and after enforcement actions

## Main risk

There is already work on AI talk in markets. The part I care about is measuring substance vs vagueness carefully and connecting it to patents, not just counting how often companies say "AI".
