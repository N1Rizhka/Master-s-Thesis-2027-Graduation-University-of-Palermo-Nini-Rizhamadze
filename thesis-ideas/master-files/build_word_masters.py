"""Build simple student-style Word notes with boxed English descriptions."""

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

HERE = Path(__file__).parent


def style_doc(doc: Document) -> None:
    section = doc.sections[0]
    section.top_margin = Cm(1.8)
    section.bottom_margin = Cm(1.8)
    section.left_margin = Cm(2)
    section.right_margin = Cm(2)
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)
    style.paragraph_format.space_after = Pt(4)
    style.paragraph_format.line_spacing = 1.15


def set_cell_shading(cell, hex_color: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), hex_color)
    shd.set(qn("w:val"), "clear")
    tc_pr.append(shd)


def set_cell_border(cell, color: str = "1D2B44") -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "12")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)
        borders.append(el)
    tc_pr.append(borders)


def add_title(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(16)
    run.font.color.rgb = RGBColor(0x1D, 0x2B, 0x44)


def add_intro(doc: Document, text: str) -> None:
    p = doc.add_paragraph(text)
    for run in p.runs:
        run.italic = True
        run.font.color.rgb = RGBColor(0x55, 0x55, 0x55)


def add_box(doc: Document, title: str, body_lines: list[str], bullets: list[str] | None = None) -> None:
    table = doc.add_table(rows=1, cols=1)
    table.autofit = True
    cell = table.cell(0, 0)
    set_cell_border(cell)
    set_cell_shading(cell, "F7F8FA")

    # Clear default empty paragraph content carefully
    cell.text = ""
    title_p = cell.paragraphs[0]
    title_run = title_p.add_run(title)
    title_run.bold = True
    title_run.font.size = Pt(12)
    title_run.font.color.rgb = RGBColor(0x1D, 0x2B, 0x44)
    title_p.paragraph_format.space_after = Pt(6)

    for line in body_lines:
        p = cell.add_paragraph(line)
        p.paragraph_format.space_after = Pt(6)
        for run in p.runs:
            run.font.size = Pt(11)

    if bullets:
        for item in bullets:
            p = cell.add_paragraph(item, style="List Bullet")
            p.paragraph_format.space_after = Pt(2)
            for run in p.runs:
                run.font.size = Pt(11)

    # spacer after box
    doc.add_paragraph("")


def build_procurement() -> Path:
    doc = Document()
    style_doc(doc)
    add_title(doc, "Thesis idea notes: Corruption risk in public tenders")
    add_intro(doc, "Rough notes for the meeting. Written in simple English.")

    add_box(
        doc,
        "What is the idea?",
        [
            "When the government buys something, it publishes a tender. A tender is an open call where companies can apply and offer a price. Sometimes only one company applies. That can be normal, but it can also be a warning sign.",
            "People already look at simple numbers from tenders to spot risk, like one bidder, a very short deadline, or a tender that was not open to everyone.",
            "But tenders also have text. The text explains what the government wants to buy. Sometimes that text looks strangely specific, like it was written so only one company can match it. My idea is to check whether this text helps us spot risky tenders better than the numbers alone.",
        ],
    )

    add_box(
        doc,
        "Important honesty check",
        [
            "This idea is not brand new. Katona and Fazekas (2024) already did something very similar on Hungarian tenders. They showed that tender text can help predict cases with only one bidder.",
            "So I cannot say I invented the idea. What could still make sense for my thesis is applying this to Italian ANAC data, and checking whether the text still helps after we include the usual number-based warning signs. Italy has different rules, different language, and a lot of open data.",
        ],
    )

    add_box(
        doc,
        "Simple research questions",
        ["These are the main questions I would try to answer:"],
        [
            "Do tenders with very specific or strange wording get fewer bidders?",
            "If I already know the usual number-based warning signs, does the text still add anything useful?",
            "Are some regions, sectors, or public bodies more likely to show this pattern?",
        ],
    )

    add_box(
        doc,
        "What data would I use?",
        [
            "Main data: ANAC, the Italian anti-corruption authority. Their open tender data includes both numbers and text descriptions.",
            "Extra data: TED, the EU tender site, if I later want a wider comparison.",
        ],
        [
            "All ANAC datasets: https://dati.anticorruzione.it/opendata/dataset",
            "2024 tenders: https://dati.anticorruzione.it/opendata/dataset/ocds-appalti-ordinari-2024",
            "2025 tenders: https://dati.anticorruzione.it/opendata/dataset/ocds-appalti-ordinari-2025",
            "2026 tenders: https://dati.anticorruzione.it/opendata/dataset/ocds-appalti-ordinari-2026",
            "Awards / winners: https://dati.anticorruzione.it/opendata/dataset/aggiudicazioni",
            "TED CSV 2006-2023: https://data.europa.eu/data/datasets/ted-csv",
            "TED XML newer years: https://ted.europa.eu/en/simap/xml-bulk-download",
        ],
    )

    add_box(
        doc,
        "How would I work on it?",
        [
            "In plain words, the plan would look like this:",
        ],
        [
            "Download Italian tender data from ANAC.",
            "Keep the useful fields: description text, number of bidders, deadlines, procedure type, place, and sector.",
            "Build simple text measures, for example how unusual a description is compared with other tenders buying the same thing.",
            "First make a model with only the number-based warning signs.",
            "Then add the text measures and see if the model gets better at spotting low-competition cases.",
            "Check whether risky text patterns show up more in some places or sectors.",
        ],
    )

    add_box(
        doc,
        "What I would keep small at first",
        ["To keep the thesis realistic, I would start small:"],
        [
            "Italy only, using ANAC, not the whole EU",
            "Focus on whether text helps predict single bidding",
            "Start with simple text methods, then try stronger NLP only if needed",
        ],
    )

    add_box(
        doc,
        "Main risks",
        ["The main weak points of this idea are:"],
        [
            "The idea is already studied in Hungary, so the Italian angle needs to be clear.",
            "We never observe corruption directly. Single bidding is only a warning sign.",
            "ANAC text may be short summaries, not the full tender documents.",
            "Most tender text is in Italian, so the language tools need to work well in Italian.",
        ],
    )

    add_box(
        doc,
        "Papers and questions for the meeting",
        [
            "Papers to mention: Katona & Fazekas (2024) on Hungarian tender text, and Fazekas & Kocsis (2020) on number-based procurement risk indicators.",
            "Katona & Fazekas PDF: https://www.govtransparency.eu/wp-content/uploads/2024/05/Katona-Fazekas_HU_text-miningPP-corruption240417_GTIpublish240430final.pdf",
        ],
        [
            "Is an Italian version of this still a good master's thesis topic?",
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
    add_title(doc, "Thesis idea notes: AI-washing")
    add_intro(doc, "Rough notes for the meeting. Written in simple English.")

    add_box(
        doc,
        "What is the idea?",
        [
            "After ChatGPT became popular, many companies started talking a lot about AI in their official reports. Some of that talk seems real: they describe products, tools, or projects. Some of it feels empty: just buzzwords.",
            "Regulators already care about this. In 2024, the US SEC fined companies for misleading AI claims. The nickname for this is AI-washing: saying more about AI than you actually do.",
            "My idea is to measure that gap. I want to look at company reports, separate real-sounding AI talk from vague talk, and then compare that with more concrete signals of AI work, like AI patents and R&D spending. After that, I can also check whether stock markets react differently to vague talk and real talk.",
        ],
    )

    add_box(
        doc,
        "Simple research questions",
        ["These are the main questions I would try to answer:"],
        [
            "Can I tell apart concrete AI claims and vague AI claims in company reports?",
            "Do companies that talk more about AI also show more real AI activity, like patents or R&D?",
            "Do markets react the same way to vague talk and concrete talk?",
            "Did vague AI language go down after the 2024 SEC cases?",
        ],
    )

    add_box(
        doc,
        "Why this could be a good thesis",
        ["I like this idea because:"],
        [
            "The topic is current, and people outside Italy also care about it.",
            "Most of the data is free and public.",
            "It fits text mining well, which is why I want to work with Prof. Albano.",
            "It can also connect to finance if we look at market reactions.",
        ],
    )

    add_box(
        doc,
        "What data would I use?",
        [
            "I would combine company report text, company numbers, AI patents, and stock prices.",
            "1) Company report text from SEC EDGAR. US-listed companies file annual reports called 10-Ks. These are free.",
            "2) Company numbers such as R&D and revenues from SEC company facts.",
            "3) AI patents from the USPTO AI patent dataset, then matched to companies.",
            "4) Stock prices from yfinance, or WRDS if UniPa has access.",
            "5) The March 2024 SEC case as the regulation event.",
        ],
        [
            "Search filings: https://efts.sec.gov/LATEST/search-index?q=%22artificial+intelligence%22&forms=10-K",
            "EDGAR indexes: https://www.sec.gov/Archives/edgar/full-index/",
            "EDGAR download guide: https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data",
            "Company facts ZIP: https://data.sec.gov/api/xbrl/companyfacts.zip",
            "Ticker to company ID map: https://www.sec.gov/files/company_tickers.json",
            "USPTO AI patents page: https://www.uspto.gov/ip-policy/economic-research/research-datasets/artificial-intelligence-patent-dataset",
            "Direct patent download: https://data.uspto.gov/bulkdata/datasets/ECOPATAI",
            "PatentsView tables: https://data.uspto.gov/bulkdata/datasets/pvgpatdis",
            "yfinance: https://pypi.org/project/yfinance/",
            "SEC press release: https://www.sec.gov/newsroom/press-releases/2024-36",
        ],
    )

    add_box(
        doc,
        "How would I work on it?",
        ["In plain words, the plan would look like this:"],
        [
            "Collect company reports that mention AI.",
            "Cut out the AI paragraphs.",
            "Label a sample myself as concrete or vague.",
            "Train and test simple text models, and maybe also an LLM-based classifier, on that sample.",
            "Build company-year scores: how much AI talk there is, and how much of it is vague.",
            "Compare those scores with AI patents and R&D.",
            "If there is time, look at stock reactions around report dates.",
            "Also check whether vague talk changed after the 2024 SEC cases.",
        ],
    )

    add_box(
        doc,
        "What I would keep small at first",
        ["To keep the thesis realistic, I would start small:"],
        [
            "Maybe only larger companies first, for example S&P 500, not every filing",
            "First answer whether I can separate vague vs concrete talk, and whether it matches patents and R&D",
            "Market reaction can be a second step if time allows",
        ],
    )

    add_box(
        doc,
        "Main risks",
        ["The main weak points of this idea are:"],
        [
            "Matching patents to the right company can be messy.",
            "Labeling vague vs concrete talk is partly subjective, so I need a clear coding rule.",
            "There is already growing work on AI talk, so my angle needs to stay clear: vague vs concrete talk linked to patents.",
            "Downloading and cleaning lots of filings takes time.",
        ],
    )

    add_box(
        doc,
        "Papers and questions for the meeting",
        [
            "Papers to mention: Babina et al. (2024) on real AI activity, Hassan et al. (2019) on firm measures from text, Loughran & McDonald (2011) on 10-K text analysis, and the USPTO AI patent dataset paper. Also the SEC 2024 AI-washing cases.",
        ],
        [
            "Do you think this is a better fit for a text-mining thesis than the procurement idea?",
            "Should I keep the market-reaction part, or only do text plus patents and R&D?",
            "Does UniPa have WRDS access for stock data?",
            "Would it help to have a co-supervisor from finance for the market part?",
            "How careful do I need to be with hand labeling the text sample?",
        ],
    )

    out = HERE / "Master_Notes_AI_Washing.docx"
    doc.save(out)
    return out


if __name__ == "__main__":
    print(build_procurement())
    print(build_ai_washing())
