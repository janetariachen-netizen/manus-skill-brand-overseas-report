# Chapter Data Schema

TypeScript data schemas for each chapter's charts and components. All values come from `company_facts.json` and SimilarWeb results — never hardcode client-specific data.

---

## Chapter 01 — Executive Summary

```typescript
// Populate from company_facts.json
const advantages: Array<{ value: string; label: string }> = [
  { value: "500+", label: "Production employees" },
  { value: "15,000 m²", label: "Factory floor area" },
  { value: "ISO 9001 / SGS", label: "International certifications" },
  // ... add all from company facts
];

const gaps: Array<{ value: string; label: string }> = [
  { value: "No independent website", label: "Google search shows only platform listings" },
  { value: "No brand keywords", label: "Company name invisible in English search" },
  // ... derive from pain points
];

const coreInsight: string = "..."; // craft from pain points + market opportunity
```

## Chapter 02 — Current Diagnosis

```typescript
// Stat cards — use real Alibaba backend data if available, otherwise industry benchmarks
const stats: Array<{
  value: number; unit: string; label: string; sublabel: string; color: string;
}> = [
  { value: 73, unit: "%", label: "Inquiry conversion rate", sublabel: "Industry avg: 0.93%", color: "#EF4444" },
  // ...
];

// Radar chart — score 0–100 for each capability dimension
const radarData: Array<{ subject: string; current: number; target: number }> = [
  { subject: "Product Quality",    current: 85, target: 85 },
  { subject: "Brand Awareness",    current: 10, target: 80 },
  { subject: "Digital Marketing",  current: 20, target: 80 },
  { subject: "SEO Presence",       current: 5,  target: 75 },
  { subject: "Social Media",       current: 10, target: 70 },
  { subject: "Independent Site",   current: 0,  target: 90 },
];
// Adjust current scores based on company's actual digital presence
```

## Chapter 03 — Market Opportunity

```typescript
// Populate from industry report (File B)
const marketSizeData: Array<{ year: string; global: number; targetRegion: number }> = [
  { year: "2020", global: 380, targetRegion: 72 },
  // ... use real figures from industry report
  { year: "2030F", global: 791, targetRegion: 148 }, // forecast
];
// Units: USD billion
```

## Chapter 04 — Keyword Strategy

```typescript
// Research industry-specific B2B keywords (see keyword_research_guide.md)
const keywordData: Array<{
  keyword: string;
  volume: number;       // monthly search volume
  competition: number;  // 0–100 difficulty score
  cpc: number;          // cost per click in USD
  type: "B2B" | "B2C";
}> = [
  { keyword: "[product] manufacturer",      volume: 2000, competition: 20, cpc: 2.50, type: "B2B" },
  { keyword: "[product] wholesale supplier", volume: 1500, competition: 22, cpc: 2.10, type: "B2B" },
  { keyword: "OEM [product] factory",        volume: 900,  competition: 14, cpc: 1.80, type: "B2B" },
  { keyword: "[product]",                    volume: 60000, competition: 92, cpc: 1.00, type: "B2C" },
  // Include 3–4 B2B keywords + 1 B2C comparison
];
```

## Chapter 05 — Competitor Analysis

```typescript
// Built from SimilarWeb API results in /tmp/competitor_data.json
const competitorTrafficData: Array<{
  month: string;  // "YYYY-MM"
  [domain: string]: number | string;
}> = [
  { month: "2025-02", "competitor1.com": 1240, "competitor2.com": 380 },
  // ... one entry per month, one key per domain
];

// From traffic_sources_desktop (latest month)
const trafficSourcesData: Array<{ name: string; value: number }> = [
  { name: "Organic Search", value: 620 },
  { name: "Direct",         value: 310 },
  { name: "Social",         value: 88  },
  { name: "Referral",       value: 95  },
  { name: "Display Ads",    value: 12  },
  { name: "Email",          value: 2   },
];

// Competitor comparison table
const competitorTable: Array<{
  site: string; positioning: string; seoStrategy: string;
  hasBlog: string; hasSNS: string; b2bStatus: string;
}> = [ /* populate from research */ ];
```

## Chapter 10 — 12-Month Roadmap

```typescript
const timelinePhases: Array<{
  phase: string;    // "Phase 1"
  period: string;   // "Month 1–2"
  color: string;    // hex color matching design palette
  tasks: string[];  // 3–5 specific, actionable tasks
  kpi: string;      // one measurable outcome
}> = [
  {
    phase: "Phase 1", period: "Month 1–2", color: "#2563EB",
    tasks: [
      "Register brand domain (e.g., brandname.com)",
      "Launch OEM factory website with core pages",
      "Configure Google Search Console and submit sitemap",
      "Set up Google Analytics 4",
    ],
    kpi: "Site live, brand keyword indexed by Google",
  },
  // ... 4 phases total
];
```

## Chapter 11 — Investment Logic

```typescript
// ROI projection — illustrative only, not real financial advice
const roiData: Array<{ month: string; cost: number; roi: number }> = [
  { month: "M1",  cost: 100, roi: 0   },
  { month: "M3",  cost: 130, roi: 15  },
  { month: "M6",  cost: 165, roi: 90  },
  { month: "M9",  cost: 190, roi: 180 },
  { month: "M12", cost: 210, roi: 320 },
];
// cost and roi are relative index values (not absolute RMB/USD)
// Always label chart as "Illustrative projection"

// Cost breakdown — localize currency to client's country
const costItems: Array<{ item: string; price: string }> = [
  { item: "Website build (one-time)", price: "¥15,000–30,000" },
  { item: "SEO operation (annual)",   price: "¥20,000–40,000" },
  { item: "Google Ads (monthly)",     price: "¥3,000–8,000"   },
  { item: "Domain + hosting (annual)", price: "¥1,000–3,000"  },
];
```
