# Text Mining and Corruption Risk in Public Procurement

## The idea

Public tenders already have structured red flags - one bidder, short deadlines, closed procedures. But tenders also have text. Sometimes the description looks oddly specific, like it was written for one company. I want to check whether that text adds anything useful beyond the usual red flags.

## Questions

- Which text features of tender descriptions - specificity, unusual wording, similarity to other tenders - line up with high-risk outcomes like single bidding?
- How much does text help after controlling for the structured red flags people already use?
- Do these text signals cluster by authority, sector, or region?

## Data

- Italian ANAC open procurement data
- EU TED notices
- Structured fields: procedure type, number of bidders, deadlines, contracting authority, location

## Approach

- Build text measures from tender descriptions
- Combine them with the usual structured indicators
- Compare models with and without the text features
- I am not trying to "prove corruption" - the point is whether text improves risk screening when the true outcome is unobserved and we only have proxies

## Main risk

Corruption itself is hard to observe, so the outcome has to be a proxy, same as in existing red-flag research. The contribution is testing whether the text actually helps.
