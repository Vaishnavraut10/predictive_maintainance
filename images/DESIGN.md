# Design System Specification: Industrial Precision & Ethereal Depth

## 1. Overview & Creative North Star
**Creative North Star: The Industrial Curator**

In the world of industrial AI, data can often feel heavy, cold, and overwhelming. This design system rejects the "cluttered dashboard" trope in favor of an editorial-grade experience. We treat complex data with the reverence of a luxury timepiece—precise, high-trust, and hyper-legible.

The system breaks the standard "SaaS grid" by utilizing **Tonal Architecture**. We don't use lines to separate ideas; we use shifts in light and depth. By layering "frosted" surfaces over a luminous background, we create a sense of breathing room that reduces cognitive load for operators while maintaining a premium, Apple-inspired aesthetic.

---

## 2. Colors: The Tonal Spectrum
Our palette is rooted in a high-key white environment, using the `surface` tokens to create a hierarchy of light rather than a hierarchy of borders.

### The "No-Line" Rule
**Explicit Instruction:** Designers are prohibited from using 1px solid borders for sectioning or containment. Boundaries must be defined solely through background color shifts. A `surface-container-low` section sitting on a `surface` background provides all the definition required.

### Surface Hierarchy & Nesting
Treat the UI as a physical stack of fine paper and glass.
*   **Base Layer:** `surface` (#f8f9fa) – The infinite canvas.
*   **Secondary Sections:** `surface-container-low` (#f3f4f5) – Used for large layout blocks.
*   **Elevated Content:** `surface-container-lowest` (#ffffff) – Reserved for cards containing primary data. This creates a "lifted" effect against the slightly darker background.

### The "Glass & Gradient" Rule
To inject visual "soul" into industrial data:
*   **Primary Actions:** Use a subtle linear gradient on `primary` (#0058be) buttons, transitioning from the core hex to a slightly lighter `primary_container` (#2170e4) at the top-left to mimic a natural light source.
*   **Floating Elements:** Modals and dropdowns must utilize **Glassmorphism**. Use `surface_container_lowest` at 80% opacity with a `20px` backdrop-blur to allow underlying data colors to bleed through softly.

---

## 3. Typography: The Editorial Voice
We utilize **Inter** as our typographic backbone. The scale is designed to feel like a high-end technical manual—authoritative yet approachable.

*   **Display (lg/md/sm):** High-contrast, tight tracking (-0.02em). Used for "Big Numbers" and KPI hero sections. It conveys confidence in the AI's findings.
*   **Headline & Title:** Semi-bold weights. These serve as the "Anchors." Use `on_surface` (#191c1d) to ensure maximum readability against the white background.
*   **Body (lg/md):** Regular weight. We prioritize line height (1.6x) to ensure that industrial reports never feel "dense."
*   **Labels (md/sm):** All-caps with increased letter spacing (+0.05em) for category headers to create an organized, architectural feel.

---

## 4. Elevation & Depth: The Layering Principle
We convey hierarchy through **Tonal Layering** and **Ambient Light**, not structural scaffolding.

*   **Shadows as Atmosphere:** When a floating effect is required (e.g., a primary data card), shadows must be extra-diffused. 
    *   *Shadow Specs:* `0px 12px 32px rgba(25, 28, 29, 0.04)`. 
    *   The shadow is never black; it is a tinted version of `on_surface`.
*   **The "Ghost Border" Fallback:** If accessibility requirements demand a container edge, use the `outline_variant` (#c2c6d6) at **15% opacity**. It should be felt, not seen.
*   **Corner Geometry:** Use a generous radius scale to soften the industrial "edge." 
    *   Main Cards: `xl` (1.5rem / 24px)
    *   Inner Components: `lg` (1rem / 16px)
    *   Buttons/Inputs: `md` (0.75rem / 12px)

---

## 5. Components: Minimalist Primitives

### Cards & Data Containers
*   **Constraint:** Forbid the use of divider lines.
*   **Separation:** Use `spacing-6` (24px) or `spacing-8` (32px) of white space to separate content chunks within a card. If visual separation is vital, use a subtle shift to `surface_container_high` for the card header.

### Buttons
*   **Primary:** Gradient-filled (Primary to Primary Container), `xl` roundedness. 
*   **Secondary:** Ghost style. No background, no border. Just `on_surface` text with an icon. On hover, reveal a `surface_container` background.
*   **Tertiary:** `surface_container_lowest` with a 4% ambient shadow.

### Input Fields
*   **Style:** Filled, not outlined. Use `surface_container_highest` as the base. 
*   **Interaction:** On focus, the background transitions to `surface_container_lowest` with a `2px` `primary` bottom-glow (not a full border).

### Industrial AI Specifics
*   **Status Orbs:** Instead of flat icons, use a "Glow" effect for semantic states. A `healthy_green` (#10B981) status should have a soft outer glow of the same color at 20% opacity to mimic an LED indicator on a machine.
*   **The "Data Glass" Chart:** When using Recharts, disable all grid lines except for the baseline. Use `primary` gradients for area charts to create a sense of fluid movement.

---

## 6. Do's and Don'ts

### Do
*   **Do** use asymmetrical layouts. A large KPI card next to a slim "Status" vertical bar creates a modern, custom feel.
*   **Do** use `surface_bright` to highlight the most critical "Active" state in a navigation or list.
*   **Do** embrace negative space. If a page feels empty, it's working.

### Don't
*   **Don't** use `#000000` for text. Always use `on_surface` (#191c1d) to maintain a premium, soft-touch ink look.
*   **Don't** use standard 1px borders to separate table rows. Use alternating tonal stripes (`surface` vs `surface_container_low`) or simply generous vertical padding.
*   **Don't** use sharp corners. Industrial doesn't mean "stiff"—rounded corners imply a modern, sophisticated software layer atop the heavy machinery.