"""Build simple student-style Word master files for both thesis ideas."""

from pathlib import Path

from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

HERE = Path(__file__).parent


def style_doc(doc: Document) -> None:
    section = doc.sections[0]
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)
    section.left_margin = Cm(2.2)
    section.right_margin = Cm(2.2)
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)
    style.paragraph_format.space_after = Pt(6)
    style.paragraph_format.line_spacing = 1.15


def add_title(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(16)


def add_heading_simple(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(13)


def add_sub(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(11)


def add_p(doc: Document, text: str) -> None:
    doc.add_paragraph(text)


def add_bullets(doc: Document, items: list[str]) -> None:
    for item in items:
        doc.add_paragraph(item, style="List Bullet")


def build_procurement() -> Path:
    doc = Document()
    style_doc(doc)
    add_title(doc, "Thesis idea notes: Corruption risk in public tenders (using text)")
    add_p(doc, "These are my rough notes for the meeting. Not a finished proposal.")

    add_heading_simple(doc, "What is the idea?")
    add_p(
        doc,
        "When the government buys something, it publishes a tender. A tender is basically "
        "an open call: companies can apply and offer a price. Sometimes only one company "
        "applies. That can be normal, but it can also be a warning sign.",
    )
    add_p(
        doc,
        "People already look at simple numbers from tenders to spot risk. For example:",
    )
    add_bullets(
        doc,
        [
            "Was there only one bidder?",
            "Was the deadline very short?",
            "Was the tender open to everyone, or only invited companies?",
        ],
    )
    add_p(
        doc,
        "But tenders also have text. The text describes what the government wants to buy. "
        "Sometimes that text looks strangely specific - like it was written so only one "
        "company can match it. My idea is to check whether that text helps us spot risky "
        "tenders better than the simple numbers alone.",
    )

    add_heading_simple(doc, "Important honesty check")
    add_p(
        doc,
        "This idea is not brand new. A paper by Katona and Fazekas (2024) already did "
        "something very similar on Hungarian tenders. They showed that tender text can "
        "help predict single-bidder cases. So I cannot say I invented the idea.",
    )
    add_p(
        doc,
        "What could still make sense for my thesis is applying this to Italian data "
        "(ANAC), and checking whether the text still helps after we control for the "
        "usual number-based warning signs. Italy has different rules, different language, "
        "and a lot of open data. That can still be a useful student thesis, but I should "
        "be honest about the earlier work.",
    )

    add_heading_simple(doc, "Simple research questions")
    add_bullets(
        doc,
        [
            "Do tenders with very specific / strange wording get fewer bidders?",
            "If I already know the usual number-based warning signs, does the text still add anything useful?",
            "Are some regions, sectors, or contracting bodies more likely to show this pattern?",
        ],
    )

    add_heading_simple(doc, "What data would I use?")
    add_sub(doc, "Main data: ANAC (Italy)")
    add_p(
        doc,
        "ANAC is the Italian anti-corruption authority. They publish open tender data here:",
    )
    add_bullets(
        doc,
        [
            "All datasets: https://dati.anticorruzione.it/opendata/dataset",
            "2024 tenders in OCDS format: https://dati.anticorruzione.it/opendata/dataset/ocds-appalti-ordinari-2024",
            "2025: https://dati.anticorruzione.it/opendata/dataset/ocds-appalti-ordinari-2025",
            "2026: https://dati.anticorruzione.it/opendata/dataset/ocds-appalti-ordinari-2026",
            "Awards / winners: https://dati.anticorruzione.it/opendata/dataset/aggiudicazioni",
        ],
    )
    add_p(
        doc,
        "These files include both the numbers (deadline, procedure type, number of bidders) "
        "and the text description of the tender. That text field is the main thing I care about.",
    )

    add_sub(doc, "Extra data: TED (EU)")
    add_p(doc, "TED is the EU tender site. Useful if I want a wider comparison later.")
    add_bullets(
        doc,
        [
            "Easy CSV for older years (2006-2023): https://data.europa.eu/data/datasets/ted-csv",
            "Full XML downloads for newer years: https://ted.europa.eu/en/simap/xml-bulk-download",
        ],
    )

    add_heading_simple(doc, "How would I work on it? (in plain words)")
    add_bullets(
        doc,
        [
            "Download Italian tender data from ANAC.",
            "Clean it and keep the useful fields: description text, number of bidders, deadlines, procedure type, place, sector.",
            "Build simple text measures. For example: how unusual is this description compared with other tenders buying the same thing?",
            "First build a model with only the number-based warning signs.",
            "Then add the text measures and see if the model gets better at spotting single-bidder / low-competition cases.",
            "Check whether the risky text patterns cluster in certain places or sectors.",
        ],
    )
    add_p(
        doc,
        "I would mostly use Python for the text part, and standard statistical models for the comparison.",
    )

    add_heading_simple(doc, "What I would keep small at first")
    add_bullets(
        doc,
        [
            "Italy only (ANAC), not the whole EU",
            "Focus on whether text helps predict single bidding",
            "Start with simple text methods, then try stronger NLP only if needed",
        ],
    )

    add_heading_simple(doc, "Main risks")
    add_bullets(
        doc,
        [
            "The idea is already studied in Hungary, so novelty is limited unless the Italian angle is clear.",
            "We never observe corruption directly. Single bidding is only a proxy / warning sign.",
            "ANAC text may be short summaries, not the full tender documents.",
            "Tender text is mostly in Italian, so language tools need to work well in Italian.",
        ],
    )

    add_heading_simple(doc, "Papers I should mention")
    add_bullets(
        doc,
        [
            "Katona & Fazekas (2024) - text mining on Hungarian tenders: https://www.govtransparency.eu/wp-content/uploads/2024/05/Katona-Fazekas_HU_text-miningPP-corruption240417_GTIpublish240430final.pdf",
            "Fazekas & Kocsis (2020) - classic number-based corruption risk indicators in procurement",
        ],
    )

    add_heading_simple(doc, "Questions for the supervisor")
    add_bullets(
        doc,
        [
            "Is an Italian replication / extension of Katona & Fazekas still a good master's thesis topic?",
            "Should I stay only on ANAC, or also bring in TED?",
            "Do you think the text angle is still interesting enough, or should I switch to the AI-washing idea?",
            "Any papers on Italian tender text that I should read first?",
        ],
    )

    out = HERE / "Master_Notes_Procurement_Corruption.docx"
    doc.save(out)
    return out


def build_ai_washing() -> Path:
    doc = Document()
    style_doc(doc)
    add_title(doc, "Thesis idea notes: AI-washing (what companies say vs what they do)")
    add_p(doc, "These are my rough notes for the meeting. Not a finished proposal.")

    add_heading_simple(doc, "What is the idea?")
    add_p(
        doc,
        "After ChatGPT became popular, many companies started talking a lot about AI in "
        "their official reports. Some of that talk seems real: they describe products, "
        "tools, or projects. Some of it feels empty: just buzzwords.",
    )
    add_p(
        doc,
        "Regulators already care about this. In 2024, the US SEC fined companies for "
        "misleading AI claims. The nickname for this is AI-washing - saying more about AI "
        "than you actually do.",
    )
    add_p(
        doc,
        "My idea is to measure that gap. I want to look at company reports, separate "
        "real-sounding AI talk from vague talk, and then compare that with more concrete "
        "signals of AI work, like AI patents and R&D spending. After that, I can also check "
        "whether stock markets react differently to vague talk and real talk.",
    )

    add_heading_simple(doc, "Simple research questions")
    add_bullets(
        doc,
        [
            "Can I tell apart concrete AI claims and vague AI claims in company reports?",
            "Do companies that talk more about AI also show more real AI activity (patents, R&D)?",
            "Do markets react the same way to vague talk and concrete talk?",
            "Did vague AI language go down after the 2024 SEC cases?",
        ],
    )

    add_heading_simple(doc, "Why this could be a good thesis")
    add_bullets(
        doc,
        [
            "The topic is current and people outside Italy also care about it.",
            "The data is mostly free and public.",
            "It fits text mining well, which is why I want to work with Prof. Albano.",
            "It also connects to finance if we look at market reactions.",
        ],
    )

    add_heading_simple(doc, "What data would I use?")

    add_sub(doc, "1) Company report text (SEC EDGAR)")
    add_p(
        doc,
        "US-listed companies file annual reports called 10-Ks. These are free to download.",
    )
    add_bullets(
        doc,
        [
            "Search inside filings: https://efts.sec.gov/LATEST/search-index?q=%22artificial+intelligence%22&forms=10-K",
            "All filing indexes: https://www.sec.gov/Archives/edgar/full-index/",
            "Guide for downloading EDGAR data: https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data",
        ],
    )
    add_p(
        doc,
        "Practical plan: first find 10-Ks that mention AI, then download those files, then "
        "pull out the paragraphs that talk about AI.",
    )

    add_sub(doc, "2) Company numbers (R&D, revenues)")
    add_bullets(
        doc,
        [
            "SEC company facts ZIP: https://data.sec.gov/api/xbrl/companyfacts.zip",
            "Ticker to company ID map: https://www.sec.gov/files/company_tickers.json",
        ],
    )
    add_p(doc, "This is useful for things like R&D spending and company size.")

    add_sub(doc, "3) AI patents (more 'real' activity)")
    add_bullets(
        doc,
        [
            "USPTO AI Patent Dataset page: https://www.uspto.gov/ip-policy/economic-research/research-datasets/artificial-intelligence-patent-dataset",
            "Direct download area: https://data.uspto.gov/bulkdata/datasets/ECOPATAI",
            "PatentsView tables (company names, dates): https://data.uspto.gov/bulkdata/datasets/pvgpatdis",
        ],
    )
    add_p(
        doc,
        "The AI patent dataset already labels which patents look AI-related. Then I can try "
        "to match patents to companies.",
    )

    add_sub(doc, "4) Stock prices")
    add_bullets(
        doc,
        [
            "Free option: yfinance in Python - https://pypi.org/project/yfinance/",
            "Better option if UniPa has it: WRDS / CRSP",
        ],
    )

    add_sub(doc, "5) Regulation event")
    add_bullets(
        doc,
        [
            "SEC press release (18 March 2024): https://www.sec.gov/newsroom/press-releases/2024-36",
        ],
    )

    add_heading_simple(doc, "How would I work on it? (in plain words)")
    add_bullets(
        doc,
        [
            "Collect company reports that mention AI.",
            "Cut out the AI paragraphs.",
            "Label a sample myself as 'concrete' or 'vague'.",
            "Train / test simple text models and maybe an LLM-based classifier on that sample.",
            "Build company-year scores: how much AI talk, and how much of it is vague.",
            "Compare those scores with AI patents and R&D.",
            "If there is time, look at stock reactions around report dates.",
            "Also check whether vague talk changed after the 2024 SEC cases.",
        ],
    )

    add_heading_simple(doc, "What I would keep small at first")
    add_bullets(
        doc,
        [
            "Maybe only larger companies first (for example S&P 500), not every filing",
            "First answer: can I separate vague vs concrete talk, and does it match patents / R&D?",
            "Market reaction can be a second step if time allows",
        ],
    )

    add_heading_simple(doc, "Main risks")
    add_bullets(
        doc,
        [
            "Matching patents to the right company can be messy.",
            "Labeling vague vs concrete talk is partly subjective, so I need a clear coding rule.",
            "There is already growing work on AI talk, so I need a clear angle: the vague-vs-concrete split linked to patents.",
            "Downloading and cleaning lots of filings takes time.",
        ],
    )

    add_heading_simple(doc, "Papers I should mention")
    add_bullets(
        doc,
        [
            "Babina et al. (2024) - real AI activity and firm growth",
            "Hassan et al. (2019) - building firm measures from report / call text",
            "Loughran & McDonald (2011) - classic paper on text analysis of 10-Ks",
            "Giczy / Pairolero / Toole - USPTO AI patent dataset paper",
            "SEC press release 2024-36 on AI-washing cases",
        ],
    )

    add_heading_simple(doc, "Questions for the supervisor")
    add_bullets(
        doc,
        [
            "Do you think this is a better fit for a text-mining thesis than the procurement idea?",
            "Should I keep the market-reaction part, or only do text + patents / R&D?",
            "Does UniPa have WRDS access for stock data?",
            "Would it help to have a co-supervisor from finance for the market part?",
            "How careful do I need to be with hand labeling the text sample?",
        ],
    )

    out = HERE / "Master_Notes_AI_Washing.docx"
    doc.save(out)
    return out


if __name__ == "__main__":
    a = build_procurement()
    b = build_ai_washing()
    print(a)
    print(b)
