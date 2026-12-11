# Master File: Text Mining and Corruption Risk in Public Procurement

## 1. The idea in one paragraph

Public procurement red flags today are based on structured fields - single bidder, short deadlines, non-open procedures. But tender notices also contain free-text descriptions, and sometimes that text looks oddly specific, as if it was written for one company. This thesis tests whether text features of tender descriptions add predictive value for corruption risk beyond the structured indicators already used in the literature. The point is not to "prove corruption" - it's to check whether text improves risk screening when the true outcome is unobserved and we only have proxies like single bidding.

---

## 2. Research questions

1. Which textual features of tender descriptions (specificity, unusual wording, similarity to other tenders by the same authority) predict high-risk outcomes like single bidding?
2. How much does text add after controlling for established structured red flags?
3. Do text-based risk signals cluster by contracting authority, sector, or region?
4. Can embeddings or topic models reveal categories of "suspicious" tender language that structured fields miss entirely?

---

## 3. Why it matters

- Procurement is the single largest channel for corruption risk in Italy and the EU. Italy's National Recovery and Resilience Plan (PNRR) channels billions through procurement.
- ANAC, the Italian anti-corruption authority, already publishes structured red-flag indicators. Adding text analysis is a natural next step they haven't taken.
- The EU's Single Market Scoreboard tracks procurement competition. Text-based tools could feed directly into that monitoring.
- Fazekas and Kocsis (2020, *British Journal of Political Science*) built the standard framework for structured red flags. Testing whether text adds value on top of their approach is a clear, citable contribution.

---

## 4. Data sources

### Primary: ANAC open data (Italian procurement)

| What | URL | Format | Size |
|---|---|---|---|
| **Main portal** (all datasets) | https://dati.anticorruzione.it/opendata/dataset | CSV, JSON | Millions of records |
| **OCDS format 2024** (tenders above 40k EUR) | https://dati.anticorruzione.it/opendata/dataset/ocds-appalti-ordinari-2024 | JSON monthly dumps | Contains `tender/description` text field |
| OCDS 2025 | https://dati.anticorruzione.it/opendata/dataset/ocds-appalti-ordinari-2025 | JSON | Same structure |
| OCDS 2026 | https://dati.anticorruzione.it/opendata/dataset/ocds-appalti-ordinari-2026 | JSON | Same structure |
| Awards (aggiudicazioni) | https://dati.anticorruzione.it/opendata/dataset/aggiudicazioni | CSV, JSON | Number of bidders, winning price, etc. |
| Contracting authorities registry | https://dati.anticorruzione.it/opendata/dataset | CSV | Filter for "stazioni appaltanti" |

**Key fields in OCDS JSON:**
- `tender/description` - the free text (this is the main input)
- `tender/procurementMethodDetails` - procedure type
- `tender/value/amount` - contract value
- `tender/tenderPeriod/startDate` and `endDate` - deadlines
- `awards/suppliers` - who won
- `buyer/name` and `buyer/id` - contracting authority

**Download pattern for monthly OCDS dumps:**
```
https://dati.anticorruzione.it/opendata/download/dataset/ocds/filesystem/bulk/2024/01.json
```
Replace year and month number.

### Secondary: EU TED (EU-wide procurement)

| What | URL | Format | Notes |
|---|---|---|---|
| **TED CSV subset** (2006-2023) | https://data.europa.eu/data/datasets/ted-csv | CSV | Easiest to work with. Structured fields only - no tender text. Good for structured-only baseline. |
| **TED XML bulk** (2024+) | https://ted.europa.eu/en/simap/xml-bulk-download | XML | Has full text. Monthly: `https://ted.europa.eu/packages/monthly/2025-1` |
| TED search API | https://ted.europa.eu/en/simap/developers-corner-for-reusers | REST API | For targeted queries |

### Supporting

