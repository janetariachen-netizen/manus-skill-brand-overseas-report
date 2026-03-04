---
name: brand-overseas-report
description: "Generate an interactive B2B brand overseas expansion strategy report website for Chinese export manufacturers. Use when the user provides a company info file and an industry research report and requests a brand overseas strategy, independent website planning, or B2B export brand analysis. Produces a React-based interactive report with SimilarWeb competitor traffic data, market size charts, B2B keyword strategy, SEO roadmap, and a 12-month action timeline."
---

# Brand Overseas Report Skill

Build a professional, interactive B2B brand overseas expansion strategy report as a deployable website. The report adapts its design style, color palette, and content to match the client company's industry.

## Workflow Overview

```
1. Read input files        → extract structured company facts
2. Collect competitor data → run scripts/collect_competitors.py
3. Choose design style     → write ideas.md, select one approach
4. Generate visual assets  → 3 images via generate_image tool
5. Build report website    → React + Recharts, 12 chapters
6. Save checkpoint         → deliver public URL
```

---

## Step 1: Read Input Files

The user provides **two required files**:

**File A — Company Information Sheet**
Must contain the fields defined in `references/input_requirements.md` (Section A).

**File B — Industry Research Report**
Must contain the fields defined in `references/input_requirements.md` (Section B).

After reading both files, extract all key data and save to `/tmp/company_facts.json` using the schema in `templates/company_facts_template.json`. Do not proceed until this file is complete.

---

## Step 2: Collect SimilarWeb Competitor Traffic Data

Run the batch collector with the competitor domains identified from the company info file:

```bash
python /home/ubuntu/skills/brand-overseas-report/scripts/collect_competitors.py \
  --domains "competitor1.com,competitor2.com,competitor3.com" \
  --output /tmp/competitor_data.json
```

- Save data after each domain — API credits can deplete mid-run
- Low-traffic B2B sites (< 1,000 visits/month) are expected and still valuable
- See `references/similarweb_usage.md` for API details and response parsing

---

## Step 3: Choose Design Style

Write `ideas.md` with three distinct design approaches. Select the one that best fits the company's industry using this mapping:

| Industry | Style | Primary Colors | Heading Font |
|---|---|---|---|
| Children's products | Warm consulting | Navy `#1B2A4A` + Amber `#F59E0B` | DM Sans |
| Industrial / Machinery | Heavy industrial | Charcoal `#1C1C1E` + Steel Blue `#3A7BD5` + Orange `#F97316` | Space Grotesk |
| Food / Agriculture | Organic earthy | Forest Green `#2D6A4F` + Cream `#FAF3E0` + Terracotta `#C1440E` | Playfair Display |
| Fashion / Apparel | Editorial luxury | Black `#111111` + Cream `#F5F0E8` + Gold `#C9A84C` | Cormorant Garamond |
| Electronics / Tech | Clean tech | Deep Blue `#0F2B5B` + White + Cyan `#00C2FF` | Space Grotesk |
| Medical / Health | Clinical trust | White + Teal `#0D9488` + Navy `#1E3A5F` | Source Sans Pro |
| Home Furnishings | Scandinavian minimal | Warm White `#F9F7F4` + Walnut `#7C5C3E` + Sage `#87A878` | Libre Baskerville |

Commit to ONE style. Document the chosen palette, fonts, and rationale at the top of every CSS/component file.

**Design rules that always apply:**
- Never use purple gradients or excessive rounded corners
- Dark hero sections always use white/light text
- Cite all data sources (SimilarWeb, market research) in the footer
- Sticky navigation collapses to a grid on mobile
- Generate all 3 images before writing any code

---

## Step 4: Generate Visual Assets

Generate exactly 3 images before starting the website build:

1. **Hero background** — abstract data visualization or global trade pattern matching the chosen color palette; no text, no people, no products
2. **Facility image** — manufacturing or production environment relevant to the industry
3. **Product showcase** — product collection arranged on a clean background

Use the compressed `.webp` CDN URLs returned by `generate_image` directly in JSX. Do not use local file paths.

