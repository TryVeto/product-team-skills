# Sources

Read firsthand on 2026-11-26 in ego-browser. Prototype videos were downloaded from his CDN and read frame by frame. The short tags in SKILL.md point here.

## Essays and notes

| Tag | Source | What it showed |
|---|---|---|
| Invisible Details | [Invisible Details of Interaction Design](https://rauno.me/craft/interaction-design) (July 2023) | Interruptibility; feedback starting immediately and animating past a threshold; light actions fire mid-gesture, destructive ones on release; spatial consistency; frequency vs novelty (no motion on command menus, context menus or bmrks.com list actions; context menus fade out, chosen item blinks); Fitts's Law and radial menus. |
| Designing Depth | [Designing Depth](https://rauno.me/craft/depth) (July 2024) | Blurred and dimmed backdrops; choreography that reacts near the trigger first; small staggers between similar siblings; motion that indicates what stays interactive. |
| Novelty | [Novelty](https://rauno.me/craft/novelty) (February 2026) | 90% familiar, 10% novel; novelty spent once (the Devouring Details login transition plays once, then never again); "novelty tax"; "Make most things familiar, do something unexpected." |
| Contrasting Aesthetics | [Contrasting Aesthetics](https://rauno.me/craft/contrasting-aesthetics) (January 2024) | Contrast invites curiosity; you would rarely do it in productivity software, but it can set tone in first impressions. |
| Next.js essay | [Crafting the Next.js Website](https://rauno.me/craft/nextjs) (April 2023) | Animate only opacity and transform; consistent box-shadow focus rings; data-attribute variants; fluid type with clamp(); "no swanky mesh gradients, obnoxious artificial shines". |
| What will you ship? | [What will you ship?](https://rauno.me/craft/vercel) (December 2023) | The Vercel homepage: constraint in visual flair; performance, legible type, layout stability and focus states as the craft everyone feels; Geist typeface; 1080 grid with 360 columns for 14-16px text. |
| WIG | [Web Interface Guidelines](https://interfaces.rauno.me/) | 200ms ceiling; proportional scale (dialogs from ~0.8, presses ~0.96); no animation for frequent, low-novelty actions; weights 400 and up, 500-600 headings, tabular-nums, no weight change on hover; toggles act immediately; optimistic updates; inline copy check; ↑ ↓ and ⌘ Backspace in lists; mousedown menus; no dead areas between list items; no tooltips on disabled buttons. |
| DD Button | [Devouring Details System: Button](https://devouringdetails.com/system/button) | Variant separate from color; press scale 0.97, force press 0.94; loading keeps its color (functionally disabled only); a quiet sound per variant, off on mobile; spinner whose arc varies each cycle. |
| Devouring Details | [devouringdetails.com](https://devouringdetails.com/) | His role (Staff Design Engineer at Vercel: platform, design system, Next.js Dev Tools; previously Arc at The Browser Company; cmdk). Chapter list: inferring intent, interaction metaphors, ergonomic interactions, simulating physics, motion choreography, responsive interfaces. |
| Back to Basics | [gobacktobasics.com](https://gobacktobasics.com/) | "I will not" list: reinvent the wheel, make glass liquid, skip mobile testing, make it boring, animate icons, use gradients, make it slow, use dialogs, ship junk. "The heart of design was never in veneer, it was always in thought." |
| Home | [rauno.me](https://rauno.me/) | "Make it fast. Make it beautiful. Make it consistent. Make it carefully. Make it timeless. Make it soulful." |

## Prototypes and production work ([rauno.me/craft](https://rauno.me/craft))

| Tag | Video | What it showed |
|---|---|---|
| Toolbar Morph | [toolbar-cmdk.mp4](https://cdn.rauno.me/toolbar-cmdk.mp4) (Sept 2024) | The Vercel Toolbar pill grows into a "What do you need?" command menu in the same container; the content blurs between states while the box resizes; it closes back to the pill. |
| Spatial Tooltip | [spatial-tooltip.mp4](https://cdn.rauno.me/spatial-tooltip.mp4) (Sept 2024) | One tooltip slides between toolbar buttons, with labels sliding in the direction of travel; each label carries its shortcut keycap (Comment C, Menu ⌘ K). |
| Vercel Agent | [pix1.mp4](https://cdn.rauno.me/pix1.mp4) (May 2026) | The "Ask Agent ⌘ I" pill widens into an input with an Esc hint and collapses back; the mascot reacts to the pointer. |
| Next.js Dev Tools | [next-badge.mp4](https://cdn.rauno.me/next-badge.mp4) (Feb 2025) | The round logo badge expands into "N Issues ×", the count ticks in place, and dismissing shrinks it to a dot. |
| Inline Conversion | [inline-conversion.mp4](https://cdn.rauno.me/inline-conversion.mp4) (Nov 2024) | Units in a sentence become an inline chip with a ↑ hint; the swap happens in the sentence with no popover. |
| Preview Comments | [preview-comments.mp4](https://cdn.rauno.me/preview-comments.mp4) (Dec 2022) | Comments pinned on the page itself; the composer opens at the pin; threads resolve inline. |
| Hold Enter to confirm | [enter-to-confirm.mp4](https://cdn.rauno.me/enter-to-confirm.mp4) (Nov 2021) | A destructive "Clear Canvas" command turns red, says "Hold to confirm", and fills while Enter is held. |
| Sidebar | [sidebar.mp4](https://cdn.rauno.me/sidebar.mp4) (Feb 2025) | A table of contents collapsed to tick marks that expands on hover; the active section shows in the accent. |
| Combobox | [combobox.mp4](https://cdn.rauno.me/combobox.mp4) (Dec 2025) | Type-to-filter with the selected option marked by a small accent dot, and the list keeping its place. |

## Posts on X ([@raunofreiberg](https://x.com/raunofreiberg))

Logged-out view showed the five newest posts; the Edge X data tool returned nothing.

- [2026-11-25](https://x.com/raunofreiberg/status/2125641835003654572): "I will not overwhelm your attention... I will not use progressive blur. I will not cause layout shift. I will not make glass liquid..."
- [2026-11-18](https://x.com/raunofreiberg/status/2123119423590645797): "Details are dead, Basics are in."
- [2026-11-11](https://x.com/raunofreiberg/status/2120526061410845159): he avoids asking LLMs for copy or visual mocks because the clichés "poison my brain".
- [2026-11-11](https://x.com/raunofreiberg/status/2120499084377067740): a novel take on what a website is beats "10 side projects prompted together with no thought".
- [Pinned, 2025-09-02](https://x.com/raunofreiberg/status/1962882635501330637): Devouring Details, 23 chapters and 23 React components.

## Gaps

- **Vercel dashboard:** ego-browser was not signed in to Vercel, so the logged-in dashboard was not studied firsthand. His public Vercel product work (Toolbar, Agent, Next.js Dev Tools, Preview Comments, homepage) stands in for it. Sign in and add notes when someone has access.
- Most Devouring Details System pages (Principles, Typography, Colors) are paywalled or unpublished; only Button was readable.
