# 10 — Legal, trademarks, assets and governance

Purpose: protect the brand's intellectual property, make approved files easy to
find, and make it obvious who approves exceptions and how the guide stays
current.

## Questions (ask one at a time, with a recommendation)

1. **Legal entity & copyright notice:** What is the exact legal entity name and
   copyright string? — *Recommend: `© [YEAR] [Legal Entity].` (use consecutive
   `2023–2025` or non-consecutive `2024, 2025` in the bottom corner; partner
   co-copyright stacks `© Partner` above `© Brand`).*
2. **Trademark status & symbol rules:** Are the name, logo or tagline
   registered (`®`) or unregistered (`™` / `℠`)? **Never assume or invent
   registration status — ask the user.** — *Recommend: `™` for unregistered
   goods, `℠` for unregistered services, `®` **only** where officially
   registered (using `®` when unregistered can carry legal liability); mark on
   first prominent mention per page/material, plus footer attribution:
   `"[Name]" is a trademark or registered trademark of [Legal Entity]`.*
3. **Third-party & partner rules:** What may customers, partners, developers,
   press and fans do with the marks? — *Recommend: include a crisp Do / Don't
   list covering: referring truthfully to integration ("integrates with X"),
   adjective usage ("Acme workspace", never noun/verb/plural/possessive), no
   use in company/product/domain/handle/bot names, no implied endorsement or
   making the brand mark larger than the partner's own mark, no imitating
   product look-and-feel/trade dress, no merchandise/apparel without written
   permission, and an API/integration disclaimer spec if needed (`"not created
   by, affiliated with, or supported by…"`, min 15 pt, ≥ 80% opacity).*
4. **Industry / regulatory disclosures (if regulated):** Are mandatory legal
   footers, data classifications or disclaimers required on collateral? —
   *Recommend: paste exact verbatim strings into the guide and templates
   (e.g. bank/ISO registration disclaimers, `Confidential` / `Restricted`
   footers, GDPR/CCPA/HIPAA messaging rules, or federal/statutory citations).*
5. **Asset hub & downloads:** Where do people download official logos, fonts,
   icons, photos and templates? — *Recommend: one central link (DAM, Figma,
   Drive, SharePoint, or repo) with a table of asset packs, file formats, and
   date stamps (`Newest Assets` / `Recently Updated` with dates so teams trust
   files aren't stale, plus brief DAM instructions).*
6. **Governance, approvals & review cadence:** Who owns the brand, how do
   people request approval or creative help, and how often is the guide
   reviewed? — *Recommend: name a brand owner + shared inbox (e.g.
   `brand@company.com`, `legal@company.com`), a creative request intake form,
   a 2–5 business day SLA for external/co-branding reviews, a version history
   table with `Last Updated` date, and an annual review cycle.*

## Required specs

- **Legal & Trademarks:**
  - Official legal entity name vs trading/brand name (use the full legal entity
    name in legal/contractual docs, and the trading name in everyday copy).
  - Trademark list (mark | status `™`/`®` | required attribution string).
  - Copyright notice format (single year, ranges, partner co-copyright).
  - Third-party Do / Don't rules (naming, domains, handles, trade dress,
    merchandise, no implied endorsement, required disclaimer if applicable).
  - Regulatory/compliance footers or data classification strings (if any).
  - Image & font licensing reminder (no unverified web images; font seat
    policy).
- **Assets & Downloads:**
  - Table: Asset pack | Contents & formats (SVG/EPS/PDF/PNG) | Link | Last
    updated.
  - Brief file-format cheat-sheet (when to use SVG/EPS/PDF vs PNG, RGB vs
    CMYK).
- **Governance:**
  - Brand owner & contacts by topic (Brand/Creative, Legal/Trademarks,
    Content/Editorial, DEI/Accessibility).
  - Approval matrix: Self-serve (using locked templates) vs Brand review
    required (co-branding, press, merch, new sub-brands, exceptions) + intake
    link + SLA.
  - Sub-brand / campaign logo sunsetting rule (principal identifiers only for
    end-dated initiatives, never evergreen divisions).
  - Version history table (`Version | Date | Summary of changes`).

## Common mistakes

- Using `®` on an unregistered mark (legal risk).
- Writing a wall of legalese instead of plain-English Do/Don't rules backed by
  exact notices.
- Omitting a contact email or approval path — people then improvise rather than
  wait.
- Leaving the guide undated with no version number — nobody knows if they have
  the current version.
- Not linking directly to downloadable asset packs and templates.

## Output snippet

```markdown
### Trademark usage
- Use **Acme** as an adjective followed by a generic noun ("Acme workspace"),
  never as a plural ("Acmes") or possessive ("Acme's") in third-party copy.
- Mark **Acme™** on first prominent mention per document and include:
  *"Acme is a trademark of Acme Labs, Inc."*
- Never include "Acme" in your product name, domain, social handle or logo, or
  imply sponsorship or endorsement.

### Governance
| Topic | Contact | SLA |
|---|---|---|
| Brand, logos, templates, co-branding | brand@acme.example | 2 business days |
| Trademarks, legal notices, merch | legal@acme.example | 5 business days |
```