---

## Step 5: Build the Interactive Website

Initialize with `webdev_init_project`, then build a single-page React + Recharts report.

### Required 12 Chapters

| # | Chapter Title | Required Visuals |
|---|---|---|
| 01 | Executive Summary | Two-column advantage/gap cards; core insight callout box |
| 02 | Current Diagnosis | Count-up stat cards; capability radar chart (current vs. target) |
| 03 | Market Opportunity | Area chart (market size trend); facility hero image |
| 04 | Keyword Strategy | Keyword table with competition progress bars; B2B vs. C2C comparison cards |
| 05 | Competitor Analysis | SimilarWeb monthly visits line chart; traffic sources pie chart; comparison table |
| 06 | Independent Site Planning | Four-value strategy cards; recommended site structure grid |
| 07 | SEO Strategy | Three-column strategy cards (Content / Technical / AI-ready); growth timeline |
| 08 | Social Media Integration | Product showcase image; platform strategy cards |
| 09 | AI Era Positioning | AI search scenario callout; channel comparison bar chart |
| 10 | 12-Month Roadmap | Phase cards with task lists and measurable KPIs |
| 11 | Investment Logic | Platform-vs-owned comparison table; ROI projection area chart |
| 12 | Action Plan | 5-step action grid; risk comparison; final CTA with brand stats |

### Key Reusable Patterns

**Scroll-aware sticky navigation:**
```tsx
useEffect(() => {
  const handleScroll = () => {
    const scrollY = window.scrollY + 120;
    for (const section of sections) {
      const el = document.getElementById(section.id);
      if (el && el.offsetTop <= scrollY) setActiveSection(section.id);
    }
  };
  window.addEventListener("scroll", handleScroll, { passive: true });
  return () => window.removeEventListener("scroll", handleScroll);
}, []);
```

**Count-up animation on intersection:**
```tsx
function useCountUp(target: number, isVisible: boolean, duration = 1500) {
  const [count, setCount] = useState(0);
  useEffect(() => {
    if (!isVisible) return;
    let start = 0;
    const step = target / (duration / 16);
    const timer = setInterval(() => {
      start += step;
      if (start >= target) { setCount(target); clearInterval(timer); }
      else setCount(Math.floor(start));
    }, 16);
    return () => clearInterval(timer);
  }, [target, isVisible, duration]);
  return count;
}
```

**Section entrance animation (CSS):**
```css
.section-enter { opacity: 0; transform: translateY(24px); transition: opacity 0.6s ease, transform 0.6s ease; }
.section-enter.visible { opacity: 1; transform: translateY(0); }
```

### Data Substitution Checklist

When adapting to a new company, replace every instance of:

- [ ] Company name (CN and EN), founding year, headcount, factory size
- [ ] Certifications list and product categories
- [ ] Competitor domains and SimilarWeb traffic numbers
- [ ] Market size, CAGR, and regional share figures
- [ ] B2B keyword examples (industry-specific — see `references/keyword_research_guide.md`)
- [ ] Pricing range and MOQ
- [ ] Hero/facility/product images (generate new ones)
- [ ] Primary and accent colors (match chosen style)

---

## Step 6: Checkpoint and Delivery

```
webdev_save_checkpoint → delivers manus-webdev:// URL
```

Attach the URL and suggest three concrete next steps:
1. Add an interactive ROI calculator module
2. Add real case study data (traffic growth curves, inquiry counts)
3. Add a PDF export button for offline sharing

---

## Reference Files

| File | Purpose |
|---|---|
| `references/input_requirements.md` | Required fields for company info and industry report |
| `references/similarweb_usage.md` | SimilarWeb API reference and response parsing |
| `references/chapter_data_schema.md` | TypeScript data schema for each chapter's charts |
| `references/keyword_research_guide.md` | B2B keyword templates by industry |
| `templates/company_facts_template.json` | Extraction template — fill and save to `/tmp/company_facts.json` |
| `scripts/collect_competitors.py` | SimilarWeb batch data collector |
