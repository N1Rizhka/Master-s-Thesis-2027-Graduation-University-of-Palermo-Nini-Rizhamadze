# Master-s-Thesis-2027-Graduation-University-of-Palermo-Nini-Rizhamadze
This repository is created to work on the Master's Degree thesis.

## Thesis ideas

- [Thesis_Ideas_Nini_Rizhamadze.pdf](thesis-ideas/Thesis_Ideas_Nini_Rizhamadze.pdf): all candidate thesis ideas, two full proposals, possible supervisors, next steps and references.
- [thesis-ideas.md](thesis-ideas/thesis-ideas.md): the editable source of the PDF.
- One-page outlines for discussions with a potential supervisor:
  - [AI-washing](thesis-ideas/one-pagers/OnePager_AI_Washing_Nini_Rizhamadze.pdf)
  - [Public procurement / corruption risk](thesis-ideas/one-pagers/OnePager_Procurement_Corruption_Nini_Rizhamadze.pdf)

To rebuild PDFs after editing the source:

```bash
pip install markdown weasyprint
python3 thesis-ideas/build_pdf.py
python3 thesis-ideas/one-pagers/build_onepagers.py
```
