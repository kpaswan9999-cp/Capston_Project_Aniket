# UI/UX Design Specifications

## 1. Design Philosophy
CrimeAI utilizes a "Modern Dark SaaS" aesthetic. The goal is to make the application feel like an advanced, high-tech piece of analytical software, avoiding standard, boring corporate templates.

## 2. Color Palette
- **Background:** Deep Navy/Black (`#050814`)
- **Cards/Surfaces:** Semi-transparent Navy (`rgba(15, 23, 42, 0.6)`)
- **Primary Accent:** Electric Cyan (`#00f0ff`)
- **Secondary Accent:** Neon Purple (`#7000ff`)
- **Success (Resolved):** Neon Green (`#10b981`)
- **Danger (Unresolved):** Crimson Red (`#ef4444`)

## 3. Typography
- **Primary Font:** `Inter` or system sans-serif. Clean, highly legible, and modern.
- **Monospace Font:** Used specifically for statistical numbers and percentages to give a "data-heavy" analytical feel.

## 4. Key UI Components
### The "Official Incident Report" Form
- Rather than a standard web form, the prediction inputs are styled to resemble a digital case file.
- Secondary, less critical inputs (Lighting, Gang Related, CCTV) are hidden by default behind an "Additional Context (Optional)" accordion to prevent user fatigue while preserving the ML model's accuracy.

### The Dashboard Grid
- The Results page abandons masonry/stacked layouts in favor of a strict CSS Grid.
- Cards in the same row automatically stretch to match the height of the tallest card, ensuring perfect horizontal alignment and eliminating dead whitespace.

### Micro-Interactions
- Glassmorphism techniques (`backdrop-filter: blur`) are used for depth.
- Subtle CSS animations on load (fade-ins, slide-ups) make the interface feel responsive and alive.
- An animated canvas background provides a subtle, high-tech network visualization behind the main UI.
