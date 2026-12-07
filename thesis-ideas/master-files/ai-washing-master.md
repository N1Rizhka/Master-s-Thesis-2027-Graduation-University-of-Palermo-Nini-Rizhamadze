# Master File: AI-Washing — Corporate AI Talk vs. Real AI Activity

## 1. The idea in one paragraph

Companies talk about AI constantly in their annual reports. Some describe real products and deployments; others sprinkle in vague language about "leveraging AI." Regulators have started fining firms for misleading AI claims (the SEC fined Delphia and Global Predictions in March 2024). This thesis measures the gap between what companies *say* about AI in their filings and what they *do* (AI patents, R&D spending), and tests whether markets reward vague talk the same as substantive talk. The distinctive part is validating the substantive-vs-vague classification against a hand-labelled sample and connecting it to patent-based real activity, not just counting how often companies say "AI."

---

## 2. Research questions

1. Can AI passages in annual reports be classified reliably as *substantive* (specific products, numbers, deployments) vs. *vague* ("we are exploring AI opportunities")? How do LLM-based classifiers compare with simpler text methods?
2. Do companies with more AI talk also show more real AI activity - patents, R&D intensity?
3. Do markets reward vague talk the same as substantive talk? Does vague talk predict worse performance later?
4. Did vague AI language decline after the SEC's March 2024 enforcement actions against AI-washing?

---

## 3. Why it matters

- The "AI bubble" question is one of the most discussed topics in markets right now.
- The SEC has made AI-washing an enforcement priority. The EU AI Act also creates disclosure obligations.
- Hassan et al. (2019, *QJE*) showed that firm-level text measures from filings predict real outcomes. Applying that approach to AI claims is timely and citable.
- Babina et al. (2024, *JFE*) measured real AI investment from patents and job postings, but didn't compare it to what companies *say*. That gap is the thesis.
- The method generalises: the same framework works for greenwashing, crypto hype, or any buzzword cycle.

---

## 4. Data sources

### Filing text: SEC EDGAR

| What | URL | Format | Notes |
|---|---|---|---|
| **Full-text search API (EFTS)** | https://efts.sec.gov/LATEST/search-index?q=%22artificial+intelligence%22&forms=10-K | JSON | Search for AI mentions inside 10-K filings directly. Good for identifying which filings to download. |
| **Full index** (browse all filings) | https://www.sec.gov/Archives/edgar/full-index/ | Index files | Filter `form.idx` for 10-K rows, then download each filing. Rate limit: 10 requests/second. |
| **Quarterly index example** | https://www.sec.gov/Archives/edgar/full-index/2024/QTR1/form.idx | Text | Lists every filing in that quarter with CIK, company name, form type, date, path. |
| **EDGAR company search** | https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&type=10-K | HTML | Manual lookup by company. |
| **Accessing EDGAR data guide** | https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data | - | Official documentation on rate limits and paths. |

**Practical approach:**
1. Use EFTS to find 10-Ks that mention "artificial intelligence", "machine learning", "AI" etc.
2. Download those filings.
3. Extract the paragraphs around AI mentions.
4. Classify each paragraph as substantive or vague.

### Structured financials: SEC XBRL

| What | URL | Format | Notes |
|---|---|---|---|
| **Company facts bulk ZIP** | https://data.sec.gov/api/xbrl/companyfacts.zip | JSON (one file per company) | Contains `ResearchAndDevelopmentExpense`, `Revenues`, `Assets`, etc. for every filer. |
| Company facts API (single company) | `https://data.sec.gov/api/xbrl/companyfacts/CIK{number}.json` | JSON | Replace `{number}` with zero-padded CIK. |
| Company tickers to CIK mapping | https://www.sec.gov/files/company_tickers.json | JSON | Maps ticker symbols to CIK numbers. |

### Real AI activity: USPTO patents

| What | URL | Format | Size |
|---|---|---|---|
| **AI Patent Dataset (AIPD 2023)** | https://www.uspto.gov/ip-policy/economic-research/research-datasets/artificial-intelligence-patent-dataset | CSV or Stata | 764 MB (CSV). Classifies 15.4M US patents (1976-2023) as AI or not, with 8 sub-categories (ML, NLP, vision, speech, etc.). |
| Direct download page | https://data.uspto.gov/bulkdata/datasets/ECOPATAI | CSV, DTA | Same data, alternative download path. |
| **PatentsView** (assignee names, dates, CPC codes) | https://data.uspto.gov/bulkdata/datasets/pvgpatdis | TSV | Join to AIPD by patent number to get assignee (company) names and filing dates. |
| PatentsView transition guide | https://data.uspto.gov/support/transition-guide/patentsview | - | Documentation for the new data portal. |

**Linking patents to companies:** PatentsView `g_assignee_disambiguated` table has cleaned assignee names. Match to EDGAR filers by name or use the EDGAR-PatentsView crosswalk if available.

### Stock prices

| What | URL | Notes |
|---|---|---|
| **yfinance** Python package | https://pypi.org/project/yfinance/ | `pip install yfinance`. Free. Daily prices, splits, dividends. |
| WRDS/CRSP | Access through university if available | More reliable for event studies. Check if UniPa has WRDS access. |

### SEC enforcement actions (for RQ4)

| What | URL | Date |
|---|---|---|
| SEC press release on Delphia and Global Predictions | https://www.sec.gov/newsroom/press-releases/2024-36 | 18 March 2024 |

