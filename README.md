# manus-skill-brand-overseas-report

A **Manus AI skill** that generates interactive B2B brand overseas expansion strategy report websites for Chinese export manufacturers.

## What It Does

Given two input files — a **company information sheet** and an **industry research report** — this skill produces a fully deployed, interactive strategy report website with:

- **SimilarWeb competitor traffic analysis** (real data via API)
- **Market size & growth charts** (from industry report)
- **B2B keyword strategy** with competition scoring
- **12-chapter structured report** covering diagnosis → opportunity → SEO → roadmap → ROI
- **Industry-adaptive design** (7 preset styles: consulting, industrial, food, fashion, tech, medical, home)
- **12-month action timeline** with measurable KPIs

## Skill Structure

```
brand-overseas-report/
├── SKILL.md                              # Main skill instructions (read this first)
├── scripts/
│   └── collect_competitors.py            # SimilarWeb batch data collector
├── references/
│   ├── input_requirements.md             # Required fields for both input files
│   ├── similarweb_usage.md               # SimilarWeb API reference
│   ├── chapter_data_schema.md            # TypeScript data schemas for all 12 chapters
│   └── keyword_research_guide.md         # B2B keyword templates by industry
└── templates/
    └── company_facts_template.json       # Data extraction template
```

## Required Inputs

### File A: Company Information Sheet
Key fields: company name (CN + EN), factory size, headcount, certifications, product categories, FOB price range, target markets, current sales channels, competitor websites, pain points, unique advantages.

See [`references/input_requirements.md`](references/input_requirements.md) for the complete field list.

### File B: Industry Research Report
Key fields: global/regional market size, CAGR, China manufacturing share, buyer types, buying behavior, market trends, competitive landscape.

See [`references/input_requirements.md`](references/input_requirements.md) for the complete field list.

## Output

A deployed interactive website with:
- Sticky 12-chapter navigation
- Count-up stat animations
- Recharts data visualizations (area, line, radar, pie, bar)
- SimilarWeb competitor traffic data
- Responsive mobile-first layout
- Industry-matched design palette and typography

## Usage

This skill is designed to be used with [Manus AI](https://manus.im). Add it to your Manus skills and trigger it by providing the two input files.

## License

MIT
