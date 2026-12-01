# Text Mining and Corruption Risk in Public Procurement

**One-page outline for possible master's thesis**  
Nini Rizhamadze · MSc Data Science and Statistics · University of Palermo

## Research problem

Public procurement is a major channel for corruption risk. Standard “red flags” use structured fields (single bidder, short deadlines, non-open procedures). Tender notices also contain free text. The open question is whether that text carries additional signal about risk — for example descriptions that look unusually tailored to one supplier — beyond the structured indicators already used in the literature.

## Research questions

1. Which textual features of tender descriptions (specificity, atypical wording, similarity to other tenders) predict high-risk outcomes such as single bidding?
2. How much does text add after controlling for established structured red flags?
3. Do text-based risk signals cluster by contracting authority, sector or region?

## Data (public)

- Italian ANAC open procurement data
- EU Tenders Electronic Daily (TED)
- Structured fields for procedure type, number of bidders, deadlines, contracting authority, location

## Methods

Text similarity and specificity measures on tender descriptions; classical text mining / embeddings for representation; statistical models of single-bidder and related outcomes with structured controls; comparison of models with and without text features. The goal is not to “prove corruption,” but to test whether text improves risk screening relative to structured indicators alone.

## Why it fits a thesis in this programme

The work sits at the intersection of **text mining and applied statistical modelling**, with large open administrative data. The main risk is that true corruption is unobserved, so outcomes are proxies (as in existing red-flag research). The contribution is testing whether tender text adds predictive value beyond those proxies.