---

## 5. Methods

### Text pipeline

1. **Identify AI-relevant filings** using EFTS full-text search
2. **Extract AI passages** - paragraphs within 10-Ks that mention AI/ML keywords
3. **Classify each passage** as substantive or vague:
   - **LLM classifier** (zero-shot and few-shot prompting)
   - **Fine-tuned transformer** (e.g. FinBERT or a small model fine-tuned on your labels)
   - **TF-IDF + logistic regression baseline**
   - All checked against ~1,000 passages you label by hand
4. **Aggregate to firm-year level**: share of substantive vs. vague AI talk, total AI mention intensity

### Measuring real AI activity

- Count of AI patents per firm-year (from AIPD, matched via PatentsView assignee)
- R&D intensity (R&D / revenue, from XBRL)
- Optional: AI job postings from public datasets

### Statistical analysis

| Step | Method |
|---|---|
| Talk vs. substance | Panel regression: AI patent count ~ AI talk score + controls (size, industry, year) |
| Market reaction | Event study: abnormal returns around 10-K filing date, split by substantive vs. vague talk |
| Long-run performance | Calendar-time portfolios or buy-and-hold abnormal returns, sorted by talk-substance gap |
| Regulation effect | Difference-in-differences: vague talk before vs. after March 2024, comparing high-vague vs. low-vague firms |
| Classification validation | Precision, recall, F1 on hand-labelled test set; inter-annotator agreement if a second labeller is available |

### Tools

- Python: `sec-edgar-downloader` or custom scripts, `transformers`, `scikit-learn`, `pandas`, `yfinance`
- R: `fixest` for panel regressions with high-dimensional fixed effects
- DuckDB for fast local queries on large filing text

---

## 6. Scope decisions for the meeting

| Narrower (safer) | Wider (more ambitious) |
|---|---|
| RQ1 + RQ2 only: classification + patent comparison | All four RQs including market reaction and regulation |
| S&P 500 firms only | All EDGAR 10-K filers |
| 2020-2024 filings | 2018-2026 (captures pre-AI-hype baseline) |
| LLM + TF-IDF classifiers only | Add fine-tuned transformer |

Recommendation: start with S&P 500, 2020-2024, RQ1+RQ2. Add market analysis (RQ3) if time allows. RQ4 (regulation) is a natural extension but can be cut.

---

## 7. Fit with the programme

| Course | How it connects |
|---|---|
| Data and Text Mining | Core: text classification, topic models, embeddings |
| Statistical Models and Machine Learning | Panel regressions, classification validation |
| Big Data | Processing thousands of full-text filings |
| Statistical Models for Volatility in Finance | Event studies, abnormal returns (if RQ3 is included) |

---

## 8. Possible co-supervisors

- **Andrea Cipollini** - financial econometrics, market reactions
- **Erasmo Vassallo** - volatility models, financial statistics

A co-supervisor from finance would be especially useful if the thesis includes the market-reaction part (RQ3).

---

## 9. Key references

- Babina, T., Fedyk, A., He, A. & Hodson, J. (2024). Artificial intelligence, firm growth, and product innovation. *Journal of Financial Economics*, 151, 103745. https://doi.org/10.1016/j.jfineco.2023.103745
- Giczy, A.V., Pairolero, N.A. & Toole, A.A. (2022). Identifying artificial intelligence (AI) invention: A novel AI patent dataset. *Journal of Technology Transfer*, 47, 476-505. https://doi.org/10.1007/s10961-021-09900-2
- Hassan, T.A., Hollander, S., van Lent, L. & Tahoun, A. (2019). Firm-level political risk: Measurement and effects. *Quarterly Journal of Economics*, 134(4), 2135-2202. https://doi.org/10.1093/qje/qjz021
- Loughran, T. & McDonald, B. (2011). When is a liability not a liability? Textual analysis, dictionaries, and 10-Ks. *Journal of Finance*, 66(1), 35-65.
- Gentzkow, M., Kelly, B. & Taddy, M. (2019). Text as data. *Journal of Economic Literature*, 57(3), 535-574.
- US Securities and Exchange Commission (2024). SEC charges two investment advisers with making false and misleading statements about their use of artificial intelligence. Press release 2024-36. https://www.sec.gov/newsroom/press-releases/2024-36

---

## 10. Timeline sketch

| When | What |
|---|---|
| March-April 2027 | Download 10-Ks; build text extraction pipeline; hand-label ~1,000 passages; literature review |
| May-June 2027 | Train and validate classifiers; match firms to patents via PatentsView; run RQ1+RQ2 |
| July 2027 | Market analysis (RQ3) if in scope; robustness checks |
| August-September 2027 | Writing |
| October 2027 | Defence |

---

## 11. Questions to ask the supervisor

- Which scope makes sense: just the classification + patent comparison (RQ1+RQ2), or should I include market reactions (RQ3)?
- Does UniPa have WRDS access for stock price data, or should I plan on yfinance only?
- Would a co-supervision with Cipollini or Vassallo be useful for the finance parts?
- The classification validation requires hand-labelling ~1,000 passages. Is there a standard way to handle this in the department (e.g. a second labeller for inter-annotator agreement)?
- Are there other text-and-finance papers from the department I should build on?
- Language: all filings are in English. Is that fine, or should there be an Italian component?