| What | URL |
|---|---|
| CPV codes (what's being bought) | Included in both ANAC and TED data |
| NUTS codes (where) | Included in TED; ANAC has province |
| ISTAT municipality data | https://www.istat.it/it/archivio/6789 |

---

## 5. Methods

### Text features to extract from tender descriptions

- **Specificity score** - how unusual is this description compared to other tenders for the same CPV code? (TF-IDF cosine distance from the centroid of same-category tenders)
- **Tailoring indicators** - mentions of brand names, very precise technical specs, unusual length
- **Similarity to past tenders by the same authority** - does this authority keep issuing near-identical tenders? (pairwise cosine similarity)
- **Topic model** - what is the tender about beyond the CPV code? (LDA or BERTopic)
- **Embedding-based outlier detection** - tenders that sit far from their CPV cluster in embedding space

### Statistical models

| Step | Method |
|---|---|
| Outcome variable | Single bidding (binary); also: number of bidders, price premium over estimate |
| Structured-only baseline | Logistic regression with Fazekas-Kocsis red flags (procedure type, deadline length, contract value, framework agreement, etc.) |
| Text-augmented model | Same model + text features |
| Comparison | Likelihood ratio test, AUC comparison, McFadden pseudo-R² |
| Clustering | Do text-risk signals cluster by authority, sector, region? Mixed-effects models with authority random intercepts |
| Robustness | Different text representations (TF-IDF, embeddings, topic proportions); different outcome proxies |

### Tools

- Python: `pandas`, `scikit-learn`, `sentence-transformers`, `gensim` or BERTopic
- For scale: DuckDB or Spark if the OCDS dumps are very large
- R: for mixed-effects models (`lme4`), if preferred

---

## 6. Scope decisions for the meeting

| Narrower (safer) | Wider (more ambitious) |
|---|---|
| Italy only, ANAC OCDS data, 2020-2024 | Italy + EU comparison via TED |
| Single bidding as the only outcome | Multiple outcomes: single bidding, price premium, deadline compression |
| TF-IDF text features only | TF-IDF + embeddings + topic models |
| Cross-sectional | Panel: same authority over time |

Recommendation: start narrow (Italy, ANAC, single bidding, TF-IDF), then extend if time allows.

---

## 7. Fit with the programme

| Course | How it connects |
|---|---|
| Data and Text Mining | Core of the thesis: text representation, similarity, topic models |
| Big Data | Processing millions of procurement records |
| Statistical Models and Machine Learning | Logistic regression, model comparison, mixed-effects models |
| Advanced Models for Complex Data | Clustered/hierarchical data (tenders within authorities within regions) |

---

## 8. Possible co-supervisors

- **Davide Piacentino** - economic statistics, regional analysis
- **Ornella Giambalvo** - social statistics, survey and administrative data

---

## 9. Key references

- Fazekas, M. & Kocsis, G. (2020). Uncovering high-level corruption: Cross-national objective corruption risk indicators using public procurement data. *British Journal of Political Science*, 50(1), 155-181. https://doi.org/10.1017/S0007123417000461
- Fazekas, M. & Tóth, B. (2016). From corruption to state capture: A new analytical framework with empirical applications from Hungary. *Political Research Quarterly*, 69(2), 320-334.
- Gallego, J., Rivero, G. & Martinez, J. (2021). Preventing rather than punishing: An early warning model of malfeasance in public procurement. *International Journal of Forecasting*, 37(1), 360-377.
- OECD (2016). Preventing corruption in public procurement. https://www.oecd.org/gov/ethics/Corruption-Public-Procurement-Brochure.pdf
- Gentzkow, M., Kelly, B. & Taddy, M. (2019). Text as data. *Journal of Economic Literature*, 57(3), 535-574.

---

## 10. Timeline sketch

| When | What |
|---|---|
| March-April 2027 | Download and explore ANAC data; build text pipeline; literature review |
| May-June 2027 | Extract text features; build structured baseline; run augmented models |
| July 2027 | Robustness checks; clustering analysis; optional EU extension |
| August-September 2027 | Writing |
| October 2027 | Defence |

---

## 11. Questions to ask the supervisor

- Does the department have any existing contacts at ANAC?
- Is the scope (Italy only, single bidding) right for a master's thesis, or should it be wider?
- Would a co-supervision with Piacentino or Giambalvo make sense?
- Are there other procurement text-mining papers I should know about?
- Language: most ANAC tender descriptions are in Italian. Is multilingual analysis expected, or is Italian-only fine?
