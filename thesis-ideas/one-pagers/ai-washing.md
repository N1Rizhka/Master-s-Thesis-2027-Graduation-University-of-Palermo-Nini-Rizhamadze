# AI-Washing: Corporate AI Talk vs. Real AI Activity

**One-page outline for possible master's thesis**  
Nini Rizhamadze · MSc Data Science and Statistics · University of Palermo

## Research problem

Since late 2022, mentions of AI in company filings have risen sharply. Some firms describe concrete products and deployments; others use vague language. Regulators have started to treat misleading AI claims as a compliance issue (e.g. SEC enforcement in 2024). The open question is whether “AI talk” can be measured in a way that separates substance from rhetoric, and whether that gap matters for markets.

## Research questions

1. Can AI passages in annual reports be classified reliably as *substantive* vs. *vague*, and how do LLM-based classifiers compare with simpler text-mining baselines?
2. Do firms with more AI talk also show more real AI activity (AI patents, R&D intensity)?
3. Do markets reward vague talk as much as substantive talk?
4. Did vague AI language decline after regulatory attention to AI-washing?

## Data (public)

- SEC EDGAR full-text 10-K filings
- SEC XBRL company facts (R&D, revenues)
- USPTO Artificial Intelligence Patent Dataset / PatentsView
- Stock returns (Yahoo Finance; WRDS if available)

## Methods

Text classification of AI passages (LLM + classical baseline, validated on a hand-labelled sample); topic/embedding summaries of what firms say; panel regressions linking talk to patents/R&D; event studies around filings; difference-in-differences around enforcement episodes.

## Why it fits a thesis in this programme

Core work is **data/text mining + statistical modelling** at scale, with a clear empirical object and free data. The main risk is a crowded literature; the distinctive angle is validated substantive-vs-vague measurement tied to patent-based “substance.”